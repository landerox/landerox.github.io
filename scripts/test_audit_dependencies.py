"""Regressions for the audit verdict: a fix available, none yet, or no answer."""

# cspell:ignore vulns

import contextlib
import io
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import call, patch

import audit_dependencies as auditor

CLEAN = {"name": "click", "version": "8.5.1", "vulns": []}


def vulnerable(*fixes, name="pillow", advisory="CVE-0000-0001"):
    return {
        "name": name,
        "version": "1.0.0",
        "vulns": [{"id": advisory, "fix_versions": list(fixes)}],
    }


def report_json(*dependencies):
    return json.dumps({"dependencies": list(dependencies), "fixes": []})


class Classification(unittest.TestCase):
    def verdict(self, returncode, output):
        return auditor.exit_code(auditor.classify(returncode, output))

    def test_clean_report_passes(self):
        self.assertEqual(self.verdict(0, report_json(CLEAN)), 0)

    def test_advisory_with_a_fix_fails(self):
        self.assertEqual(self.verdict(1, report_json(CLEAN, vulnerable("1.0.1"))), 1)

    def test_advisory_without_a_fix_only_warns(self):
        report = auditor.classify(1, report_json(CLEAN, vulnerable()))
        self.assertEqual(auditor.exit_code(report), 0)
        self.assertIn("nothing to upgrade to yet", auditor.console(report))
        self.assertIn("| — | warning |", auditor.markdown(report))

    def test_one_fixable_advisory_fails_among_unfixable_ones(self):
        output = report_json(vulnerable(), vulnerable("2.0.0", name="jinja2"))
        report = auditor.classify(1, output)
        self.assertEqual(auditor.exit_code(report), 1)
        self.assertIn("jinja2 1.0.0: CVE-0000-0001 (fixed in 2.0.0)", auditor.console(report))

    def test_skipped_dependencies_are_not_a_clean_result(self):
        skipped = {"name": "ghost", "skip_reason": "not found on PyPI"}
        for returncode, dependencies in ((0, [CLEAN, skipped]), (1, [vulnerable("2"), skipped])):
            with self.subTest(returncode=returncode):
                report = auditor.classify(returncode, report_json(*dependencies))
                self.assertEqual(auditor.exit_code(report), 2)
                self.assertIn("ghost", report.error)
        # What was found before the gap is still listed.
        self.assertEqual(len(report.findings), 1)

    def test_crashes_and_unreadable_reports_are_incomplete(self):
        cases = {
            "network": (1, ""),
            "not json": (0, "Traceback"),
            "wrong shape": (0, '{"fixes": []}'),
            "not a mapping": (0, "[]"),
            "missing keys": (1, '{"dependencies": [{"name": "click"}]}'),
            "nothing audited": (0, report_json()),
            "failure without advisory": (1, report_json(CLEAN)),
            "other exit code": (2, report_json(CLEAN)),
        }
        for label, (returncode, output) in cases.items():
            with self.subTest(label):
                self.assertEqual(self.verdict(returncode, output), 2)


class Run(unittest.TestCase):
    def run_main(self, outcomes, actions=False):
        """Run the CLI with canned pip-audit results; nothing touches the network."""
        with tempfile.TemporaryDirectory() as directory:
            summary = Path(directory) / "summary.md"
            with (
                patch.dict(os.environ, {"GITHUB_ACTIONS": "true" if actions else ""}),
                patch.object(auditor, "export_requirements"),
                patch.object(auditor.subprocess, "run", side_effect=outcomes) as run,
                patch.object(auditor.time, "sleep") as sleep,
                contextlib.redirect_stdout(io.StringIO()) as output,
                contextlib.redirect_stderr(io.StringIO()),
            ):
                code = auditor.main(["--summary", str(summary)])
            return code, run, sleep, output.getvalue(), summary.read_text(encoding="utf-8")

    def result(self, code, output="", errors=""):
        return subprocess.CompletedProcess([], code, output, errors)

    def test_persistent_failure_exits_two_after_three_attempts(self):
        offline = self.result(1, "", "ConnectionError\n")
        code, run, sleep, output, summary = self.run_main([offline] * 3, actions=True)
        self.assertEqual(code, 2)
        self.assertEqual(run.call_count, 3)
        self.assertEqual(sleep.call_args_list, [call(5), call(15)])
        self.assertIn("could not be completed", output)
        self.assertIn("::warning title=Dependency audit::", output)
        self.assertIn("**Incomplete**", summary)

    def test_transient_failure_recovers(self):
        timeout = subprocess.TimeoutExpired("pip-audit", auditor.TIMEOUT_SECONDS)
        code, run, sleep, _, _ = self.run_main([timeout, self.result(0, report_json(CLEAN))])
        self.assertEqual(code, 0)
        self.assertEqual(run.call_count, 2)
        sleep.assert_called_once_with(5)

    def test_findings_are_annotated_only_in_actions(self):
        found = self.result(1, report_json(vulnerable()))
        for actions in (False, True):
            with self.subTest(actions=actions):
                code, _, sleep, output, summary = self.run_main([found], actions)
                self.assertEqual(code, 0)
                sleep.assert_not_called()
                self.assertEqual("::warning" in output, actions)
                self.assertIn("CVE-0000-0001", summary)

    def test_failed_export_is_incomplete(self):
        with (
            patch.object(auditor, "export_requirements", side_effect=OSError("no uv")),
            patch.object(auditor, "audit") as audit,
            contextlib.redirect_stdout(io.StringIO()),
        ):
            self.assertEqual(auditor.main(["--summary", ""]), 2)
        audit.assert_not_called()


if __name__ == "__main__":
    unittest.main()
