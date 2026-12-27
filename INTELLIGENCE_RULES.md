# Intelligence Rules — source of truth (v2)

## Pipeline (sequential stages, independently runnable)
`python3 scripts/intelligence.py audit|extract|normalise|patterns|validate|reports|all [--rebuild] [--only REEL_ID]`
- `audit`: regenerate current-audit stats. Baseline v1 audit is preserved at
  `intelligence/reports/audit/baseline-audit.md`.
- `extract`: context-aware per-reel evidence → raw-extractions + manifest.
  `--only REEL_ID` re-extracts one reel and merges, preserving all others;
  unknown IDs error. Incremental ingest = `extract --only <id>` then
  `normalise`, `patterns`, `validate`.
- `normalise`: genuine stage over raw extractions (never re-extracts):
  canonical records, attribution preserved, overlap review candidates.
- `patterns`: Process A existing-pattern matching + Process B co-occurrence
  discovery (edges ∩≥3 with lift≥3 or containment≥0.75, clustered, then
  orchestrator-reviewed acceptances; unaccepted clusters stay pending-review).
- `validate`: schema-enforcing gate; exit 1 on hard failures. Report separates
  hard failures / warnings / human-review items / passed checks.
- `reports`: validation + current audit regeneration. `all`: extract→normalise→patterns→validate.
- `--rebuild`: deletes derived intelligence files (techniques/patterns Markdown,
  taxonomy JSON except id-registry, raw/manifest) then regenerates. Audit
  reports and the ID registry are preserved. Outputs are deterministic
  (no timestamps); reruns are byte-idempotent and create no duplicates.

## Extraction & evidence
- Sources: analysis §A–D, visual_analysis (caveat lines dropped), transcript,
  index metadata. Analysis §E (fact verification) and §F (implementation
  opportunities) are analyst commentary and are EXCLUDED as evidence.
- Alias matches need context: generic aliases require a domain term in the
  same sentence (ALIAS_GUARDS); negated occurrences ("no spring parameters",
  "without installing any skills") are rejected. Plurals/variants match.
- Evidence types: `demonstrated` = visual analysis or analysis §D technical
  description; `inferred` = §B takeaways or mechanism-describing context;
  `mentioned` = named in summary/structure/transcript/metadata only;
  `unknown` = no surviving evidence. Every evidence record stores alias,
  source file, section, context excerpt and passage-level technologies.
- Technologies attach only when named within ±80 chars of the alias evidence.
  Empty technology lists are valid. Never infer a stack from an effect.
- Confidence reflects evidence quality (best type, demonstrated share,
  mentioned penalty) with a capped source-count contribution and a written
  reason. Frequency alone never inflates confidence.

## Naming, IDs, taxonomy
- IDs `TECH-{DOMAIN}-{NNN}` / `PATTERN-{DOMAIN}-{NNN}` live in
  `intelligence/taxonomy/id-registry.json` (name→ID), seeded from v1 and never
  renumbered or reused. New records take the next free number per prefix.
- Domains: design-ux, animation-motion, 3d-rendering, ai-coding, ai-agents,
  marketing-content, other. Complexity low|medium|high|very-high;
  reusability high|context-dependent|highly-specialised.

## Normalisation
Aliases consolidate only when mechanism/trigger/outcome are equivalent
(curated definitions). Semantic-overlap pairs are emitted as review candidates
in `intelligence/reports/normalisation/` and kept separate until human review.
Consolidation retains every source reel, alias, evidence record and provenance.
Records with no surviving evidence are flagged `needs-review`, never deleted.

## Patterns
- Published patterns need ≥2 supporting techniques and ≥2 independent source
  reels (one reel never counts twice). Status by independent sources:
  emerging 2–5, recurring 6–14, strong ≥15 (frequency, not proof of value).
- Every pattern reports core reels (≥2 supporting techniques), dominant share,
  differences, evidence excerpts, discovery method and rationale. Confidence
  is discounted for zero core / dominant share >0.75. Weak candidates are
  stored as pending-review, not published.

## Validation (non-negotiable)
Schemas in `intelligence/schemas/` are enforced by a dependency-free validator.
Checks: schema compliance, unique IDs/names, source existence, pattern refs,
relationships inverse, manifest/raw/technique reconciliation, evidence
provenance, Markdown orphans, confidence ranges. Hard failures exit non-zero;
warnings and human-review items are always reported, never concealed.

## Incomplete data & errors
Limited-extraction / caption-only / no-caption reels are flagged needs-review
in the manifest and processed only on evidence present. Zero-technique reels
are reported as warnings. Original files under `reels/` are never modified.
