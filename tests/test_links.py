import json, re, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pipeline.categories import CATEGORIES
from pipeline.links import render_links, regenerate_links, escape_markdown_text
from pipeline.cli import main

def entry(rid, category="design-ui-ux", title="A title", creator="someone",
          url=None):
    return {"reel_id": rid, "title": title, "creator_username": creator,
            "source_url": url or f"https://www.instagram.com/reel/{rid}/",
            "category": category, "path": f"reels/{rid}/"}

class TestLinks(unittest.TestCase):
    def test_grouping_and_counts_all_categories(self):
        reels = [entry("AAA", "ai-coding"), entry("BBB", "ai-coding"),
                 entry("CCC", "other")]
        out = render_links(reels)
        for slug, (name, _d, _k) in CATEGORIES.items():
            self.assertIn(f"## {name} (`{slug}`)", out)
        self.assertIn("## AI Coding (`ai-coding`) (2)", out)
        self.assertIn("## Other (`other`) (1)", out)
        self.assertIn("## Product Management (`product-management`) (0)", out)
        self.assertIn("3 entries.", out)

    def test_every_entry_exactly_once_with_source_url(self):
        reels = [entry(f"ID{i:03d}", list(CATEGORIES)[i % len(CATEGORIES)])
                 for i in range(25)]
        out = render_links(reels)
        for r in reels:
            self.assertEqual(out.count(f"]({r['source_url']})"), 1, r["reel_id"])
            self.assertEqual(out.count(f"[Package](reels/{r['reel_id']}/)"), 1)
        self.assertEqual(len(re.findall(r"^- \[", out, re.M)), 25)

    def test_missing_creator_graceful(self):
        out = render_links([entry("UgkxFXM1klwVNL7hurB-6IN8IUEML-YHeH_i",
                                  "ai-coding", creator=None,
                                  url="https://youtube.com/post/UgkxFXM1klwVNL7hurB-6IN8IUEML-YHeH_i")])
        self.assertIn("creator unknown (needs review)", out)
        self.assertNotIn("@None", out)
        self.assertNotIn("@unknown", out)

    def test_markdown_escaping(self):
        out = render_links([entry("ESC", title="A [bracket] and \\ slash\nnewline `code`")])
        self.assertIn(r"[A \[bracket\] and \\ slash newline \`code\`]", out)
        self.assertEqual(escape_markdown_text("a\n\n b"), "a b")

    def test_unknown_category_falls_back_to_other(self):
        out = render_links([entry("ZZZ", category="not-a-category")])
        other = out.split("## Other (`other`) (1)")[1]
        self.assertIn("ZZZ", other)

    def test_regenerate_idempotent_and_cli(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "index.json").write_text(json.dumps(
                {"reels": [entry("AAA"), entry("BBB", "ai-agents")]}))
            self.assertEqual(regenerate_links(root), 2)
            first = (root / "LINKS.md").read_bytes()
            self.assertEqual(main(["links", "--root", str(root)]), 0)
            self.assertEqual((root / "LINKS.md").read_bytes(), first)

    def test_ingest_regenerates_links(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td) / "lib"; root.mkdir()
            payload = Path(td) / "payload.json"
            payload.write_text(json.dumps({"creator_username": "example",
                                           "provider": "test"}))
            self.assertEqual(main(
                ["ingest", "https://www.instagram.com/reel/DhbFapateJF/",
                 "--root", str(root), "--payload", str(payload),
                 "--title", "Agents", "--tags", "ai-agents,mcp"]), 0)
            links = (root / "LINKS.md").read_text()
            self.assertIn("https://www.instagram.com/reel/DhbFapateJF/", links)
            self.assertIn("[Package](reels/DhbFapateJF/)", links)
            self.assertIn("1 entries.", links)

if __name__ == "__main__":
    unittest.main()
