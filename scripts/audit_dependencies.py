#!/usr/bin/env python3
"""Audit the locked runtime dependencies, separating what can be fixed from what cannot.

Exit codes: 0 nothing to do (advisories without a fixed release only warn),
1 an advisory has a fixed release, 2 the audit could not be completed.
"""

# cspell:ignore vulns

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import NamedTuple

ROOT = Path(__file__).resolve().parents[1]
RETRY_DELAYS = (5, 15)
TIMEOUT_SECONDS = 300
ACTIONABLE, INCOMPLETE = 1, 2


class Finding(NamedTuple):
    name: str
    version: str
    advisory: str
    fixes: tuple[str, ...]


class Report(NamedTuple):
    findings: list[Finding]
    # Why the audit is incomplete; None when every dependency was checked.
    error: str | None


def classify(returncode: int, output: str) -> Report:
    """Read pip-audit's JSON. It exits 1 both for findings and for its own failures."""
    if returncode not in (0, 1):
        return Report([], f"pip-audit exited with code {returncode}")
    findings: list[Finding] = []
    skipped: list[str] = []
    try:
        dependencies = json.loads(output)["dependencies"]
        for dependency in dependencies:
            if "skip_reason" in dependency:
                skipped.append(f"{dependency['name']} ({dependency['skip_reason']})")
                continue
            findings.extend(
                Finding(
                    dependency["name"],
                    dependency["version"],
                    vulnerability["id"],
                    tuple(vulnerability["fix_versions"]),
                )
                for vulnerability in dependency["vulns"]
            )
    except (ValueError, KeyError, TypeError):
        return Report([], f"pip-audit exited with code {returncode} without a readable JSON report")

    if skipped:
        return Report(findings, "dependencies were not audited: " + "; ".join(skipped))
    if not dependencies:
        return Report([], "pip-audit reported no dependencies at all")
    if returncode and not findings:
        return Report([], "pip-audit failed without reporting an advisory")
    return Report(findings, None)


def exit_code(report: Report) -> int:
    if report.error:
        return INCOMPLETE
    return ACTIONABLE if any(finding.fixes for finding in report.findings) else 0


def pip_audit(requirements: Path) -> Report:
    command = [
        sys.executable, "-m", "pip_audit",
        # The export is hashed, so pip-audit checks the pins as written instead
        # of resolving them in a throwaway virtualenv.
        "--disable-pip", "--requirement", str(requirements),
        "--format", "json", "--progress-spinner", "off",
    ]
    try:
        result = subprocess.run(
            command, cwd=ROOT, capture_output=True, text=True, errors="replace",
            timeout=TIMEOUT_SECONDS, check=False,
        )
    except subprocess.TimeoutExpired:
        return Report([], f"pip-audit did not finish within {TIMEOUT_SECONDS} seconds")
    report = classify(result.returncode, result.stdout)
    if report.error:
        # The end of the traceback names the cause; the rest is noise.
        for line in result.stderr.strip().splitlines()[-3:]:
            print(line, file=sys.stderr, flush=True)
    return report


def audit(requirements: Path) -> Report:
    """Retry an incomplete audit: the advisory service is a network dependency."""
    for delay in RETRY_DELAYS:
        report = pip_audit(requirements)
        if not report.error:
            return report
        print(f"Audit incomplete ({report.error}); retrying in {delay} seconds.", flush=True)
        time.sleep(delay)
    return pip_audit(requirements)


def export_requirements(destination: Path) -> None:
    subprocess.run(
        [
            "uv", "export", "--frozen", "--quiet", "--format", "requirements-txt",
            "--no-dev", "--output-file", str(destination),
        ],
        cwd=ROOT,
        check=True,
    )


def describe(finding: Finding) -> str:
    action = f"fixed in {', '.join(finding.fixes)}" if finding.fixes else "no fixed release yet"
    return f"{finding.name} {finding.version}: {finding.advisory} ({action})"


def console(report: Report) -> str:
    lines: list[str] = []
    actionable = [finding for finding in report.findings if finding.fixes]
    unfixed = [finding for finding in report.findings if not finding.fixes]
    if actionable:
        lines.append("Actionable, upgrade to a fixed release:")
        lines.extend(f"- {describe(finding)}" for finding in actionable)
    if unfixed:
        lines.append("Warning, nothing to upgrade to yet:")
        lines.extend(f"- {describe(finding)}" for finding in unfixed)
    if report.error:
        lines.append(f"The audit could not be completed: {report.error}.")
        lines.append("This is not a clean result; run it again.")
    elif not report.findings:
        lines.append("No known vulnerabilities found.")
    return "\n".join(lines)


def annotations(report: Report) -> list[str]:
    """GitHub workflow commands; their data must stay on one line."""
    messages = [describe(finding) for finding in report.findings]
    if report.error:
        messages.append(f"The audit could not be completed: {report.error}")
    return [
        "::warning title=Dependency audit::"
        + message.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")
        for message in messages
    ]


def markdown(report: Report) -> str:
    lines = ["### Dependency audit", ""]
    if report.error:
        reason = " ".join(report.error.split())
        lines += [f"**Incomplete**, not a clean result: {reason}", ""]
    if report.findings:
        lines += [
            "| Package | Locked | Advisory | Fixed in | Status |",
            "| :------ | :----- | :------- | :------- | :----- |",
        ]
        lines += [
            f"| {finding.name} | {finding.version} | {finding.advisory} "
            f"| {', '.join(finding.fixes) or '—'} | {'actionable' if finding.fixes else 'warning'} |"
            for finding in report.findings
        ]
    elif not report.error:
        lines.append("No known vulnerabilities found.")
    return "\n".join(lines).rstrip() + "\n\n"


def publish(report: Report, summary: str | None) -> None:
    print(console(report), flush=True)
    if os.environ.get("GITHUB_ACTIONS"):
        for line in annotations(report):
            print(line, flush=True)
    if summary:
        with open(summary, "a", encoding="utf-8") as handle:
            handle.write(markdown(report))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--summary",
        metavar="FILE",
        default=os.environ.get("GITHUB_STEP_SUMMARY"),
        help="append a Markdown table to FILE (default: $GITHUB_STEP_SUMMARY)",
    )
    arguments = parser.parse_args(argv)
    with tempfile.TemporaryDirectory(prefix="pip-audit-") as directory:
        requirements = Path(directory) / "requirements.txt"
        try:
            export_requirements(requirements)
        except (OSError, subprocess.CalledProcessError) as error:
            report = Report([], f"the locked dependencies could not be exported: {error}")
        else:
            report = audit(requirements)
    publish(report, arguments.summary)
    return exit_code(report)


if __name__ == "__main__":
    raise SystemExit(main())
