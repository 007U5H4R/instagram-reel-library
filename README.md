# Instagram Reel Library

A personal, searchable knowledge library of Instagram Reels. Each Reel is
extracted into a structured package — what was **said** (`transcript.md`),
what was **shown** (`visual_analysis.md`, kept separate on purpose), and a
structured `analysis.md` — so the content can be retrieved and analysed from
GitHub without relying on the Instagram URL.

```
index.json                 # catalogue, newest first — start here
LINKS.md                   # every original Reel/Short/post URL, grouped by category
categories/README.md       # category index with counts — start here for topics
categories/{category}.md   # one page per used category, newest first
reels/{reel_id}/
  source.md                # URL, creator, caption verbatim, provenance
  metadata.json            # machine-readable metadata + status
  transcript.md            # timestamped speech (separate from visuals)
  visual_analysis.md       # on-screen text, visual observations, frames
  analysis.md              # summary, takeaways, structure, fact-check, opportunities
  timestamps.json          # segments + frames + observations
  frames/                  # representative frames (when authorized media available)
pipeline/                  # modular Python ingestion pipeline
docs/                      # architecture, setup, costs
tests/                     # unit tests (python3 -m unittest discover -s tests)
```

## How to answer questions about this library (for AI assistants, incl. ChatGPT)

1. ALWAYS start by reading `index.json`. It lists every Reel newest first,
   with title, creator, tags, dates, status and path. Do not guess contents
   from folder names.
2. "Latest Reel" = first entry in `index.json` with status `COMPLETED`.
   "Last N Reels" = first N `COMPLETED` entries. "Reel X" = match X against
   `reel_id`, creator, title or tags in `index.json`; if several match, list
   them and ask which one.
3. For one Reel, read `reels/{reel_id}/analysis.md` first, then
   `transcript.md` (what was said) and `visual_analysis.md` (what was shown)
   for detail. Cite the Reel ID and timestamps for claims.
4. To compare Reels, read each `analysis.md` (Executive Summary, Key
   Takeaways, Technical Breakdown) and compare on those headings.
5. By category/topic: read `categories/README.md` for counts, then
   `categories/{category}.md` (e.g. `categories/3d-rendering.md`) for that
   category's Reels newest first with one-line summaries, then open the
   listed Reel folders. Every Reel has exactly one primary `category` in
   `index.json` plus free-form `tags` for finer filtering.
6. Across the library (e.g. "all tools mentioned"), aggregate
   `category`/`tags`/titles in `index.json` first, then open the matching
   `analysis.md` files to verify. State how many Reels you counted.
7. Ignore entries whose status is not `COMPLETED` unless asked. Never invent
   a Reel, tool, quote or claim that is not in these files. Claims flagged
   unverified in `analysis.md` §E must stay flagged.

Example prompts that work against this structure: "Read the latest Instagram
Reel I uploaded." · "Summarize Reel DhbFapateJF." · "Read
categories/3d-rendering.md, then compare the rendering techniques across those
Reels." · "Extract all tools mentioned in the ai-coding category." · "Find
Reels discussing AI agents and MCP." · "Explain the implementation
demonstrated in this Reel."

## Categories (fixed taxonomy, 10)

One primary category per Reel, assigned at ingest (auto-classified from
title/tags/analysis, overridable); finer topics live in `tags`. Category
pages and `LINKS.md` (every original source URL, grouped by category) are
generated from `index.json` — never edit them by hand; both regenerate on
every ingest (`python -m pipeline.cli links --root .` for LINKS.md alone).

`3d-rendering` · `ai-coding` · `ai-agents` · `ai-models-tools` ·
`product-management` · `design-ui-ux` · `marketing-content` ·
`business-startups` · `parenting-childcare` · `other`

See `categories/README.md` for counts and what belongs in each.

## Adding a Reel

Paste a Reel URL to Muse (the `instagram-reel-ingestion` skill runs this
pipeline), or run the CLI with an extraction payload — see `docs/SETUP.md`.
Publicly accessible Reels only; private/inaccessible content is reported,
never bypassed. Duplicates are refused unless explicitly forced. Original
videos are not committed (Git LFS / external storage if retention is needed).

## Privacy

This repository is public (owner's choice). It contains extracted captions/transcripts of
third-party Reels for personal research; respect creators' copyright and do
not redistribute.

## Intelligence layer
Techniques and cross-reel patterns extracted from all reels live in `intelligence/` — see `INTELLIGENCE_README.md` and `INTELLIGENCE_RULES.md`. Query `intelligence/taxonomy/patterns.json` / `techniques.json` for structured retrieval.
