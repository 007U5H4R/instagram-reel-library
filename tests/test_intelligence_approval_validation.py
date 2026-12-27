"""Approval-validation hardening: evidence, real calendar dates, approval
history chains, and schema/application agreement enforced in pipeline
validation (approval_validation_errors, called by validate())."""
import copy, importlib.util, json, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("intelligence", ROOT / "scripts" / "intelligence.py")
intel = importlib.util.module_from_spec(spec); spec.loader.exec_module(intel)
SCHEMA = json.load(open(ROOT / "intelligence/schemas/independence-approval.schema.json"))
KNOWN = {"R1", "R2", "R3"}

def approval(rids=("R1",), **over):
    rec = {"approval_id": "APR-1",
           "scope": {"type": "reel", "reel_ids": list(rids)},
           "decision": "confirmed-independent", "approver": "Test Reviewer",
           "reason": "Verified distinct creators, no shared campaign",
           "evidence": ["creator profiles checked"],
           "date": "2026-12-27", "previous_decision": None}
    rec.update(over); return rec

def revoke(rids=("R1",), prev="APR-1", **over):
    fields = {"approval_id": "APR-2", "decision": "revoked",
              "previous_decision": prev}
    fields.update(over)
    return approval(rids, **fields)

class TestEvidenceValidation(unittest.TestCase):
    def test_every_invalid_evidence_case_rejected(self):
        for ev in ([], {}, "", None, [""], ["   "], ["ok", ""], ["ok", " \t"],
                   "a string", 42, [123], [None], [["nested"]], [{}]):
            with self.subTest(evidence=ev):
                rec = approval(evidence=ev)
                self.assertTrue(intel.validate_approval_record(rec, KNOWN))
                self.assertTrue(intel.schema_errors(rec, SCHEMA))
                self.assertTrue(intel.approval_validation_errors(
                    {"approvals": [rec]}, KNOWN))
                # invalid record grants nothing
                self.assertEqual(intel.approved_independence(
                    {"approvals": [rec]}, KNOWN), {})

    def test_valid_evidence_accepted(self):
        for ev in (["checked"], ["  padded but non-empty  "], ["a", "b"]):
            with self.subTest(evidence=ev):
                rec = approval(evidence=ev)
                self.assertEqual(intel.validate_approval_record(rec, KNOWN), [])
                self.assertEqual(intel.schema_errors(rec, SCHEMA), [])
                self.assertEqual(intel.approved_independence(
                    {"approvals": [rec]}, KNOWN), {"R1": "APR-1"})

class TestDateValidation(unittest.TestCase):
    def test_impossible_calendar_dates_rejected(self):
        for d in ("2026-02-30", "2026-02-29", "2023-02-29", "2026-04-31",
                  "2026-13-01", "2026-00-10", "2026-01-00", "2026-01-32"):
            with self.subTest(date=d):
                rec = approval(date=d)
                self.assertTrue(intel.validate_approval_record(rec, KNOWN))
                self.assertTrue(intel.schema_errors(rec, SCHEMA))  # format: date
                self.assertEqual(intel.approved_independence(
                    {"approvals": [rec]}, KNOWN), {})

    def test_malformed_dates_rejected(self):
        for d in ("2026-2-3", "27-12-2026", "20261227", "", None, 20261227,
                  "2026/12/27", "2026-12-27T00:00:00"):
            with self.subTest(date=d):
                rec = approval(date=d)
                self.assertTrue(intel.validate_approval_record(rec, KNOWN))
                self.assertTrue(intel.schema_errors(rec, SCHEMA))

    def test_real_dates_accepted_including_leap_day(self):
        for d in ("2026-12-27", "2024-02-29", "2000-02-29"):
            with self.subTest(date=d):
                rec = approval(date=d)
                self.assertEqual(intel.validate_approval_record(rec, KNOWN), [])
                self.assertEqual(intel.schema_errors(rec, SCHEMA), [])

class TestApprovalHistory(unittest.TestCase):
    def errors(self, recs):
        return intel.approval_history({"approvals": recs}, KNOWN)[1]

    def test_valid_approval_revocation_reapproval_sequence(self):
        recs = [approval(), revoke(),
                approval(approval_id="APR-3", previous_decision="APR-2",
                         date="2026-12-28")]
        granted, errs = intel.approval_history({"approvals": recs}, KNOWN)
        self.assertEqual(errs, [])
        self.assertEqual(granted, {"R1": "APR-3"})

    def test_valid_partial_revocation_then_remainder(self):
        recs = [approval(("R1", "R2")), revoke(("R1",)),
                revoke(("R2",), approval_id="APR-3")]
        granted, errs = intel.approval_history({"approvals": recs}, KNOWN)
        self.assertEqual(errs, [])
        self.assertEqual(granted, {})

    def test_unknown_previous_decision_rejected(self):
        rec = approval(previous_decision="APR-NOPE")
        self.assertTrue(self.errors([rec]))
        self.assertEqual(intel.approved_independence({"approvals": [rec]}, KNOWN), {})

    def test_forward_and_self_reference_rejected(self):
        later = approval(approval_id="APR-2", previous_decision="APR-1")
        self.assertTrue(self.errors([later, approval()]))  # APR-1 not yet seen
        self.assertTrue(self.errors([approval(previous_decision="APR-1")]))

    def test_revocation_must_reference_approval_it_revokes(self):
        self.assertTrue(self.errors([approval(), revoke(prev=None)]))
        self.assertTrue(self.errors([approval(), revoke(prev="APR-NOPE")]))
        # referencing a revocation instead of the grant
        recs = [approval(), revoke(),
                revoke(approval_id="APR-3", prev="APR-2")]
        self.assertTrue(self.errors(recs))

    def test_double_revocation_rejected_and_grant_state_kept(self):
        recs = [approval(), revoke(), revoke(approval_id="APR-3")]
        granted, errs = intel.approval_history({"approvals": recs}, KNOWN)
        self.assertTrue(errs)
        self.assertEqual(granted, {})  # first (valid) revocation still applied

    def test_revocation_out_of_scope_rejected(self):
        recs = [approval(("R1",)), revoke(("R1", "R2"))]
        granted, errs = intel.approval_history({"approvals": recs}, KNOWN)
        self.assertTrue(errs)
        self.assertEqual(granted, {"R1": "APR-1"})  # invalid revocation removes nothing

    def test_duplicate_approval_ids_rejected(self):
        recs = [approval(), approval(("R2",))]  # same APR-1
        granted, errs = intel.approval_history({"approvals": recs}, KNOWN)
        self.assertTrue(any("duplicate" in e for e in errs))
        self.assertEqual(granted, {"R1": "APR-1"})  # second record grants nothing

    def test_overlapping_active_grant_rejected(self):
        recs = [approval(), approval(approval_id="APR-2")]
        granted, errs = intel.approval_history({"approvals": recs}, KNOWN)
        self.assertTrue(errs)
        self.assertEqual(granted, {"R1": "APR-1"})

    def test_reference_to_invalid_record_rejected(self):
        bad = approval(evidence=[])
        recs = [bad, revoke()]
        granted, errs = intel.approval_history({"approvals": recs}, KNOWN)
        self.assertTrue(errs)
        self.assertEqual(granted, {})

    def test_chain_date_must_not_go_backwards(self):
        recs = [approval(date="2026-12-27"), revoke(date="2026-12-26")]
        self.assertTrue(self.errors(recs))

    def test_deterministic_processing(self):
        recs = [approval(), revoke(),
                approval(approval_id="APR-3", previous_decision="APR-2",
                         date="2026-12-28")]
        first = intel.approval_history({"approvals": copy.deepcopy(recs)}, KNOWN)
        second = intel.approval_history({"approvals": copy.deepcopy(recs)}, KNOWN)
        self.assertEqual(first, second)

class TestSchemaEnforcementAgreement(unittest.TestCase):
    def test_schema_and_application_agree_on_matrix(self):
        cases = [approval(),
                 approval(evidence=[]), approval(evidence=[""]),
                 approval(evidence=None), approval(date="2026-02-30"),
                 approval(date="not-a-date"), approval(approver=""),
                 approval(approver="   "), approval(approver=None),
                 approval(reason=""), approval(approval_id=""),
                 approval(decision="probably"), approval(previous_decision=""),
                 approval(previous_decision=42),
                 approval(scope={"type": "reel", "reel_ids": []}),
                 approval(scope={"type": "reel", "reel_ids": ["R1", "R1"]}),
                 approval(scope={"type": "planet", "reel_ids": ["R1"]}),
                 approval(scope=None), approval(extra_field="x"),
                 {k: v for k, v in approval().items() if k != "evidence"},
                 "not an object", None, []]
        for rec in cases:
            with self.subTest(record=rec):
                self.assertEqual(bool(intel.schema_errors(rec, SCHEMA)),
                                 bool(intel.validate_approval_record(rec)))

    def test_pipeline_validation_actually_consults_schema(self):
        # A schema-only rule the application does not know must still fail
        # approval_validation_errors (the gate validate() runs).
        strict = copy.deepcopy(SCHEMA)
        strict["properties"]["approver"]["pattern"] = r"^Dr\."
        errs = intel.approval_validation_errors(
            {"approvals": [approval()]}, KNOWN, schema=strict)
        self.assertTrue(any("schema" in e for e in errs))
        self.assertTrue(any("disagree" in e for e in errs))

    def test_empty_approvals_file_valid(self):
        self.assertEqual(intel.approval_validation_errors(
            {"approvals": []}, KNOWN), [])
        self.assertTrue(intel.approval_validation_errors({}, KNOWN))
        self.assertTrue(intel.approval_validation_errors(
            {"approvals": "nope"}, KNOWN))

if __name__ == "__main__":
    unittest.main()
