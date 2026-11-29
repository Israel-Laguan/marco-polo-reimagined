"""Keep the release approval off commits' staging proof runs."""

from pathlib import Path
import unittest

import yaml


WORKFLOWS = Path(__file__).resolve().parents[1] / ".github/workflows"


def workflow(name):
    return yaml.load((WORKFLOWS / name).read_text(encoding="utf-8"), Loader=yaml.BaseLoader)


class WorkflowTest(unittest.TestCase):
    def test_signoff_lives_only_on_release_pull_requests(self):
        ci = workflow("ci.yml")
        self.assertEqual(set(ci["on"]), {"pull_request", "push", "workflow_dispatch"})
        self.assertEqual(ci["on"]["pull_request"]["branches"], ["staging", "main"])
        self.assertEqual(ci["on"]["push"]["branches"], ["staging", "main"])

        signoff = ci["jobs"]["signoff"]
        self.assertEqual(signoff["environment"], "book-signoff")
        self.assertIn("main", signoff["if"])
        self.assertEqual(signoff["needs"], "latex")

        signoff_name = signoff["name"]
        for name, job in ci["jobs"].items():
            if name == "signoff":
                continue
            self.assertNotIn("environment", job)
            self.assertNotEqual(job.get("name"), signoff_name)

    def test_latex_check_runs_on_prs_and_full_proof_runs_after_signoff(self):
        ci = workflow("ci.yml")
        self.assertEqual(ci["jobs"]["latex"]["name"], "LaTeX checks")
        build = ci["jobs"]["build"]
        self.assertEqual(build["name"], "Manuscript checks and proof")
        self.assertEqual(build["needs"], "signoff")
        self.assertIn("main", build["if"])
        for stage in ("content", "code", "editorial", "latex", "signoff", "build"):
            self.assertIn(stage, ci["jobs"])

    def test_release_publishes_from_an_approved_proof(self):
        release = workflow("book-release.yml")
        publish = release["jobs"]["publish"]
        self.assertIn("github_release.py publish", " ".join(
            step.get("run", "") for step in publish["steps"]))