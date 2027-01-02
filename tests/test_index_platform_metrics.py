import json, tempfile, unittest
from pathlib import Path
from pipeline.core import (ReelPackage, backfill_index, index_entry,
                           normalise_metrics, platform_from_url)

class PlatformTests(unittest.TestCase):
    def test_platform_from_url(self):
        self.assertEqual(platform_from_url("https://www.instagram.com/reel/X/"), "instagram")
        self.assertEqual(platform_from_url("https://www.youtube.com/shorts/X"), "youtube")
        self.assertEqual(platform_from_url("https://youtube.com/post/X"), "youtube")
        self.assertEqual(platform_from_url("https://youtu.be/X"), "youtube")
        self.assertIsNone(platform_from_url("https://example.com/x"))
        self.assertIsNone(platform_from_url(None))

    def test_normalise_aliases_and_nulls(self):
        self.assertEqual(normalise_metrics({"like_count": 5, "play_count": 9, "comment_count": 2}),
                         {"likes": 5, "views": 9, "comments": 2})
        self.assertEqual(normalise_metrics({"likes": 0}), {"likes": 0, "views": None, "comments": None})
        self.assertEqual(normalise_metrics({}), {"likes": None, "views": None, "comments": None})
        self.assertEqual(normalise_metrics({"likes": True, "views": "12"}),
                         {"likes": None, "views": None, "comments": None})

    def test_index_entry_carries_platform_and_engagement(self):
        pkg = ReelPackage(reel_id="abc123", source_url="https://www.youtube.com/shorts/abc123",
                          metrics={"view_count": 42, "like_count": 3})
        e = index_entry(pkg)
        self.assertEqual(e["platform"], "youtube")
        self.assertEqual(e["engagement"], {"likes": 3, "views": 42, "comments": None})

    def test_backfill_preserves_fields_and_subcategory(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "reels" / "r1").mkdir(parents=True)
            (root / "reels" / "r1" / "metadata.json").write_text(json.dumps(
                {"platform": "youtube", "metrics": {"view_count": 7}}))
            idx = {"schema_version": 1, "updated_at": None, "reels": [
                {"reel_id": "r1", "source_url": "https://www.youtube.com/shorts/r1",
                 "category": "design-ui-ux", "subcategory": "ui-motion", "path": "reels/r1/"},
                {"reel_id": "r2", "source_url": "https://www.instagram.com/reel/r2/",
                 "category": "other", "subcategory": None, "path": "reels/r2/"}]}
            (root / "index.json").write_text(json.dumps(idx))
            out = backfill_index(root)["reels"]
            self.assertEqual(out[0]["platform"], "youtube")
            self.assertEqual(out[0]["engagement"]["views"], 7)
            self.assertEqual(out[0]["subcategory"], "ui-motion")
            self.assertEqual(out[1]["platform"], "instagram")
            self.assertEqual(out[1]["engagement"], {"likes": None, "views": None, "comments": None})
            # idempotent apart from updated_at
            again = backfill_index(root)["reels"]
            self.assertEqual(out, again)

    def test_real_index_complete(self):
        root = Path(__file__).resolve().parent.parent
        reels = json.loads((root / "index.json").read_text())["reels"]
        self.assertTrue(all(r.get("platform") in ("instagram", "youtube") for r in reels))
        self.assertTrue(all(set((r.get("engagement") or {}).keys()) == {"likes", "views", "comments"}
                            for r in reels))
        design = [r for r in reels if r.get("category") == "design-ui-ux"]
        self.assertTrue(all(r.get("subcategory") for r in design))

if __name__ == "__main__":
    unittest.main()
