import json, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pipeline.core import parse_reel_url, ReelError, is_duplicate, validate_package, load_index
from pipeline.cli import main

def make_payload(d):
    p = Path(d) / "payload.json"
    p.write_text(json.dumps({
        "creator_username": "example", "caption": "Hello agents",
        "published_at": "2026-01-01T00:00:00Z", "duration_seconds": 12,
        "metrics": {"likes": 1}, "provider": "test",
        "transcript_segments": [{"start": 0, "end": 5, "speaker": "Speaker 1",
                                 "text": "Build an AI agent with MCP.", "uncertain": False}],
        "on_screen_text": "AI AGENTS", "visual_observations": [
            {"timestamp": "00:02", "observation": "Presenter shows a code editor."}]}))
    return p

class TestPipeline(unittest.TestCase):
    def test_parse_valid(self):
        self.assertEqual(parse_reel_url("https://www.instagram.com/reel/DhbFapateJF/"), "DhbFapateJF")
        self.assertEqual(parse_reel_url("https://www.instagram.com/reels/DhbFapateJF?igsh=x"), "DhbFapateJF")

    def test_parse_invalid(self):
        for bad in ["", "not a url", "https://example.com/reel/DhbFapateJF/",
                    "https://www.instagram.com/explore/", "https://www.instagram.com/reel/"]:
            with self.assertRaises(ReelError):
                parse_reel_url(bad)

    def test_ingest_duplicate_and_validate(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td) / "lib"; root.mkdir()
            args = ["ingest", "https://www.instagram.com/reel/DhbFapateJF/", "--root", str(root),
                    "--payload", str(make_payload(td)), "--title", "Agents", "--tags", "ai-agents,mcp"]
            self.assertEqual(main(args), 0)
            d = root / "reels" / "DhbFapateJF"
            for f in ["source.md", "metadata.json", "transcript.md", "visual_analysis.md", "analysis.md", "timestamps.json"]:
                self.assertTrue((d / f).exists() and (d / f).stat().st_size > 0, f)
            self.assertIn("00:00–00:05 | Speaker 1", (d / "transcript.md").read_text())
            self.assertIn("code editor", (d / "visual_analysis.md").read_text())
            self.assertNotIn("code editor", (d / "transcript.md").read_text())
            self.assertEqual(validate_package(root, "DhbFapateJF"), [])
            idx = load_index(root)
            self.assertEqual(idx["reels"][0]["reel_id"], "DhbFapateJF")
            self.assertEqual(idx["reels"][0]["status"], "COMPLETED")
            self.assertTrue(is_duplicate(root, "DhbFapateJF"))
            self.assertEqual(main(args), 2)  # duplicate refused
            self.assertEqual(main(["validate-url", "https://example.com/x"]), 2)  # invalid URL

    def test_no_speech_marker(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td) / "lib"; root.mkdir()
            p = Path(td) / "p.json"; p.write_text(json.dumps({"provider": "test"}))
            self.assertEqual(main(["ingest", "https://www.instagram.com/reel/Abc123XYZ_-/",
                                   "--root", str(root), "--payload", str(p)]), 0)
            self.assertIn("No speech detected", (root / "reels/Abc123XYZ_-/transcript.md").read_text())

if __name__ == "__main__":
    unittest.main()

class TestCategories(unittest.TestCase):
    def test_classify_and_pages(self):
        from pipeline.categories import classify, regenerate_category_pages
        self.assertEqual(classify("Make it realistic with three.js", ["rendering"], ""), "3d-rendering")
        self.assertEqual(classify("Claude Code animation styles", ["claudecode"], ""), "ai-coding")
        self.assertEqual(classify("Random thing", [], "nothing relevant"), "other")
        with tempfile.TemporaryDirectory() as td:
            root = Path(td) / "lib"; root.mkdir()
            args = ["ingest", "https://www.instagram.com/reel/DhbFapateJF/", "--root", str(root),
                    "--payload", str(make_payload(td)), "--title", "Agents", "--tags", "ai-agents,mcp",
                    "--summary", "Agent with MCP demo."]
            self.assertEqual(main(args), 0)
            entry = load_index(root)["reels"][0]
            self.assertEqual(entry["category"], "ai-agents")
            self.assertEqual(entry["summary"], "Agent with MCP demo.")
            self.assertIn("ai-agents", (root / "categories/README.md").read_text())
            self.assertIn("DhbFapateJF", (root / "categories/ai-agents.md").read_text())
