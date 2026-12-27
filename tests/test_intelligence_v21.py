import hashlib, importlib.util, json, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("intelligence", ROOT / "scripts" / "intelligence.py")
intel = importlib.util.module_from_spec(spec); spec.loader.exec_module(intel)

def tech(tid, name, reels, domain="design-ux", ev="demonstrated"):
    return {"id": tid, "name": name, "description": name + " mechanism", "domain": domain,
            "mechanism": {"trigger": "interaction", "output": "feedback"},
            "source_reels": reels, "evidence_type": ev,
            "evidence": [{"reel_id": r, "provenance": [
                {"source_file": "visual_analysis.md", "section": "visual",
                 "evidence_type": ev, "alias": name.lower(), "context": f"{name} shown in {r}"}]}
                for r in reels]}

def indep_for(mapping):
    reels = {}
    for rid, creator in mapping.items():
        reels[rid] = {"creator": creator, "creator_cluster": creator,
                      "content_family": "FAM-" + rid, "family_size": 1,
                      "creator_reel_count": list(mapping.values()).count(creator),
                      "independence": "confirmed-independent"}
    return {"reels": reels}

class TestCoreGate(unittest.TestCase):
    def test_zero_core_fails_gate(self):
        a, b = tech("TECH-UX-901", "Alpha", ["R1"]), tech("TECH-UX-902", "Beta", ["R2"])
        ev = intel.evaluate_support([a, b], indep_for({"R1": "c1", "R2": "c2"}))
        self.assertEqual(ev["core_reels"], [])
        self.assertTrue(any("zero core" in f for f in ev["gate_failures"]))
    def test_valid_core_and_evidence_grouping(self):
        a = tech("TECH-UX-901", "Alpha", ["R1", "R2"]); b = tech("TECH-UX-902", "Beta", ["R1", "R3"])
        ind = indep_for({"R1": "c1", "R2": "c2", "R3": "c3"})
        ev = intel.evaluate_support([a, b], ind)
        self.assertEqual(ev["core_reels"], ["R1"])
        grouped = intel.evidence_by_reel([a, b], ev["core_reels"])
        self.assertEqual(grouped[0]["techniques_evidenced"], ["TECH-UX-901", "TECH-UX-902"])
    def test_pattern_demonstrated_requires_together(self):
        reg = {"patterns": {}}
        a = tech("TECH-UX-901", "Alpha", ["R1"], ev="demonstrated")
        b = tech("TECH-UX-902", "Beta", ["R1"], ev="mentioned")
        rec = intel.pattern_record(reg, "UX", "Synthetic", "design-ux", "principle",
                                   [a, b], ["diff"], "test", indep_for({"R1": "c1"}))
        self.assertEqual(rec["evidence_type"], "inferred")
        b2 = tech("TECH-UX-902", "Beta", ["R1"], ev="demonstrated")
        rec2 = intel.pattern_record({"patterns": {}}, "UX", "Synthetic2", "design-ux",
                                    "principle", [a, b2], ["diff"], "test", indep_for({"R1": "c1"}))
        self.assertEqual(rec2["evidence_type"], "demonstrated")

class TestDiscovery(unittest.TestCase):
    def test_novel_candidate_without_hardcoded_name(self):
        techs = [tech("TECH-UX-901", "Alpha Motion", ["R1", "R2", "R3"]),
                 tech("TECH-UX-902", "Beta Motion", ["R1", "R2", "R4"]),
                 tech("TECH-UX-903", "Gamma", ["R9"])]
        ind = indep_for({f"R{i}": f"c{i}" for i in range(1, 10)})
        pairs, clusters, cands = intel.discover_candidates(techs, ind, [])
        self.assertTrue(cands)
        self.assertTrue(all(c["candidate_id"].startswith("CAND-") for c in cands))
        self.assertTrue(all(c["state"] in ("candidate", "needs-review", "accepted", "rejected") for c in cands))
    def test_duplicate_candidate_flagged(self):
        techs = [tech("TECH-UX-901", "Alpha", ["R1", "R2", "R3"]),
                 tech("TECH-UX-902", "Beta", ["R1", "R2", "R3"])]
        ind = indep_for({"R1": "c1", "R2": "c2", "R3": "c3"})
        _, _, cands = intel.discover_candidates(techs, ind, [{"TECH-UX-901", "TECH-UX-902"}])
        self.assertTrue(any(c["state"] == "rejected" for c in cands))
    def test_candidate_id_deterministic(self):
        self.assertEqual(intel._candidate_id(["B", "A"]), intel._candidate_id(["A", "B"]))

class TestIndependence(unittest.TestCase):
    def test_same_creator_concentration(self):
        ind = indep_for({"R1": "same", "R2": "same", "R3": "other"})
        m = intel.independence_metrics(["R1", "R2", "R3"], ind)
        self.assertEqual(m["unique_creators"], 2)
        self.assertAlmostEqual(m["creator_concentration"], 0.67)
    def test_creator_normalisation(self):
        self.assertEqual(intel.normalise_creator(" @BuiltByZeroth "), "builtbyzeroth")
        self.assertEqual(intel.normalise_creator(""), "unknown")

class TestCLI(unittest.TestCase):
    def args(self, stage, only=None, rebuild=False, confirm=False):
        class A: pass
        a = A(); a.stage = stage; a.only = only; a.rebuild = rebuild; a.confirm_rebuild = confirm
        return a
    def test_invalid_combos_rejected(self):
        for a in [self.args("all", only="DhbFapateJF"),
                  self.args("normalise", only="DhbFapateJF"),
                  self.args("patterns", only="DhbFapateJF"),
                  self.args("extract", only="DhbFapateJF", rebuild=True, confirm=True),
                  self.args("all", rebuild=True),
                  self.args("validate", rebuild=True, confirm=True),
                  self.args("extract", only="NOPE_UNKNOWN_ID")]:
            with self.assertRaises(SystemExit):
                intel.validate_cli(a)
    def test_valid_combos_accepted(self):
        intel.validate_cli(self.args("extract", only="DhbFapateJF"))
        intel.validate_cli(self.args("all", rebuild=True, confirm=True))
        intel.validate_cli(self.args("validate"))

class TestKnowledgeBaseV21(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pats = json.load(open(ROOT / "intelligence/taxonomy/patterns.json"))
        cls.techs = json.load(open(ROOT / "intelligence/taxonomy/techniques.json"))["techniques"]
    def test_no_zero_core_published(self):
        for p in self.pats["patterns"]:
            self.assertTrue(p["core_reels"], p["id"])
            self.assertEqual(p["review_state"], "published")
    def test_ids_preserved(self):
        pat = {p["name"]: p["id"] for p in self.pats["patterns"]}
        self.assertEqual(pat["Stateful Interaction Design"], "PATTERN-UX-001")
        pending = {p["name"]: p.get("id") for p in self.pats["pending_review"]}
        self.assertEqual(pending["Character as Guide & Companion"], "PATTERN-UX-007")
    def test_no_hardcoded_accepted_discovered(self):
        src = (ROOT / "scripts/intelligence.py").read_text()
        self.assertNotIn("ACCEPTED_DISCOVERED", src)
    def test_review_decisions_file(self):
        d = json.load(open(ROOT / "intelligence/taxonomy/review-decisions.json"))["decisions"]
        self.assertEqual(len(d), 4)
        self.assertTrue(all(x["decision"] == "accepted" and x["reviewer"] and x["date"] for x in d))

if __name__ == "__main__":
    unittest.main()
