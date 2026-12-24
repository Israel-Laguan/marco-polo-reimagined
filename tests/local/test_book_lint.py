"""This book's own lint: people's names and Ramusio provenance."""

import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path[:0] = [str(Path(__file__).resolve().parents[2] / d) for d in ("tools", "tools/local")]
import lint  # noqa: E402
import lint_rules  # noqa: E402


class CharacterNameLintTests(unittest.TestCase):
    def test_modern_name_is_allowed_as_a_gloss_and_rejected_bare(self):
        rel = "vol-1/ch-03-second-setting-forth.md"
        ctx = {"gaz_rows": []}
        glossed = lint.Doc(rel, text="Bundukdar (Baibars) marched into Armenia.")
        self.assertEqual(list(lint.c_name_policy(glossed, ctx)), [])

        bare = lint.Doc(rel, text="Baibars marched into Armenia.")
        self.assertEqual(list(lint.c_name_policy(bare, ctx)), [
            ("error", 1, "“Baibars” used bare; the book form for this person is “Bundukdar” (S-05)"),
        ])

    def test_missing_first_gloss_is_an_error_even_when_supplied_later(self):
        doc = lint.Doc("vol-1/ch-03-second-setting-forth.md", text=(
            "Bundukdar led the army.\n\nBundukdar (Baibars) marched into Armenia."
        ))
        self.assertEqual(list(lint.c_name_policy(doc, {"gaz_rows": []})), [
            ("error", 1, "first mention of “Bundukdar” has no gloss (Baibars) (S-05)"),
        ])


class RamusioLintTests(unittest.TestCase):
    @patch.object(lint_rules, "ramusio_hits", return_value=[0])
    def test_ramusio_provenance_belongs_in_the_anchored_note(self, _hits):
        prose = "The cats approach against the wind [1] so their quarry cannot scent them."
        note = "[1] ~ Ramusio-only. The precaution is familiar to hunters."
        doc = lint.Doc("vol-2/ch-04-hunt.md", text=f"{prose}\n\n## Notes\n\n{note}")
        self.assertEqual(list(lint_rules.c_ramusio(doc, {})), [])

        for details in ("", "\n\n## Notes\n\n[1] ~ The precaution is familiar to hunters."):
            with self.subTest(details=details):
                missing = lint.Doc(doc.rel, text=prose + details)
                self.assertEqual(list(lint_rules.c_ramusio(missing, {})), [
                    ("error", 1, "Ramusio passage needs a provenance label in an anchored Note")
                ])

        unanchored = lint.Doc(doc.rel, text=prose.replace(" [1]", ""))
        self.assertEqual(list(lint_rules.c_ramusio(unanchored, {})), [
            ("warning", 1, "possible Ramusio passage without a note anchor")
        ])


class ProfileTests(unittest.TestCase):
    def test_registered_in_every_profile(self):
        for profile in lint.PROFILES.values():
            self.assertIn("captions", profile)
            self.assertIn("headings", profile)
