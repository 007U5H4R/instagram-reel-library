# Repository Audit — 2026-12-27

## Existing architecture
Public repo `007U5H4R/instagram-reel-library`: `index.json` (106 entries, newest-first), `categories/` (overview + per-category pages), `reels/{id}/` packages (source.md, metadata.json, transcript.md, visual_analysis.md, analysis.md, timestamps.json), `pipeline/` Python ingestion code, `sources/` URL lists, `docs/`, `tests/`. GitHub index verified identical to local mirror before changes.

## Available source data
106/106 indexed reels have complete six-file packages. Categories: design-ui-ux 48, marketing-content 14, ai-coding 11, ai-agents 11, ai-models-tools 9, 3d-rendering 9, other 4. Analysis files carry A–F sections (summary, takeaways, structure, technical breakdown, fact verification, implementation opportunities) — rich extraction input; visual_analysis separates shown from said.

## Missing / incomplete data
6 reels flagged needs-review (limited extraction / caption-only / no captions): DhXnvnPBoR1, DfoKAmLO2Oj, Dg-OFQPIRVm, Dg26UzwBxGW, vIJBKMYRRxM, vbNXhtxBNUc. Frames are largely absent (no authorised video bytes); transcript timing often approximate. Extraction therefore weights analysis+visual text and labels evidence honestly.

## Metadata conventions
Stable reel IDs (Instagram shortcode / YouTube video ID), one primary category from a fixed 10-category taxonomy + free tags, one-line summary, COMPLETED status. Intelligence layer reuses these IDs unchanged.

## Compatibility issues
None blocking: intelligence layer is additive (`intelligence/`, `scripts/`, two root docs). No existing file is rewritten. Derived files are regenerable, so schema changes use full rebuild.

## Recommended integration
Sequential rule-based pipeline (`scripts/intelligence.py`) with curated technique taxonomy + alias normalisation, evidence/confidence per record, pattern detection gated at ≥2 independent reels, validation report per run. Incremental = rerun after ingest (idempotent); rebuild = same command after rule changes.
