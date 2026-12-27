# Instagram Reel Library

A personal, searchable knowledge library of Instagram Reels. Each Reel is
extracted into a structured package — what was **said** (`transcript.md`),
what was **shown** (`visual_analysis.md`, kept separate on purpose), and a
structured `analysis.md` — so the content can be retrieved and analysed from
GitHub without relying on the Instagram URL.

```
index.json                 # catalogue, newest first — start here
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
5. Across the library (e.g. "all tools mentioned", "Reels about AI agents
   and MCP"), aggregate `tags`/titles in `index.json` first, then open the
   matching `analysis.md` files to verify. State how many Reels you counted.
6. Ignore entries whose status is not `COMPLETED` unless asked. Never invent
   a Reel, tool, quote or claim that is not in these files. Claims flagged
   unverified in `analysis.md` §E must stay flagged.

Example prompts that work against this structure: "Read the latest Instagram
Reel I uploaded." · "Summarize Reel DhbFapateJF." · "Compare the technical
concepts in my last five Reels." · "Extract all tools mentioned across my
Reel library." · "Find Reels discussing AI agents and MCP." · "Explain the
implementation demonstrated in this Reel."

## Adding a Reel

Paste a Reel URL to Muse (the `instagram-reel-ingestion` skill runs this
pipeline), or run the CLI with an extraction payload — see `docs/SETUP.md`.
Publicly accessible Reels only; private/inaccessible content is reported,
never bypassed. Duplicates are refused unless explicitly forced. Original
videos are not committed (Git LFS / external storage if retention is needed).

## Privacy

This repository is private. It contains extracted captions/transcripts of
third-party Reels for personal research; respect creators' copyright and do
not redistribute.
