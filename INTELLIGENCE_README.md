# Reel Intelligence Engine (v2)

Structured technique + pattern knowledge extracted from every reel in this
library. Original reel packages in `reels/` are untouched; this layer is
derived, evidence-graded and regenerable. Baseline v1 audit:
`intelligence/reports/audit/baseline-audit.md`; final v2 audit:
`intelligence/reports/audit/final-audit.md`.

## Layout
- `intelligence/techniques/<domain>/*.md` — one record per technique (70)
- `intelligence/patterns/<group>/*.md` — published patterns with core/dominant evidence
- `intelligence/taxonomy/{techniques,patterns,relationships,domains,id-registry}.json`
- `intelligence/schemas/` — enforced JSON schemas
- `intelligence/reports/{audit,extraction,normalisation,pattern-detection,validation}/`
- `scripts/intelligence.py` — sequential pipeline (see INTELLIGENCE_RULES.md)

## Querying (e.g. from ChatGPT)
- "Read intelligence/taxonomy/patterns.json in 007U5H4R/instagram-reel-library and list strong patterns with core-reel counts."
- "Which techniques were discovered by co-occurrence, and what evidence supports them?"
- "Read intelligence/reports/validation/validation-report.md and summarise warnings and review items."

## Updating
After adding a reel: `python3 scripts/intelligence.py extract --only <REEL_ID>`
then `normalise`, `patterns`, `validate`; commit derived files with the reel
package. Full regeneration: `python3 scripts/intelligence.py all --rebuild`.
