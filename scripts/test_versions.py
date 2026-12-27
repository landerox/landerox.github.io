"""Release checks for the working tree, separate from the weekly trial lockfile."""

import json
import re
import tomllib
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


class VersionContracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.metadata = tomllib.loads(read("pyproject.toml"))
        cls.lock = {p["name"]: p["version"] for p in tomllib.loads(read("uv.lock"))["package"]}
        cls.hooks = read(".pre-commit-config.yaml")
        cls.config = yaml.safe_load(cls.hooks)

    def published(self, path, *labels):
        text = read(path)
        for label in labels:
            with self.subTest(path=path, expected=label):
                self.assertTrue(label in text, f"{path} should include {label!r}")

    def test_project_version(self):
        project = self.metadata["project"]
        self.assertEqual(project["version"], self.metadata["tool"]["commitizen"]["version"])
        self.assertEqual(project["version"], self.lock[project["name"]])
        self.assertEqual(project["readme"], "README.md")

    def test_current_baseline(self):
        # Later SemVer bumps leave the single baseline and its original link in place.
        changelog = read("CHANGELOG.md")
        headings = re.findall(r"^## (.+)$", changelog, re.MULTILINE)
        self.assertEqual(len(headings), 1, headings)
        tag = re.match(r"\[(v\d+\.\d+\.\d+)\]", headings[0])
        self.assertIsNotNone(tag)
        repository = self.metadata["project"]["urls"]["Repository"]
        self.assertIn(f"[{tag[1]}]: {repository}/releases/tag/{tag[1]}", changelog)
        self.assertNotRegex(changelog, r"(?im)^#{2,3} \[?(?:unreleased|added|changed|fixed|removed)\]?\s*$")

    def test_python_versions(self):
        floor = self.metadata["project"]["requires-python"].removeprefix(">=")
        interpreter = read(".python-version").strip()
        self.assertGreaterEqual(tuple(map(int, interpreter.split("."))), tuple(map(int, floor.split("."))))
        self.assertEqual(self.metadata["tool"]["ruff"]["target-version"], "py" + floor.replace(".", ""))
        self.published("CHANGELOG.md", f"Python {floor} or later", f"Python {interpreter}")

    def test_generator_and_ui(self):
        engine, ui = self.lock["zensical"], self.lock["zensical-ui"]
        for path in ("CHANGELOG.md", "docs/runbook.md"):
            self.published(path, f"Zensical {engine}", f"`zensical-ui` {ui}")
        self.published("docs/tooling.md", f"`zensical` {engine}", f"`zensical-ui` {ui}")
        self.published("docs/decisions.md", f"zensical/releases/tag/v{engine})", f"ui/releases/tag/v{ui})")
        self.published("docs/design.md", f"Zensical {engine} / UI {ui}")

    def test_hook_releases(self):
        linters = {"eslint", "stylelint"}
        found = set()
        # YAML parsing discards the frozen tag comments. Index them by SHA.
        releases = dict(re.findall(
            r"rev: ([a-f0-9]{40}) +# frozen: v(\d+\.\d+\.\d+)$", self.hooks, re.MULTILINE
        ))
        for repo in self.config["repos"]:
            if repo["repo"] != "local":
                self.assertIn(repo["rev"], releases, repo["repo"])
            for hook in repo["hooks"]:
                name = hook["id"]
                # autoupdate only moves rev, leaving the npm packages untouched.
                for dependency in hook.get("additional_dependencies", []):
                    self.assertRegex(dependency, r"@\d+\.\d+\.\d+$", name)
                if name in linters:
                    found.add(name)
                    version = releases[repo["rev"]]
                    self.assertIn(f"{name}@{version}", hook["additional_dependencies"])
                    self.published("docs/tooling.md", f"`{name}` {version}")
        self.assertEqual(found, linters)

    def test_ci_tools(self):
        inputs = {
            "astral-sh/setup-uv": "version",
            "actions/setup-node": "node-version",
            "extractions/setup-just": "just-version",
        }
        versions = {action: {} for action in inputs}
        revisions = {}
        for path in (ROOT / ".github/workflows").glob("*.yml"):
            for job in yaml.safe_load(read(path))["jobs"].values():
                for step in job.get("steps", []):
                    if "uses" not in step:
                        continue
                    action, _, revision = step["uses"].partition("@")
                    # CodeQL init, analyze and upload-sarif share one release.
                    repo = "/".join(action.split("/")[:2])
                    self.assertRegex(revision, r"^[a-f0-9]{40}$", f"{path.name}: {action}")
                    self.assertEqual(revisions.setdefault(repo, revision), revision, f"{path.name}: {action}")
                    if action in inputs:
                        version = step["with"][inputs[action]]
                        self.assertRegex(version, r"^\d+\.\d+\.\d+$")
                        previous = versions[action].setdefault(path.name, version)
                        self.assertEqual(previous, version, f"{path.name}: {action}")
        for action, pins in versions.items():
            expected = {"ci.yml", "quality.yml", "uv-report.yml"}
            if action == "extractions/setup-just":
                expected.add("link-report.yml")
            self.assertFalse(expected - pins.keys(), f"{action} missing in {expected - pins.keys()}")
            self.assertEqual(len(set(pins.values())), 1, pins)
        node = self.config["default_language_version"]["node"]
        self.assertEqual(set(versions["actions/setup-node"].values()), {node})
        uv = versions["astral-sh/setup-uv"]["ci.yml"]
        just = versions["extractions/setup-just"]["ci.yml"]
        self.published("CHANGELOG.md", f"Node.js {node} LTS", f"`uv` {uv}", f"`just` {just}")

    def test_lighthouse(self):
        cli = re.search(r'lhci := "@lhci/cli@([\d.]+)"', read("Justfile"))[1]
        self.published("docs/tooling.md", f"Lighthouse CI {cli}")
        self.published("CHANGELOG.md", f"`@lhci/cli` {cli}")
        self.published("docs/decisions.md", f"lighthouse-ci/releases/tag/v{cli})")

    def test_required_checks(self):
        # A required context that no job reports leaves every PR unmergeable,
        # so a job rename or a paths filter has to reach the ruleset too.
        reported = set()
        for path in (ROOT / ".github/workflows").glob("*.yml"):
            workflow = yaml.safe_load(read(path))
            # YAML 1.1 reads the bare key `on` as True.
            triggers = workflow[True]
            if "pull_request" not in triggers:
                continue
            if {"paths", "paths-ignore"} & set(triggers["pull_request"] or {}):
                continue
            reported.update(job.get("name", key) for key, job in workflow["jobs"].items())
        ruleset = json.loads(read(".github/rulesets/main-process.json"))
        required = [
            check["context"]
            for rule in ruleset["rules"]
            if rule["type"] == "required_status_checks"
            for check in rule["parameters"]["required_status_checks"]
        ]
        self.assertTrue(required)
        for context in required:
            with self.subTest(context=context):
                self.assertIn(context, reported)


if __name__ == "__main__":
    unittest.main()
