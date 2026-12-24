import json
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import edition


class EditionTest(unittest.TestCase):
    def test_manifest_orders_every_manuscript_file(self):
        manifest = edition.load()
        self.assertRegex(manifest["version"], edition.VERSION)
        self.assertEqual([len(volume["files"]) for volume in manifest["volumes"]], [17, 19, 16])
        for volume in manifest["volumes"]:
            self.assertTrue(volume["files"][0].startswith("front-01-"))
            self.assertTrue(volume["files"][-1].startswith("back-02-"))

    def load(self, count, **extra):
        """Load a manifest of `count` one-file volumes; `extra` goes into each volume."""
        with TemporaryDirectory() as tmp:
            volumes = []
            for i in range(1, count + 1):
                directory = Path(tmp, f"vol-{i}")
                directory.mkdir()
                (directory / "ch-01.md").write_text("# Chapter I-1\n")
                volumes.append({"id": f"vol{i}", "directory": f"vol-{i}", "number": edition.roman(i),
                                "title": "T", "files": ["ch-01.md"], **extra})
            path = Path(tmp, "edition.json")
            path.write_text(json.dumps({"version": "0.1.0", "title": "Book: Subtitle", "slug": "book", "author": "A",
                                        "author_url": "https://example.org", "rights": "R", "volumes": volumes}))
            return edition.load(path)

    def test_any_number_of_volumes_without_covers(self):
        self.assertEqual([edition.roman(i) for i in (1, 4, 9, 14, 19)], ["I", "IV", "IX", "XIV", "XIX"])
        for count in (1, 4):
            manifest = self.load(count)
            self.assertEqual(len(manifest["volumes"]), count)
            self.assertEqual(edition.file_suffixes(manifest["volumes"][0]), (".pdf", ".txt", ".epub"))
        with self.assertRaisesRegex(ValueError, "series order"):
            self.load(0)

    def test_endpapers_need_a_cover_and_a_cover_needs_its_image(self):
        with self.assertRaisesRegex(ValueError, "endpapers need a cover"):
            self.load(1, endpapers={"front": "a.jpg", "back": "b.jpg"})
        with self.assertRaisesRegex(ValueError, "cover image is missing"):
            self.load(1, cover={"image": "none.png", "colour": "000000", "credit": ""})

    def test_epub_identifier_never_changes(self):
        # Readers' bookmarks hang on it: a new title or version must not touch the slug.
        self.assertEqual(edition.load()["slug"], "the-book-of-the-million")

    def test_signoff_is_bound_to_owner_and_proof(self):
        candidate = {"run": "734", "attempt": "2", "head": "a" * 40}
        body = "Proof: 734.5 " + candidate["head"] + "\n" + "\n".join(
            f"- [x] {item}" for item in edition.REVIEW_ITEMS
        ) + "\nFindings: None."
        approval = {"user": {"id": 42}, "state": "approved",
                    "environments": [{"name": "book-signoff"}]}
        comment = {"user": {"id": 42}, "body": body}
        self.assertTrue(edition.approved(candidate, 42, [comment], [approval]))
        # The attempt in the comment is informational; only run and head must match.
        self.assertTrue(edition.approved({**candidate, "attempt": "9"}, 42, [comment], [approval]))
        # A stale comment (wrong run/head) is ignored; the approval alone gates.
        self.assertTrue(edition.approved({**candidate, "head": "b" * 40}, 42, [comment], [approval]))
        self.assertTrue(edition.approved({**candidate, "run": "999"}, 42, [comment], [approval]))
        # No comment at all is acceptable when the owner approved book-signoff.
        self.assertTrue(edition.approved(candidate, 42, [], [approval]))
        self.assertFalse(edition.approved(candidate, 7, [comment], [approval]))
        self.assertFalse(edition.approved(candidate, 42, [
            {**comment, "body": body.replace("- [x]", "- [ ]", 1)}
        ], [approval]))
        self.assertFalse(edition.approved(candidate, 42, [comment], []))
        self.assertFalse(edition.approved(candidate, 42, [comment],
                                          [{**approval, "user": {"id": 7}}]))
        self.assertFalse(edition.approved(candidate, 42, [comment],
                                          [{**approval, "state": "rejected"}]))


if __name__ == "__main__":
    unittest.main()
