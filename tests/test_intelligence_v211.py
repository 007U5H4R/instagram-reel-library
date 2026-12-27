import argparse, hashlib, importlib.util, json, os, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("intelligence", ROOT / "scripts" / "intelligence.py")
intel = importlib.util.module_from_spec(spec); spec.loader.exec_module(intel)

def reel(rid, creator, title, summary=""):
    return {"reel_id": rid, "creator_username": creator, "title": title,
            "summary": summary, "category": "other", "tags": []}

def indep(reels):
    # source_independence reads reels/<id>/metadata+transcript if present;
    # synthetic IDs have none, which is the missing-metadata path.
    return intel.source_independence(reels)

class TestIndependenceSemantics(unittest.TestCase):
    def test_six_reels_one_creator_not_independent(self):
        reels = [reel(f"R{i}", "solo", f"alpha{i} bravo{i} charlie{i}") for i in range(6)]
        data = indep(reels)
        m = intel.independence_metrics([r["reel_id"] for r in reels], data)
        self.assertEqual(m["unique_reels"], 6)
        self.assertEqual(m["unique_creators"], 1)
        self.assertEqual(m["independent_source_clusters"], 1)
        self.assertTrue(all(v["independence"] == "not-detected-as-related"
                            for v in data["reels"].values()))

    def test_six_reels_six_creators(self):
        reels = [reel(f"R{i}", f"creator{i}", f"alpha{i} bravo{i} charlie{i}") for i in range(6)]
        data = indep(reels)
        m = intel.independence_metrics([r["reel_id"] for r in reels], data)
        self.assertEqual(m["unique_creators"], 6)
        self.assertEqual(m["independent_source_clusters"], 6)
        # still never "confirmed" from absence of similarity
        self.assertNotIn("confirmed-independent", m["independence_states"])

    def test_same_series_likely_related(self):
        reels = [reel("R1", "solo", "planner dashboard habits sleep part 1"),
                 reel("R2", "solo", "planner dashboard habits sleep part 2")]
        data = indep(reels)
        self.assertEqual(data["summary"]["multi_reel_families"], 1)
        self.assertTrue(all(v["independence"] == "likely-related" for v in data["reels"].values()))
        self.assertTrue(data["family_link_reasons"])

    def test_unknown_creator_never_independent(self):
        reels = [reel("R1", "", "alpha topic"), reel("R2", None, "beta topic"),
                 reel("R3", "known", "gamma topic")]
        data = indep(reels)
        self.assertEqual(data["reels"]["R1"]["independence"], "unknown-independence")
        m = intel.independence_metrics(["R1", "R2", "R3"], data)
        self.assertEqual(m["unique_creators"], 1)
        self.assertEqual(m["unknown_creator_reels"], 2)
        self.assertEqual(m["independent_source_clusters"], 1)

    def test_near_duplicate_different_creators(self):
        t = "magnetic cursor physics spring animation loading states dashboard"
        reels = [reel("R1", "alice", t), reel("R2", "bob", t)]
        data = indep(reels)
        self.assertEqual(data["summary"]["multi_reel_families"], 1)
        m = intel.independence_metrics(["R1", "R2"], data)
        self.assertEqual(m["unique_creators"], 2)
        self.assertEqual(m["independent_source_clusters"], 1)

    def test_repost_different_metadata(self):
        reels = [reel("R1", "alice", "spring physics cursor motion design system"),
                 reel("R2", "bob", "spring physics cursor motion design system repost")]
        data = indep(reels)
        self.assertTrue(any(v["independence"] == "likely-related" for v in data["reels"].values()))

    def test_mixed_independent_and_related(self):
        reels = [reel("R1", "solo", "planner dashboard habits sleep part 1"),
                 reel("R2", "solo", "planner dashboard habits sleep part 2"),
                 reel("R3", "other", "volumetric fog rendering scene"),
                 reel("R4", "", "mystery content")]
        data = indep(reels)
        m = intel.independence_metrics(["R1", "R2", "R3", "R4"], data)
        self.assertEqual(m["independent_source_clusters"], 2)  # solo family + other; unknown excluded
        self.assertIn("uncertainty_flags", m)

    def test_no_confirmed_independent_anywhere(self):
        data = indep([reel(f"R{i}", f"c{i}", f"topic {i} words{i}") for i in range(10)])
        self.assertNotIn("confirmed-independent", data["summary"]["independence_states"])

def tech(tid, name, reels, excerpts_per_reel=1, ev="demonstrated"):
    return {"id": tid, "name": name, "description": name, "domain": "design-ux",
            "mechanism": {"trigger": "t", "output": "o"}, "source_reels": reels,
            "evidence_type": ev,
            "evidence": [{"reel_id": r, "provenance": [
                {"source_file": "visual_analysis.md", "section": "visual",
                 "evidence_type": ev, "alias": f"{name.lower()}{k}",
                 "context": f"{name} excerpt {k} in {r}"}
                for k in range(excerpts_per_reel)]} for r in reels]}

def fake_indep(mapping):
    return {"reels": {rid: {"creator": c, "creator_cluster": c,
                            "content_family": "FAM-" + rid, "family_size": 1,
                            "creator_reel_count": list(mapping.values()).count(c),
                            "independence": "not-detected-as-related"}
                      for rid, c in mapping.items()}}

class TestEvidenceCompleteness(unittest.TestCase):
    def test_seven_plus_core_reels_complete(self):
        rids = [f"R{i}" for i in range(9)]
        a, b = tech("TECH-UX-901", "Alpha", rids), tech("TECH-UX-902", "Beta", rids)
        grouped = intel.evidence_by_reel([a, b], rids)
        self.assertEqual(len(grouped), 9)
        self.assertTrue(all(g["complete"] for g in grouped))

    def test_more_than_eight_excerpts_complete(self):
        a = tech("TECH-UX-901", "Alpha", ["R1"], excerpts_per_reel=7)
        b = tech("TECH-UX-902", "Beta", ["R1"], excerpts_per_reel=7)
        grouped = intel.evidence_by_reel([a, b], ["R1"])
        self.assertEqual(grouped[0]["excerpt_count"], 14)
        self.assertEqual(len(grouped[0]["excerpts"]), 14)

    def test_demonstrated_in_ninth_core_reel(self):
        rids = [f"R{i}" for i in range(9)]
        a = tech("TECH-UX-901", "Alpha", rids, ev="inferred")
        b = tech("TECH-UX-902", "Beta", rids, ev="inferred")
        for t in (a, b):
            for e in t["evidence"]:
                if e["reel_id"] == "R8":
                    e["provenance"][0]["evidence_type"] = "demonstrated"
        rec = intel.pattern_record({"patterns": {}}, "UX", "Synthetic", "design-ux",
                                   "principle", [a, b], ["d"], "test",
                                   fake_indep({r: f"c{r}" for r in rids}))
        self.assertEqual(rec["evidence_type"], "demonstrated")
        self.assertEqual(rec["evidence_coverage"]["core_reels_total"], 9)
        self.assertTrue(rec["evidence_coverage"]["complete"])

    def test_insufficient_demonstrated_stays_inferred(self):
        a = tech("TECH-UX-901", "Alpha", ["R1"], ev="demonstrated")
        b = tech("TECH-UX-902", "Beta", ["R1"], ev="mentioned")
        rec = intel.pattern_record({"patterns": {}}, "UX", "Synthetic", "design-ux",
                                   "principle", [a, b], ["d"], "test",
                                   fake_indep({"R1": "c1"}))
        self.assertEqual(rec["evidence_type"], "inferred")

class TestCliSafety(unittest.TestCase):
    def args(self, stage, rebuild=False, confirm=False, only=None):
        return argparse.Namespace(stage=stage, rebuild=rebuild,
                                  confirm_rebuild=confirm, only=only)

    def test_extract_rebuild_rejected(self):
        with self.assertRaises(SystemExit):
            intel.validate_cli(self.args("extract", rebuild=True, confirm=True))

    def test_all_rebuild_allowed(self):
        intel.validate_cli(self.args("all", rebuild=True, confirm=True))

    def test_invalid_combos_rejected(self):
        for a in [self.args("normalise", rebuild=True, confirm=True),
                  self.args("all", rebuild=True, confirm=False),
                  self.args("all", confirm=True),
                  self.args("all", only="DhbFapateJF"),
                  self.args("extract", only="NOPE-not-real")]:
            with self.assertRaises(SystemExit):
                intel.validate_cli(a)

    def test_invalid_cli_mutates_nothing(self):
        def digest():
            h = hashlib.sha256()
            for p in sorted((ROOT / "intelligence").rglob("*")):
                if p.is_file():
                    h.update(str(p.relative_to(ROOT)).encode()); h.update(p.read_bytes())
            return h.hexdigest()
        before = digest()
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "intelligence.py"),
                            "extract", "--rebuild", "--confirm-rebuild"],
                           capture_output=True, text=True)
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(before, digest())

    def test_full_rebuild_regenerates_all_outputs(self):
        with tempfile.TemporaryDirectory() as td:
            dst = Path(td) / "lib"
            shutil.copytree(ROOT, dst, ignore=shutil.ignore_patterns("__pycache__", "frames"))
            r = subprocess.run([sys.executable, str(dst / "scripts" / "intelligence.py"),
                                "all", "--rebuild", "--confirm-rebuild"],
                           capture_output=True, text=True, cwd=dst)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            for rel in ["intelligence/taxonomy/techniques.json",
                        "intelligence/taxonomy/patterns.json",
                        "intelligence/taxonomy/relationships.json",
                        "intelligence/taxonomy/id-registry.json",
                        "intelligence/taxonomy/review-decisions.json",
                        "intelligence/reports/extraction/raw-extractions.json",
                        "intelligence/reports/validation/v2.1.1-validation-report.md"]:
                self.assertTrue((dst / rel).exists(), rel)
            self.assertFalse((dst / "intelligence" / ".rebuild-incomplete").exists())
            pats = json.loads((dst / "intelligence/taxonomy/patterns.json").read_text())["patterns"]
            self.assertTrue(pats)
            self.assertTrue(all(p["evidence_coverage"]["complete"] for p in pats))

if __name__ == "__main__":
    unittest.main()
