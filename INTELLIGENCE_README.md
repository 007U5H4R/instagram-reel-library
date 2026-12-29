# Reel Intelligence Engine (v2.2)

Structured technique + pattern knowledge extracted from every reel in this
library. Original reel packages in `reels/` are untouched; this layer is
derived, evidence-graded and regenerable. Audits:
`intelligence/reports/audit/v2.1.1-baseline.md` and `v2.1.1-final-audit.md`.

## Layout
- `intelligence/techniques/<domain>/*.md` — one record per technique (70)
- `intelligence/patterns/<group>/*.md` — published patterns with grouped
  core-reel evidence proof (zero-core patterns are pending-review, not here)
- `intelligence/taxonomy/{techniques,patterns,relationships,domains,id-registry,review-decisions,source-independence,independence-approvals}.json`
- `intelligence/schemas/` — enforced JSON schemas
- `intelligence/reports/{audit,extraction,normalisation,pattern-detection,validation,source-independence}/`
- `scripts/intelligence.py` — sequential pipeline (see INTELLIGENCE_RULES.md)

## Querying (e.g. from ChatGPT)
- "Read intelligence/taxonomy/patterns.json in 007U5H4R/instagram-reel-library and list published patterns with core-reel and independent-cluster counts."
- "Which candidates are pending review, and why did zero-core patterns get downgraded?"
- "Read intelligence/reports/source-independence/source-independence-report.md and summarise creator concentration."

## Updating
After adding a reel: `python3 scripts/intelligence.py extract --only <REEL_ID>`
then `normalise`, `patterns`, `validate`; commit derived files with the reel
package. Full regeneration (destructive to derived files only):
`python3 scripts/intelligence.py all --rebuild --confirm-rebuild`.
Unsafe flag combinations are rejected before any work happens.
Below-floor alias hits land in `intelligence/reports/extraction/pending-review-extractions.json`
(preserved, not counted); saturated style-menu+gate reels are flagged
`saturated_formula` in the processing manifest (see INTELLIGENCE_RULES.md v2.2).
