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

## v2.1 Evidence Integrity & Discovery Hardening
- **Discovery:** Process A known-pattern matching; Process B algorithmic
  candidate generation (co-occurrence, Jaccard, lift, containment, semantic
  mechanism similarity) → evaluation → acceptance. No hardcoded accepted
  list in code. Candidate states: candidate / needs-review / accepted /
  rejected, all traceable in `taxonomy/patterns.json`. Human acceptances
  live in `taxonomy/review-decisions.json` (candidate ID, decision, reviewer,
  reason, date) and are re-validated against the gates every run. Strict
  auto-acceptance requires ≥3 core reels, ≥3 core source clusters,
  dominant share ≤0.70, semantic similarity ≥0.20, ≥6 source clusters.
- **Core-evidence gate:** a core reel evidences ≥2 supporting techniques.
  Zero-core patterns are family-resemblance-only: preserved with their IDs in
  pending-review, never published, never deleted. Recurring requires core
  evidence across ≥2 source clusters; strong requires ≥15 independent
  clusters, ≥3 core reels, ≥3 core source clusters, dominant share ≤0.90.
  Maturity, recurrence, confidence and review state are separate fields.
- **Pattern proof:** evidence is grouped by core reel (technique, source
  file, section, classification, matched alias, context). A pattern is
  `demonstrated` only when a core reel demonstrates ≥2 supporting
  techniques together; otherwise `inferred`.
- **Source independence:** creator = normalised handle; content families
  union only on same-creator title/summary similarity ≥0.50 or near-duplicate
  ≥0.75. Recurrence/confidence use source clusters with capped
  per-family contribution; raw reel counts stay visible. States: confirmed-independent (human approval only, see below) /
  not-detected-as-related / likely-related / unknown-independence.
- **Safe CLI:** `--only` only with `extract`; `--rebuild` only with
  `all|extract` plus `--confirm-rebuild`; rebuild+only rejected; unknown
  reel IDs and missing/stale prerequisites fail non-zero before destructive
  work. Incremental = `extract --only <id>` then `normalise`, `patterns`,
  `validate` (downstream always from complete data). Outputs deterministic
  and byte-idempotent.

## v2.1.1 Reliability & Evidence Integrity Hardening
- **Independence semantics:** `confirmed-independent` is never auto-assigned;
  absence of detected similarity is not proof of independence. Auto states:
  `not-detected-as-related` (singleton family, sole reel from that creator),
  `likely-related` (multi-reel family or same-creator sibling, reason recorded),
  `unknown-independence` (missing creator; forms no cluster, never counts
  as independent). Unique creators, content families and independent source
  clusters (components over same known creator OR same family) are distinct;
  recurrence/confidence count clusters, so one creator's many reels count
  once. Family signals: same-creator title/summary ≥0.50, same-creator
  series markers + ≥0.30, near-duplicate title/caption/transcript ≥0.75,
  transcript similarity ≥0.50. Uncertainty flags travel with every metric.
- **Destructive CLI:** `--rebuild` only via
  `all --rebuild --confirm-rebuild`; `extract --rebuild` is rejected before
  any mutation. Prerequisites (index, id-registry, review decisions, reels/)
  are preflight-parsed before deletion. Rebuild preserves `reels/`,
  id-registry, review decisions and audit reports, and leaves a
  `.rebuild-incomplete` marker (validation hard-fails) until downstream
  regeneration completes.
- **Evidence provenance:** complete machine-readable evidence for every core
  reel in `taxonomy/patterns.json` (`evidence_coverage.complete=true`, no
  6-reel/8-excerpt caps); Markdown excerpts are labelled samples. Validation
  recomputes core reels from technique evidence and checks coverage,
  excerpt-set equality, duplicates, allowlisted source files and both
  directions of the demonstrated-together rule.

- **Canonical source-cluster terminology:** creator (unique_creators),
  content family (content_family), and source cluster (connected component
  over same known creator OR same content family; unknown creators form no
  source cluster) are the only terms. One shared calculation,
  `source_clusters()`, feeds the summary, technique metrics, pattern
  recurrence and core metrics — they cannot diverge. Legacy names
  (independent_source_clusters, core_creator_clusters, creator_cluster)
  are retired; validation hard-fails if they reappear in generated JSON.
- **Human-confirmed independence:** `confirmed-independent` requires an
  explicit approval record in `taxonomy/independence-approvals.json`
  (approval_id, scope{type: reel|source_cluster, reel_ids}, decision
  confirmed-independent|revoked, approver, reason, evidence, date,
  previous_decision; schema in `schemas/independence-approval.schema.json`).
  Validation hard-fails a confirmed label without a matching complete
  approval, and incomplete/unknown-reel approvals. No approvals exist yet.
  Approval records are validated three ways in pipeline validation: against
  the JSON schema (evidence = non-empty list of non-empty strings; date =
  actual calendar date, `format: date`), against the mirrored application
  rules (structural disagreement between the two is itself a hard failure),
  and as a deterministic history chain — unique approval_ids,
  previous_decision must reference an earlier valid record, a revocation
  must reference the confirmed-independent approval it revokes and cover
  only reels it still grants (no double/out-of-scope revocation, no
  overlapping active grants, chain dates non-decreasing). Invalid records
  grant and revoke nothing.

## v2.2 Alias Confidence Floor & Saturation Flag (2026-12-29 saturation audit)
- **Confidence floor:** an extraction enters raw only on an exact technique
  name, OR ≥2 distinct aliases evidenced in ≥2 distinct contexts
  (independent hits), OR one specific multiword/hyphenated alias with
  demonstrated/inferred evidence, OR one canonical single-token identifier
  (`mcp`, `hdri`, `pbr`, structured comment-gate signal). Generic
  single-word alias hits and mentioned-only phrases are demoted to
  `reports/extraction/pending-review-extractions.json`: preserved with
  provenance, flagged, never counted in techniques/patterns until a human
  promotes them. Validation hard-fails if pending overlaps raw or is
  counted in technique evidence.
- **Semantic guards tightened** for the audit's false positives:
  glassmorphism/liquid-glass require navigation context in the same clause
  (a style label is not navigation); `one accent` requires palette/
  interactive context; drag-and-drop requires planning context;
  `volumetric`/`fog` require lighting/atmosphere context (terrain and
  style labels do not count); analyst-meta `connector` references
  ("returned by the connector") are not MCP integration; contrastive
  negation ("rather than comment-gated…") is rejected.
- **Saturation flag:** a reel whose raw techniques are only
  Style-Menu Specimen Grids (+ Comment-Gated Lead Magnets) is tagged
  `saturated_formula` in the processing manifest, printed by `extract`,
  and listed in the validation report — library coverage, not new
  intelligence.
- Retro-clean effect at introduction (139 reels): raw 359 → 256,
  93 pending-review extractions, techniques with evidence 70 → 63
  (7 preserved as needs-review, IDs unchanged), published patterns
  14 → 12. Downgrades are the point: evidence quality over counts.
