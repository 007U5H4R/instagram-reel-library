# Baseline Audit — Intelligence Engine v1 (before v2 upgrade)

Date: 2026-12-27. Baseline: 106 indexed reels, 343 raw extractions, 70 consolidated
techniques, 15 patterns (+1 rejected candidate), GitHub head c6e80f0 verified
identical to local mirror. Original reel packages under `reels/` untouched by v2.

## JEV orchestration decision
Parallel subagents justified only for independent baseline audits with no shared
write state: Agent A extraction auditor, Agent C pattern-discovery researcher
(independent on baseline), Agent D validation engineer. Normalisation audit is
dependent on extraction fixes, so it runs after them, sequentially. Final
integration, implementation and validation are sequential by the main
orchestrator. No agents for routine implementation tasks.

## What is broken (evidence)
1. **Extraction measures analyst vocabulary, not demonstration.** Bare alias
   matching over title+summary+tags+analysis+visual+transcript; analysis §E
   (fact-check caveats) and §F (speculative implementation opportunities) are
   searched as positive evidence. 45/343 rows exist only because of §E/§F;
   ≈90/343 (≈26%) curated hard false positives, ≈45 more weak/overclaimed.
   69/70 techniques labelled `demonstrated`; 156/307 demonstrated rows have no
   visual-analysis match. No negation handling ("no spring parameters",
   "without installing any skills" extract as positive).
2. **Generic aliases are the FP engine:** `skills, safety, habit, approval,
   persistent, routine, weekly, connector, ways to, hook →, proposal,
   documentary, gesture, loader, kpi, bloom, amplify, onboarding`.
   Worst: TECH-AG-002 7/8 FP, TECH-AG-006 12/14 FP, TECH-AG-004 4/5 FP,
   TECH-ANIM-002 8/16 FP (`ways to`), TECH-ANIM-003 5/6 FP, TECH-UX-022 5/8,
   TECH-UX-023 ~6/7, TECH-AI-008 6/13 (`connector` matches pipeline §E
   boilerplate "not returned by the connector"). Recall also fails: plurals
   blocked (`guardrails`, `soft shadows`), comment-gate regex absent
   (52 comment-CTA reels, 35 missed), hyphenated tags unmatched.
3. **Technology attribution is reel-wide:** every tech word in a reel is attached
   to every technique from that reel; 410 stored edges from 222 mentions,
   218/410 (53%) never co-occur in the same paragraph as the alias;
   `claude` on 63/70 techniques; alphabetical `[:12]` cap discards 43 entries
   biased against late-alphabet techs (three.js dropped 6×).
4. **Confidence inflated:** max-over-rows + frequency bonus; 58/70 techniques
   ≥88, 22 at 93, including techniques that are mostly FP. Pattern confidence
   `min(92, 60+2×union sources)`; 3 patterns have zero reels evidencing ≥2
   supporting techniques yet rank strong/recurring. Union ≠ corroboration.
5. **Normalisation is not a stage:** `normalise` re-runs `extract`. No semantic
   duplicate review, no review candidates.
6. **Pattern detection is predefined only:** 16 hand-written PATTERN_DEFS;
   27/70 techniques in no pattern (incl. Hook-First 14, Sound Design 12).
   Weak: Reference-Grounded ⊃ Skills (Jaccard 0.91), Comment-Gated
   single-technique-dominant, Pointer pattern 8/9 physics motion.
7. **Validation is not a gate:** schemas never loaded/enforced; validate checks
   only duplicate IDs + technique sources; exit 0 even on corruption; pattern
   refs/sources, relationships, manifest, confidence, Markdown orphans unchecked.
   "Validation failures: none" conceals all warnings above.
8. **CLI does not behave as documented:** `--only`/`--rebuild` parsed, never
   used (full run even for bogus ID); `audit` stage advertised, not implemented;
   stages crash without prerequisites; stale Markdown never cleaned.
9. **IDs positional, not stable:** counters over definition order; pattern
   counters skip rejected candidates, so promotion renumbers later patterns.
10. **Not byte-idempotent:** `generated_at` timestamps dirty 2 files per rerun.
11. **Zero intelligence tests.** Schemas permissive (bogus domain/confidence
    9999 validate clean externally).

## What is sound
Counts/references internally consistent; no duplicate IDs or broken source
refs in snapshot; specific multi-word aliases (3D stack, specimen grids)
extract accurately; comment-gating/skills/specimen phenomena are real, counts
inflated not invented. Fix is provenance + context guards, not abandoning
deterministic extraction.

## v2 plan
Section-provenance gate (exclude §E/§F, H1, caveat lines), negation guard,
alias specificity guards + recall fixes, evidence records with source
file/section/context, demonstrated/inferred/mentioned/unknown, per-passage
technology attribution, evidence-quality confidence with reason, genuine
normalise stage with review candidates, pattern Process A (existing) +
Process B (co-occurrence discovery, core/dominant-share reported), schema-
enforcing validation with hard failures/warnings/review/passed and non-zero
exit, ID registry, deterministic outputs, working audit/--only/--rebuild,
tests. Existing IDs preserved; records failing new rules flagged, not deleted.
