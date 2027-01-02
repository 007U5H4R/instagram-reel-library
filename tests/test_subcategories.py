"""design-ui-ux subcategories (subcat-v1, adopted 2027-01-02)."""
import json
import tempfile
import unittest
from pathlib import Path

from pipeline.categories import (
    SUBCATEGORIES,
    SUBCATEGORY_CRITERIA,
    SUBCAT_CRITERIA_INSTRUCTIONS,
    SUBCAT_CRITERIA_VERSION,
    regenerate_category_pages,
    subcategory_problems,
    valid_subcategory,
)
from pipeline.links import render_links, regenerate_links

ROOT = Path(__file__).resolve().parent.parent


class TestSubcategoryTaxonomy(unittest.TestCase):
    def test_eight_subcategories_with_criteria(self):
        self.assertEqual(len(SUBCATEGORIES), 8)
        self.assertEqual(set(SUBCATEGORY_CRITERIA), set(SUBCATEGORIES))
        for slug, text in SUBCATEGORY_CRITERIA.items():
            self.assertGreater(len(text), 40, slug)

    def test_version_and_instructions(self):
        self.assertEqual(SUBCAT_CRITERIA_VERSION, "subcat-v1")
        self.assertIn("exactly one", SUBCAT_CRITERIA_INSTRUCTIONS)

    def test_valid_subcategory_design_only(self):
        self.assertEqual(valid_subcategory("design-ui-ux", "ui-motion"),
                         "ui-motion")
        self.assertIsNone(valid_subcategory("ai-coding", "ui-motion"))
        self.assertIsNone(valid_subcategory("design-ui-ux", "nope"))
        self.assertIsNone(valid_subcategory("design-ui-ux", None))

    def test_invalid_subcategory_rejected(self):
        self.assertTrue(subcategory_problems("design-ui-ux", "nope"))
        self.assertTrue(subcategory_problems("ai-coding", "ui-motion"))
        self.assertEqual(subcategory_problems("design-ui-ux", "ui-motion"), [])
        self.assertEqual(subcategory_problems("design-ui-ux", None), [])
        self.assertEqual(subcategory_problems("ai-coding", None), [])


class TestBackfillCompleteness(unittest.TestCase):
    """The committed index: every design entry labelled, others null."""

    @classmethod
    def setUpClass(cls):
        cls.reels = json.loads(
            (ROOT / "index.json").read_text(encoding="utf-8"))["reels"]

    def test_all_design_entries_labelled(self):
        design = [r for r in self.reels if r["category"] == "design-ui-ux"]
        self.assertGreater(len(design), 0)
        for r in design:
            self.assertIn(r.get("subcategory"), SUBCATEGORIES, r["reel_id"])

    def test_non_design_entries_null(self):
        for r in self.reels:
            if r["category"] != "design-ui-ux":
                self.assertIsNone(r.get("subcategory"), r["reel_id"])

    def test_metadata_matches_index_for_design(self):
        for r in self.reels:
            if r["category"] != "design-ui-ux":
                continue
            meta = json.loads((ROOT / r["path"] / "metadata.json")
                              .read_text(encoding="utf-8"))
            self.assertEqual(meta.get("subcategory"), r["subcategory"],
                             r["reel_id"])


class TestRegenerationIdempotent(unittest.TestCase):
    def test_category_pages_and_links_byte_identical(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "index.json").write_text(
                (ROOT / "index.json").read_text(encoding="utf-8"),
                encoding="utf-8")
            regenerate_category_pages(root)
            regenerate_links(root)
            first = {p.name: p.read_bytes()
                     for p in (root / "categories").glob("*.md")}
            first_links = (root / "LINKS.md").read_bytes()
            regenerate_category_pages(root)
            regenerate_links(root)
            second = {p.name: p.read_bytes()
                      for p in (root / "categories").glob("*.md")}
            self.assertEqual(first, second)
            self.assertEqual(first_links, (root / "LINKS.md").read_bytes())
            # committed generated files match regeneration from index
            self.assertEqual(first["design-ui-ux.md"],
                             (ROOT / "categories" / "design-ui-ux.md")
                             .read_bytes())
            self.assertEqual(first_links,
                             (ROOT / "LINKS.md").read_bytes())

    def test_links_groups_design_by_subcategory(self):
        reels = [
            {"reel_id": "A", "title": "Loaders", "creator_username": "x",
             "source_url": "https://www.instagram.com/reel/A/",
             "category": "design-ui-ux", "subcategory": "ui-motion",
             "path": "reels/A/"},
            {"reel_id": "B", "title": "Poster", "creator_username": "y",
             "source_url": "https://www.instagram.com/reel/B/",
             "category": "design-ui-ux", "subcategory": "poster-graphic",
             "path": "reels/B/"},
            {"reel_id": "C", "title": "Unlabelled", "creator_username": "z",
             "source_url": "https://www.instagram.com/reel/C/",
             "category": "design-ui-ux", "path": "reels/C/"},
        ]
        out = render_links(reels)
        self.assertIn("### UI Motion (`ui-motion`) (1)", out)
        self.assertIn("### Poster & Graphic Styles (`poster-graphic`) (1)", out)
        self.assertIn("### Unlabelled (1)", out)


if __name__ == "__main__":
    unittest.main()
