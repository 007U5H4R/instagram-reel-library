# Intelligence Rules — source of truth

## Pipeline (single, sequential; no agents/orchestration)
Audit → Source inspection → Per-reel extraction → Normalisation → Pattern detection → Evidence validation → JSON+Markdown generation → Quality report. Stages: `python3 scripts/intelligence.py extract|normalise|patterns|validate|reports|all [--rebuild]`. Incremental: rerun `all` after adding a reel — stable IDs and full regeneration of derived files make reruns idempotent (no duplicate records); `--rebuild` is the same full regeneration after rule/schema changes.

## Extraction
- Inputs per reel: analysis.md, visual_analysis.md, transcript.md, index metadata. Never transcript alone.
- A technique is extracted only when a curated alias matches (word-boundary) in the reel's own files. Matched aliases are recorded as evidence.
- Technologies are recorded only when named in that reel's files. Never infer a stack from an effect.
- Evidence: `demonstrated` = matched in visual_analysis/analysis; `inferred` = matched only in title/summary/tags/transcript. Confidence 62 inferred / 80 demonstrated / 88 multi-alias demonstrated, +5 (cap 95) at ≥5 source reels.

## Naming, IDs, taxonomy
- IDs: `TECH-{DOMAIN}-{NNN}`, `PATTERN-{DOMAIN}-{NNN}`, assigned in taxonomy definition order, never regenerated or reused.
- Domains: design-ux, animation-motion, 3d-rendering, ai-coding, ai-agents, marketing-content, other.
- Complexity: low|medium|high|very-high. Reusability: high|context-dependent|highly-specialised.

## Normalisation
- Aliases map to one canonical technique only when mechanism/trigger/outcome match (curated in scripts/intelligence.py). Meaningful differences stay separate records. Consolidation retains every source reel, alias and evidence entry; nothing is discarded.

## Patterns
- A pattern needs ≥2 supporting techniques and ≥2 independent source reels (one reel never counts twice).
- Status: emerging <6 source reels, recurring 6–14, strong ≥15. Candidates failing evidence are recorded as rejected, not published as patterns.
- Every pattern states common principle, supporting techniques, source reels and meaningful differences.

## Validation (non-negotiable)
Every technique ≥1 valid source; every pattern ≥2 independent sources; unique IDs; no broken references; valid JSON; demonstrated/inferred distinguishable; reruns create no duplicates. See intelligence/reports/pattern-detection/validation-report.md.

## Incomplete data & errors
Reels with limited extraction / caption-only / no captions are processed but flagged `needs-review` in the processing manifest; their techniques carry the evidence actually present. Original reel files are never modified.
