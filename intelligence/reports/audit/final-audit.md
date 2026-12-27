# Final Audit — Intelligence Engine v2

## Before → after
| Metric | v1 baseline | v2 |
|---|---|---|
| Indexed reels accounted | 106 | 106 |
| Raw extractions | 343 | 275 |
| Consolidated techniques | 70 | 70 (IDs preserved, all with surviving evidence) |
| Published patterns | 15 | 19 (15 existing retained + 4 discovered) |
| Pending-review patterns | 1 rejected | 2 |
| Demonstrated techniques | 69/70 | 32 demonstrated, 33 inferred, 5 mentioned-only |
| Technique→technology edges | 410 (53% non-local) | passage-level only (±80 chars) |
| Validation | exit 0 always, schemas unenforced | schema gate, exit 1 on hard failures |
| Tests | 5 (pipeline only) | 17 (incl. intelligence) |

## What was broken → fixed
- §E/§F analyst commentary searched as evidence → excluded; H1/caveat lines dropped.
- Negation extracted as positive → negation guard.
- Generic aliases (ways to, habit, approval, persistent, proposal, hook →…)
  → removed or context-guarded; plurals/comment-gate regex recall added.
  Examples: Scheduled Routines 8→3 sources, Guardrails 14→3, Specimen Grids
  16→12, Frame-Rate Identity 6→1, Hook-First 14→1, Mascot Onboarding 7→2,
  MCP Integration 13→8, Exploded Teardown 9→5. Comment-Gated 17→44 via proper
  comment-keyword regex (recall fix; dominant-share warning retained).
- Reel-wide technology attribution + alphabetical cap → per-passage attribution,
  no cap, variant normalisation, claude/claude-code de-duplication.
- Confidence = max + frequency bonus → evidence-quality score with reason,
  capped source contribution, mentioned penalty.
- Normalise ≡ extract → genuine stage with overlap review candidates.
- Predefined patterns only → Process A + Process B co-occurrence discovery
  (37 edges); accepted after review: Audio as the Finishing Layer,
  Simulated Matter, Character as Guide & Companion, Preview Before Commitment.
  Patterns now report core reels + dominant share; confidence discounted.
- Validate not a gate → tightened schemas actually enforced, full reference/
  manifest/relationships/orphan checks, hard/warning/review/passed separation.
- Dead CLI flags → audit stage, working --only (unknown ID errors), --rebuild
  cleans derived files; deterministic outputs (no timestamps), byte-idempotent.
- Positional IDs → persistent id-registry.json; v1 IDs preserved exactly.

## Human review / warnings
See intelligence/reports/validation/validation-report.md — warnings and review
items are reported there in full (mentioned-only techniques, zero-core /
dominant patterns, 6 incomplete-source reels, 8 zero-technique reels,
overlap candidate, 2 pending patterns). Nothing was deleted for failing new
rules; failing/weak records are flagged.

## Remaining limitations
- Extraction is still deterministic alias+context matching over analyst-written
  analysis/visual text, not direct video understanding; frames are largely
  absent, so `demonstrated` means demonstrated-in-text, honestly graded.
- Curated technique taxonomy: genuinely novel techniques in new reels are
  invisible until definitions/aliases are added (zero-technique reels surface
  this). Discovery finds pattern combinations, not new technique names.
- Comment-Gated count (44) depends on comment-CTA regex precision; pattern is
  single-technique-dominant and flagged as such.
- Related/duplicate reels (same creator/product/series) still count as
  independent sources; independence clustering is future work.
- Accepted discovered patterns required orchestrator review of algorithmic
  candidates; unaccepted clusters remain pending-review by design.
