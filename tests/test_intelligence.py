import importlib.util, json, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("intelligence", ROOT / "scripts" / "intelligence.py")
intel = importlib.util.module_from_spec(spec); spec.loader.exec_module(intel)

def entry(rid="TESTREEL1"):
    return {"reel_id": rid, "title": "t", "summary": "s", "tags": [], "category": "other"}

class TestGuards(unittest.TestCase):
    def evidence_for(self, tmp_texts):
        # monkeypatch reel files via temporary directory structure is heavy;
        # instead test guard primitives directly
        return tmp_texts
    def test_negation_guard(self):
        self.assertTrue(intel.NEGATORS.search("no physics/spring parameters shown".split("spring")[0]))
        self.assertTrue(intel.NEGATORS.search("without installing any "))
    def test_generic_alias_guards(self):
        import re
        self.assertFalse(re.search(intel.ALIAS_GUARDS["weekly"], "weekly calendar and goals"))
        self.assertTrue(re.search(intel.ALIAS_GUARDS["weekly"], "schedule weekly rechecks"))
        self.assertFalse(re.search(intel.ALIAS_GUARDS["fog"], "fog over the hills at dawn"))
        self.assertTrue(re.search(intel.ALIAS_GUARDS["fog"], "volumetric fog for depth"))
        self.assertFalse(re.search(intel.ALIAS_GUARDS["spring"], "spring season collection"))
        self.assertFalse(re.search(intel.ALIAS_GUARDS["safety"], "save a safety net"))
        self.assertFalse(re.search(intel.ALIAS_GUARDS["connector"], "not returned by the connector"))
    def test_comment_gate_regex(self):
        pat = intel.alias_pattern("__comment_gate__")
        self.assertTrue(pat.search("comment RALLY for the prompts"))
        self.assertTrue(pat.search("comment-keyword CTA"))
        self.assertFalse(pat.search("commenting on linkedin posts"))
    def test_plural_alias(self):
        self.assertTrue(intel.alias_pattern("guardrail").search("actual guardrails chapter"))
        self.assertTrue(intel.alias_pattern("soft shadow").search("soft shadows everywhere"))

class TestConfidence(unittest.TestCase):
    def test_frequency_capped(self):
        c1,_ = intel.confidence_for(["demonstrated"], 1)
        c2,_ = intel.confidence_for(["demonstrated"]*50, 50)
        self.assertLessEqual(c2 - c1, 15)
    def test_mentioned_lower(self):
        cm,_ = intel.confidence_for(["mentioned"], 3)
        cd,_ = intel.confidence_for(["demonstrated"], 3)
        self.assertLess(cm, cd)

class TestSchemaValidator(unittest.TestCase):
    def test_rejects_bogus(self):
        schema = json.load(open(ROOT/"intelligence/schemas/technique.schema.json"))
        bad = {"id":"TECH-XX-001","name":"x","description":"d","domain":"bogus","mechanism":{"trigger":"t","output":"o"},
               "technologies":[],"complexity":"banana","reusability":"high","evidence_type":"demonstrated",
               "confidence":999,"confidence_reason":"r","evidence_quality":{},"source_reels":["A","A"],
               "aliases":[],"status":"discovered","evidence":[]}
        self.assertTrue(intel.schema_errors(bad, schema))

class TestKnowledgeBase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.techs = json.load(open(ROOT/"intelligence/taxonomy/techniques.json"))["techniques"]
        cls.pats = json.load(open(ROOT/"intelligence/taxonomy/patterns.json"))["patterns"]
        cls.index = {r["reel_id"] for r in json.load(open(ROOT/"index.json"))["reels"]}
    def test_stable_ids_preserved(self):
        by_name = {t["name"]: t["id"] for t in self.techs}
        self.assertEqual(by_name["Physically Based Rendering"], "TECH-3D-001")
        self.assertEqual(by_name["Skill Files as Reusable Workflows"], "TECH-AI-002")
        pat = {p["name"]: p["id"] for p in self.pats}
        self.assertEqual(pat["Stateful Interaction Design"], "PATTERN-UX-001")
    def test_pattern_independence(self):
        for p in self.pats:
            self.assertGreaterEqual(len(set(p["source_reels"])), 2, p["id"])
            self.assertGreaterEqual(len(p["supporting_techniques"]), 2, p["id"])
            self.assertTrue(set(p["source_reels"]) <= self.index, p["id"])
    def test_discovery_patterns_exist(self):
        methods = {p["discovery_method"] for p in self.pats}
        self.assertIn("co-occurrence-discovery-reviewed", methods)
    def test_no_reelwide_tech(self):
        # PBR must not carry yt-dlp (v1 reel-wide attribution artefact)
        pbr = next(t for t in self.techs if t["id"]=="TECH-3D-001")
        self.assertNotIn("yt-dlp", pbr["technologies"])
        flip = next(t for t in self.techs if t["id"]=="TECH-MK-004")
        self.assertNotIn("babylon.js", flip["technologies"])
    def test_validate_report(self):
        v = json.load(open(ROOT/"intelligence/reports/validation/validation-report.json"))
        self.assertEqual(v["hard_failures"], [])
        self.assertEqual(v["indexed_reels"], len(self.index))
        self.assertTrue(v["warnings"])  # warnings not concealed

if __name__ == "__main__":
    unittest.main()
