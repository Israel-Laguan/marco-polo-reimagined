import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import lint  # noqa: E402


class NoteLintTests(unittest.TestCase):
    def test_inline_anchor_pairs_with_one_note(self):
        doc = lint.Doc("vol-2/ch-04-hunt.md", text=(
            "The hawk wears a leg label [1] with two names.\n\n"
            "## Notes\n\n[1] ✓ The author describes labels naming both the keeper and the owner."
        ))
        self.assertEqual(list(lint.c_citations(doc, {})), [])

    def test_anchor_without_notes_section_is_an_error(self):
        doc = lint.Doc("vol-2/ch-04-hunt.md", text="The hawk wears a leg label [1].")
        self.assertIn(("error", None, "citation [1] has no Note"), lint.c_citations(doc, {}))

    def test_orphaned_and_duplicate_numbers_are_errors(self):
        doc = lint.Doc("vol-2/ch-04-hunt.md", text=(
            "The hawk wears a label [1] with two names [1].\n\n## Notes\n\n"
            "[1] ✓ The author describes labels naming both the keeper and the owner.\n"
            "[1] ✓ The author describes labels naming both the keeper and the owner.\n"
            "[2] ~ The source leaves the material of the label unspecified."
        ))
        errors = [message for severity, _, message in lint.c_citations(doc, {}) if severity == "error"]
        self.assertTrue(any("body citations not sequential" in message for message in errors))
        self.assertIn("Note [1] appears 2 times", errors)
        self.assertIn("Note [2] is never cited", errors)

    def test_bold_label_after_verdict_is_an_error(self):
        doc = lint.Doc("vol-2/ch-04-hunt.md", text=(
            "## Notes\n\n[1] ✓ **Lost property.** The Book gives the officer a banner."
        ))
        self.assertTrue(any(severity == "error" and "bold" in message
                            for severity, _, message in lint.c_markers(doc, {})))
