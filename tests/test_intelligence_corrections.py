"""Targeted corrections: canonical source-cluster terminology/shared
calculation + human-confirmed independence approvals."""
import importlib.util, json, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("intelligence", ROOT / "scripts" / "intelligence.py")
intel = importlib.util.module_from_spec(spec); spec.loader.exec_module(intel)

def reel(rid, creator, title):
    return {"reel_id": rid, "creator_username": creator, "title": title,
            "summary": "", "category": "other", "tags": []}

def approval(rids, **over):
    rec = {"approval_id": "APR-TEST-001",
           "scope": {"type": "reel", "reel_ids": rids},
           "decision": "confirmed-independent", "approver": "Test Reviewer",
           "reason": "Verified distinct creators, no shared campaign",
           "evidence": ["creator profiles checked 2026-12-27"],
           "date": "2026-12-27", "previous_decision": None}
    rec.update(over); return rec

class TestSharedSourceClusterCalculation(unittest.TestCase):
    def test_summary_equals_pattern_metric_same_input(self):
        # Cross-creator near-duplicate family: old summary counted known
        # creators (3), pattern metric counted components (2). Now identical.
        t = "magnetic cursor physics spring animation loading states dashboard"
        reels = [reel("R1", "alice", t), reel("R2", "bob", t),
                 reel("R3", "carol", "volumetric fog rendering scene")]
        data = intel.source_independence(reels, approvals={"approvals": []})
        m = intel.independence_metrics(["R1", "R2", "R3"], data)
        self.assertEqual(data["summary"]["unique_creators"], 3)
        self.assertEqual(data["summary"]["source_clusters"], 2)
        self.assertEqual(data["summary"]["source_clusters"], m["source_clusters"])
        self.assertEqual(m["source_clusters"],
                         len(intel.source_clusters(["R1", "R2", "R3"], data)))

    def test_core_metric_uses_same_calculation(self):
        t = "magnetic cursor physics spring animation loading states dashboard"
        reels = [reel("R1", "alice", t), reel("R2", "bob", t),
                 reel("R3", "carol", "volumetric fog rendering scene")]
        data = intel.source_independence(reels, approvals={"approvals": []})
        self.assertEqual(len(intel.source_clusters(["R1", "R2"], data)), 1)
        self.assertEqual(data["reels"]["R1"]["source_cluster"],
                         data["reels"]["R2"]["source_cluster"])
        self.assertNotEqual(data["reels"]["R1"]["source_cluster"],
                            data["reels"]["R3"]["source_cluster"])

    def test_no_legacy_terminology_in_generated_data(self):
        reels = [reel("R1", "alice", "alpha topic"), reel("R2", "bob", "beta topic")]
        data = intel.source_independence(reels, approvals={"approvals": []})
        blob = json.dumps(data)
        for legacy in ("independent_source_clusters", "core_creator_clusters",
                       "core_independent_clusters", "creator_cluster",
                       "largest_creator_clusters"):
            self.assertNotIn(legacy, blob)

class TestHumanConfirmedIndependence(unittest.TestCase):
    def test_approval_grants_confirmed(self):
        reels = [reel("R1", "alice", "alpha topic"), reel("R2", "bob", "beta topic")]
        data = intel.source_independence(
            reels, approvals={"approvals": [approval(["R1"])]})
        self.assertEqual(data["reels"]["R1"]["independence"], "confirmed-independent")
        self.assertEqual(data["reels"]["R1"]["independence_approval"], "APR-TEST-001")
        self.assertEqual(data["reels"]["R2"]["independence"], "not-detected-as-related")
        self.assertEqual(data["summary"]["confirmed_independent_reels"], 1)
        m = intel.independence_metrics(["R1", "R2"], data)
        self.assertEqual(m["confirmed_independent_reels"], 1)
        self.assertEqual(m["independence_states"]["confirmed-independent"], 1)

    def test_no_approval_no_confirmed_auto_impossible(self):
        reels = [reel(f"R{i}", f"c{i}", f"topic{i} words{i}") for i in range(6)]
        data = intel.source_independence(reels, approvals={"approvals": []})
        self.assertNotIn("confirmed-independent", data["summary"]["independence_states"])

    def test_incomplete_approval_rejected_and_grants_nothing(self):
        bad = approval(["R1"]); del bad["approver"]
        self.assertTrue(intel.validate_approval_record(bad, known_reels={"R1"}))
        reels = [reel("R1", "alice", "alpha topic")]
        data = intel.source_independence(reels, approvals={"approvals": [bad]})
        self.assertNotEqual(data["reels"]["R1"]["independence"], "confirmed-independent")
        for field in ("reason", "evidence", "date", "previous_decision", "scope"):
            rec = approval(["R1"]); del rec[field]
            self.assertTrue(intel.validate_approval_record(rec, known_reels={"R1"}), field)

    def test_approval_unknown_reel_and_bad_decision_rejected(self):
        self.assertTrue(intel.validate_approval_record(
            approval(["NOPE"]), known_reels={"R1"}))
        self.assertTrue(intel.validate_approval_record(
            approval(["R1"], decision="probably-independent"), known_reels={"R1"}))

    def test_revocation_removes_grant(self):
        reels = [reel("R1", "alice", "alpha topic")]
        revoke = approval(["R1"], approval_id="APR-TEST-002", decision="revoked",
                          previous_decision="APR-TEST-001")
        data = intel.source_independence(
            reels, approvals={"approvals": [approval(["R1"]), revoke]})
        self.assertNotEqual(data["reels"]["R1"]["independence"], "confirmed-independent")

    def test_approval_cannot_override_unknown_creator(self):
        reels = [reel("R1", "", "alpha topic")]
        data = intel.source_independence(
            reels, approvals={"approvals": [approval(["R1"])]})
        self.assertEqual(data["reels"]["R1"]["independence"], "unknown-independence")

    def test_seeded_approvals_file_empty_and_valid(self):
        data = json.load(open(ROOT / "intelligence/taxonomy/independence-approvals.json"))
        self.assertEqual(data["approvals"], [])  # mechanism only, none fabricated
        self.assertTrue((ROOT / "intelligence/schemas/independence-approval.schema.json").exists())

if __name__ == "__main__":
    unittest.main()
