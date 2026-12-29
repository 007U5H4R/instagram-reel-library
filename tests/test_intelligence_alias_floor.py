"""v2.2 alias confidence floor + saturation flag regression tests.

The 9 weak/false extractions flagged in the 2026-12-29 saturation audit
must not create raw extractions: they are eliminated by semantic guards
or demoted to pending-review below the alias floor.
"""
import importlib.util, json, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("intelligence", ROOT / "scripts" / "intelligence.py")
intel = importlib.util.module_from_spec(spec); spec.loader.exec_module(intel)

# (reel_id, technique) — audit entries 118, 123, 125, 128, 129, 133, 136x2, 137
FLAGGED = [
    ("Dg7h7ablNUd", "MCP Tool Integration"),               # 'connector' = extraction connector
    ("Dhe0CjSpqeD", "Accent Discipline (60-30-10)"),       # 'one accent value per face'
    ("DhDBLu5SsVq", "Glassmorphism Navigation"),           # 'Liquid Glass' style label
    ("De1g24PjT0-", "Glassmorphism Navigation"),           # 'Glassmorphism' style label
    ("rIWmppww07s", "Volumetric Lighting & Atmosphere"),   # 'volumetric terrain'
    ("jjpwTEEsIEE", "Drag-and-Drop Planning"),             # physics drag demo, not planning
    ("DhfXTfvhJf_", "Comment-Gated Lead Magnets"),         # comment-a-number, not a gate
    ("DhfXTfvhJf_", "Themed Toggle Switches"),             # toggles merely mentioned
    ("DgkCXJVCNOF", "Volumetric Lighting & Atmosphere"),   # 'Fog Cut-Out' style label
]

def ev(alias, context, evidence_type="inferred"):
    return {"alias": alias, "source_file": "analysis.md", "section": "B-takeaways",
            "evidence_type": evidence_type, "context": context, "technologies": []}

class TestFlaggedCasesDoNotCreateRaw(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = {r["reel_id"]: r for r in intel.load_index()}
        cls.defs = intel.technique_defs()
        cls.raw = json.load(open(ROOT / "intelligence/reports/extraction/raw-extractions.json"))["raw_extractions"]
        cls.pend = json.load(open(ROOT / "intelligence/reports/extraction/pending-review-extractions.json"))["pending_review_extractions"]

    def test_nine_flagged_cases_not_in_raw(self):
        raw_pairs = {(r["reel_id"], r["technique_name"]) for r in self.raw}
        for rid, name in FLAGGED:
            self.assertNotIn((rid, name), raw_pairs, f"{rid} {name} still raw")

    def test_nine_flagged_cases_fail_extraction_or_floor(self):
        for rid, name in FLAGGED:
            found = intel.find_evidence(rid, self.index[rid], self.defs)
            if name in found:
                passes, _ = intel.alias_floor(name, found[name]["evidence"])
                self.assertFalse(passes, f"{rid} {name} passes floor")

    def test_pending_never_overlaps_raw(self):
        raw_pairs = {(r["reel_id"], r["technique_id"]) for r in self.raw}
        pend_pairs = {(r["reel_id"], r["technique_id"]) for r in self.pend}
        self.assertFalse(raw_pairs & pend_pairs)

class TestAliasFloor(unittest.TestCase):
    def test_single_generic_word_demoted(self):
        passes, _ = intel.alias_floor("GPU Particle Systems",
                                      [ev("particles", "particles everywhere in the demo")])
        self.assertFalse(passes)

    def test_exact_technique_name_passes(self):
        passes, reason = intel.alias_floor(
            "GPU Particle Systems",
            [ev("particles", "GPU Particle Systems drive the spray effect")])
        self.assertTrue(passes); self.assertEqual(reason, "exact technique name")

    def test_two_independent_alias_hits_pass(self):
        passes, _ = intel.alias_floor("GPU Particle Systems", [
            ev("particles", "particles spray from the emitter"),
            ev("particle system", "the particle system runs on canvas")])
        self.assertTrue(passes)

    def test_same_sentence_aliases_not_independent(self):
        passes, _ = intel.alias_floor("Comment-Gated Lead Magnets", [
            ev("comment-gated", "rather than comment-gated lead magnets, saves"),
            ev("__comment_gate__", "rather than comment-gated lead magnets, saves")])
        # canonical structured signal passes the floor itself; the negation
        # guard in find_evidence is what rejects this context (tested above
        # via the real DhfXTfvhJf_ package).
        self.assertTrue(passes)

    def test_specific_multiword_demonstrated_passes(self):
        passes, _ = intel.alias_floor("Style-Menu Specimen Grids",
                                      [ev("specimen grid", "a 3x4 specimen grid of faces",
                                          "demonstrated")])
        self.assertTrue(passes)

    def test_mentioned_only_phrase_demoted(self):
        passes, _ = intel.alias_floor("Drag-and-Drop Planning",
                                      [ev("drag-and-drop", "physics-drag-and-drop tag",
                                          "mentioned")])
        self.assertFalse(passes)

    def test_canonical_identifier_passes(self):
        passes, _ = intel.alias_floor("MCP Tool Integration",
                                      [ev("mcp", "connect the agent via mcp servers")])
        self.assertTrue(passes)

class TestSaturationFlag(unittest.TestCase):
    def test_style_menu_plus_gate_is_saturated(self):
        self.assertTrue(intel.is_saturated(
            ["Style-Menu Specimen Grids", "Comment-Gated Lead Magnets"]))

    def test_style_menu_alone_is_saturated(self):
        self.assertTrue(intel.is_saturated(["Style-Menu Specimen Grids"]))

    def test_anything_else_not_saturated(self):
        self.assertFalse(intel.is_saturated(
            ["Style-Menu Specimen Grids", "Sound Design for Motion Graphics"]))
        self.assertFalse(intel.is_saturated(["Comment-Gated Lead Magnets"]))
        self.assertFalse(intel.is_saturated([]))

    def test_manifest_flags_saturated_reel(self):
        manifest = json.load(open(
            ROOT / "intelligence/reports/extraction/processing-manifest.json"))["reels"]
        by_id = {m["reel_id"]: m for m in manifest}
        self.assertTrue(by_id["Dg_baJ5BTxf"]["saturated_formula"])

if __name__ == "__main__":
    unittest.main()
