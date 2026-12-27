# Reel Intelligence Engine

Structured technique + pattern knowledge extracted from every reel in this library. Original reel packages in `reels/` are untouched; this layer is derived and regenerable.

## Layout
- `intelligence/techniques/<domain>/*.md` — one human-readable record per consolidated technique
- `intelligence/patterns/<group>/*.md` — cross-reel patterns with evidence
- `intelligence/taxonomy/techniques.json` · `patterns.json` · `relationships.json` · `domains.json` — machine-readable knowledge base
- `intelligence/schemas/` — JSON schemas
- `intelligence/reports/` — audit, raw extractions, processing manifest, validation report
- `scripts/intelligence.py` — sequential pipeline (see INTELLIGENCE_RULES.md)

## Querying (e.g. from ChatGPT)
- "Read intelligence/taxonomy/patterns.json in 007U5H4R/instagram-reel-library and list strong patterns with source counts."
- "Read intelligence/techniques/design-ux/ and summarise reusable interaction techniques with confidence ≥80."
- "Which techniques support PATTERN-UX-001, and which reels evidence each?"

## Updating
After adding a reel: `python3 scripts/intelligence.py all` (incremental-safe, idempotent), validate, commit derived files with the reel package.
