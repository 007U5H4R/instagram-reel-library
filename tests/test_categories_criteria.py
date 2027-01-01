"""Boundary criteria v2.1: every category slug has a definition."""
import unittest

from pipeline.categories import (
    BOUNDARY_CRITERIA,
    CATEGORIES,
    CRITERIA_INSTRUCTIONS,
    CRITERIA_VERSION,
)


class TestBoundaryCriteria(unittest.TestCase):
    def test_criteria_cover_exactly_the_taxonomy(self):
        self.assertEqual(set(BOUNDARY_CRITERIA), set(CATEGORIES))
        self.assertEqual(len(BOUNDARY_CRITERIA), 10)

    def test_criteria_are_substantive(self):
        for slug, text in BOUNDARY_CRITERIA.items():
            self.assertGreater(len(text), 40, slug)

    def test_version_and_instructions(self):
        self.assertEqual(CRITERIA_VERSION, "v2.1")
        self.assertIn("exactly one", CRITERIA_INSTRUCTIONS)


if __name__ == "__main__":
    unittest.main()
