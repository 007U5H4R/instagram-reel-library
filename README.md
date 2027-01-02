<div align="center">

# 🎬 Reel Library

### Every Reel worth remembering — extracted, structured, and queryable.

**200 Instagram Reels, posts & YouTube Shorts** turned into a searchable
knowledge base: what was **said**, what was **shown**, and what it **means** —
retrievable by humans and AI assistants alike, without relying on the
original URL.

<br>

[![Entries](https://img.shields.io/badge/entries-200-C9A227?style=for-the-badge&labelColor=1B2A4A)](index.json)
[![Instagram](https://img.shields.io/badge/instagram-144-C9A227?style=for-the-badge&labelColor=1B2A4A)](LINKS.md)
[![YouTube](https://img.shields.io/badge/youtube-56-C9A227?style=for-the-badge&labelColor=1B2A4A)](LINKS.md)
[![Techniques](https://img.shields.io/badge/techniques-70-C9A227?style=for-the-badge&labelColor=1B2A4A)](INTELLIGENCE_README.md)
[![Patterns](https://img.shields.io/badge/patterns-12-C9A227?style=for-the-badge&labelColor=1B2A4A)](INTELLIGENCE_README.md)
[![Validation](https://img.shields.io/badge/validation-hard%3D0-C9A227?style=for-the-badge&labelColor=1B2A4A)](intelligence/reports/validation/validation-report.md)
[![Live Dashboard](https://img.shields.io/badge/live-dashboard-FF5DA2?style=for-the-badge&labelColor=1B2A4A)](https://007u5h4r.github.io/instagram-reel-library/)

<br>

[🎮 Live Dashboard](https://007u5h4r.github.io/instagram-reel-library/) ·
[📊 At a Glance](#-library-at-a-glance) ·
[🗂️ Categories](#️-explore-by-category) ·
[🤖 Ask an AI](#-ask-an-ai-about-this-library) ·
[🧠 Intelligence](#-the-intelligence-layer) ·
[🔗 All Links](LINKS.md) ·
[➕ Adding](#-adding-a-reel)

</div>

---

## ✨ Why This Exists

A saved Reel is a dead end: unsearchable, unquotable, gone when the post is.
This library fixes that. Each item is extracted once into a structured
package — transcript, visual analysis, and a fact-checked analysis — then
categorised, cross-linked, and mined for reusable techniques and patterns.

> [!TIP]
> **Start here:** [`index.json`](index.json) is the catalogue (newest first).
> [`LINKS.md`](LINKS.md) lists every original URL, grouped by category.
> [`categories/README.md`](categories/README.md) is the topic index.

## 📊 Library at a Glance

<div align="center">

| 📥 Entries | 📸 Instagram | ▶️ YouTube | 🧩 Techniques | 🔁 Patterns | ✅ Validation |
|:---:|:---:|:---:|:---:|:---:|:---:|
| **200** | **144** | **56** | **70** | **12** published | **hard = 0** |

</div>

| Layer | What it holds | Count |
|---|---|---:|
| 📦 **Packages** | One structured folder per Reel / post / Short | 200 |
| 🔎 **Raw extractions** | Evidence-graded technique mentions that passed the confidence floor | 335 |
| 🕰️ **Pending review** | Below-floor alias hits — preserved, flagged, never counted | 121 |
| 🧩 **Techniques** | Consolidated, deduplicated, stable IDs | 70 |
| 🔁 **Published patterns** | Cross-Reel patterns with core-Reel evidence (9 recurring · 3 emerging) | 12 |
| 🏷️ **Saturated formula** | Style-menu + comment-gate items, flagged at ingest | 28 |

<sub>Snapshot of the library as of the latest ingest. Counts grow with every
new entry; `index.json` and the
[validation report](intelligence/reports/validation/validation-report.md)
are always the source of truth.</sub>

## 🗂️ Explore by Category

Every entry has exactly **one primary category** from a fixed 10-category
taxonomy, plus free-form `tags` for finer filtering.

| Category | Entries | Share | What belongs here |
|---|---:|:---:|---|
| 🎨 [Design, UI & UX](categories/design-ui-ux.md) | **79** | `███████████░░░░░░░░░` 55% | Product/website/UI/UX design, design systems, Figma, visual design |
| 💻 [AI Coding](categories/ai-coding.md) | **16** | `██░░░░░░░░░░░░░░░░░░` 11% | Claude Code / AI pair-programming, code generation, dev workflows |
| 📣 [Marketing & Content](categories/marketing-content.md) | **14** | `██░░░░░░░░░░░░░░░░░░` 10% | Content creation, social growth, video craft, distribution, SEO |
| 🧊 [3D & Rendering](categories/3d-rendering.md) | **11** | `█░░░░░░░░░░░░░░░░░░░` 8% | three.js/WebGL/Blender, shaders, lighting, materials, realism |
| 🤖 [AI Agents & Automation](categories/ai-agents.md) | **11** | `█░░░░░░░░░░░░░░░░░░░` 8% | Agents, MCP, multi-agent systems, automation workflows |
| 🧪 [AI Models & Tools](categories/ai-models-tools.md) | **9** | `█░░░░░░░░░░░░░░░░░░░` 6% | New models, AI products/tools, prompting, comparisons |
| 📦 [Other](categories/other.md) | **4** | `░░░░░░░░░░░░░░░░░░░░` 3% | Anything that does not fit the categories above |
| 🧭 Product Management | 0 | — | PM frameworks, discovery, prioritisation, metrics, interviews |
| 🚀 Business & Startups | 0 | — | Startups, business models, pricing, sales, finance |
| 👶 Parenting & Childcare | 0 | — | Baby care, childcare, parenting guidance |

<sub>Category pages and `LINKS.md` are generated from `index.json` — never
edit them by hand; both regenerate on every ingest.</sub>

## 🔄 How It Works

<div align="center">

![Reel Library architecture workflow: paste a URL in Muse chat or WhatsApp, extract accessible content, keep transcript and visual analysis separate, analyse and fact-check, categorise with Jev at 0.85 confidence or Muse fallback with design subcategories and a blind audit every 25 auto decisions, commit a structured package to GitHub with index, LINKS and category pages, mine techniques and patterns in the intelligence layer, and serve the private Space and public GitHub Pages dashboards live from the repo](assets/architecture.svg)

</div>

```mermaid
flowchart LR
    A["📎 Paste a URL"] --> B["🔍 Extract accessible content"]
    B --> C["📦 Structured package<br/>transcript · visuals · analysis"]
    C --> D["🗂️ Categorise + index<br/>LINKS.md regenerated"]
    D --> E["🧠 Intelligence update<br/>techniques · patterns · validation"]
    E --> F["💬 Query from ChatGPT / Muse"]
    style A fill:#1B2A4A,color:#F5EFE0,stroke:#C9A227
    style F fill:#1B2A4A,color:#F5EFE0,stroke:#C9A227
```

1. **Paste** an Instagram Reel/post or YouTube Short URL.
2. **Extract** only publicly accessible content — transcript, on-screen
   text, visuals, caption, metadata. Private or inaccessible content is
   reported, never bypassed.
3. **Package** it with said-vs-shown kept strictly separate (below).
4. **Categorise** into the fixed taxonomy; regenerate the index, category
   pages, and [`LINKS.md`](LINKS.md) in the same commit.
5. **Mine** it for techniques and patterns under strict evidence rules.

## 📦 Anatomy of an Entry

Each item lives in `reels/{reel_id}/`:

| File | What it answers |
|---|---|
| [`analysis.md`](reels/DhbFapateJF/analysis.md) | **What it means** — A. Executive Summary · B. Key Takeaways · C. Content Structure · D. Technical Breakdown · E. Fact Verification · F. Implementation Opportunities |
| `transcript.md` | **What was said** — timestamped speech; if there is no speech, it says so plainly |
| `visual_analysis.md` | **What was shown** — on-screen text and visual observations, kept separate from the transcript on purpose |
| `source.md` | **Where it came from** — original URL, creator, caption, provenance |
| `metadata.json` | Machine-readable metadata + processing status |
| `timestamps.json` | Segments, frames, and observations (where applicable) |
| `frames/` | Representative frames, only when authorised media is available |

> [!IMPORTANT]
> Said and shown are never merged. If a claim was only on screen, it lives
> in `visual_analysis.md`; if it was only spoken, it lives in
> `transcript.md`. Exact prompt texts are often comment-gated and not
> returned by the platform — in that case only their labels and structure
> are recorded. Nothing is invented to fill the gap.

## 🤖 Ask an AI About This Library

This repo is built to be read by ChatGPT, Muse, and friends. The retrieval
protocol:

1. **Always start with [`index.json`](index.json)** — every entry, newest
   first, with title, creator, category, tags, dates, status, and path.
   Never guess contents from folder names.
2. **“Latest”** = first `COMPLETED` entry. **“Last N”** = first N
   `COMPLETED` entries. **“Reel X”** = match X against `reel_id`, creator,
   title, or tags; if several match, list them and ask.
3. **One entry:** read `analysis.md` first, then `transcript.md` /
   `visual_analysis.md` for detail. Cite the Reel ID and timestamps.
4. **By topic:** [`categories/README.md`](categories/README.md) for counts,
   then the category page, then the listed folders.
5. **Across the library:** aggregate `category` / `tags` / titles in
   `index.json` first, then verify in the matching `analysis.md` files.
   State how many entries you counted.
6. **Never invent** a Reel, tool, quote, or claim that is not in these
   files. Claims flagged unverified in `analysis.md` §E stay flagged.
   Ignore non-`COMPLETED` entries unless asked.

<details>
<summary><b>💬 Example prompts that work against this structure</b></summary>

<br>

- “Read the latest Instagram Reel I uploaded.”
- “Summarize Reel `DhbFapateJF`.”
- “Read `categories/3d-rendering.md`, then compare the rendering techniques
  across those Reels.”
- “Extract all tools mentioned in the ai-coding category.”
- “Find Reels discussing AI agents and MCP.”
- “Explain the implementation demonstrated in this Reel.”
- “Read `intelligence/taxonomy/patterns.json` and list published patterns
  with core-Reel and independent-cluster counts.”

</details>

## 🧠 The Intelligence Layer

Above the packages sits a derived, regenerable knowledge layer in
[`intelligence/`](intelligence/) — see
[`INTELLIGENCE_README.md`](INTELLIGENCE_README.md) and
[`INTELLIGENCE_RULES.md`](INTELLIGENCE_RULES.md).

- **70 techniques** with stable IDs, evidence grades
  (demonstrated / inferred / mentioned), and full source attribution —
  query [`intelligence/taxonomy/techniques.json`](intelligence/taxonomy/techniques.json).
- **12 published patterns** (7 recurring, 5 emerging), each backed by
  grouped core-Reel evidence — query
  [`intelligence/taxonomy/patterns.json`](intelligence/taxonomy/patterns.json).
  Zero-core patterns are downgraded to pending-review, never published.
- **Alias confidence floor:** a single shared word no longer creates an
  extraction. Below-floor hits (96 so far) are preserved in
  `intelligence/reports/extraction/pending-review-extractions.json` —
  flagged, never counted.
- **Saturation flag:** items matching only already-strong formulas
  (style-menu grid + comment gate) are tagged `saturated_formula`, so
  coverage is never confused with new intelligence.
- **Validation:** hard failures = 0, enforced by schema; warnings and
  review items are reported, not hidden.

> [!NOTE]
> **Evidence quality over counts.** A smaller, reliable knowledge base is
> worth more than a large collection of false positives. Original packages
> in `reels/` are never edited to fit the intelligence layer.

## 🔗 Every Original Link

[`LINKS.md`](LINKS.md) is the clickable catalogue: all 200 original
Reel/Short/post URLs grouped by category, each linking back to its package
here. It regenerates automatically on every ingest
(`python -m pipeline.cli links --root .` to regenerate alone).

## ➕ Adding a Reel

Paste a Reel URL to Muse — the `instagram-reel-ingestion` skill runs this
pipeline, commits the package, and replies with the commit link. Or run the
CLI with an extraction payload; see [`docs/SETUP.md`](docs/SETUP.md).

```sh
python3 -m pipeline.cli validate-url https://www.instagram.com/reel/DhbFapateJF/
python3 -m pipeline.cli check-duplicate <url> --root .
python3 -m pipeline.cli validate <reel_id> --root .
python3 -m unittest discover -s tests
```

- Publicly accessible content only; duplicates are refused unless
  explicitly forced.
- Original videos are **not** committed — text packages only, no media
  binaries, no secrets, no signed URLs.

## 🗺️ Repository Map

```text
index.json                  # 📇 catalogue, newest first — start here
LINKS.md                    # 🔗 every original URL, grouped by category
categories/
  README.md                 # category index with counts
  {category}.md             # one page per used category, newest first
reels/{reel_id}/            # 📦 one structured package per entry
intelligence/               # 🧠 techniques, patterns, taxonomy, reports
pipeline/                   # modular Python ingestion pipeline
scripts/intelligence.py     # intelligence pipeline (extract → validate)
docs/                       # architecture · setup · costs
tests/                      # unit tests
INTELLIGENCE_README.md      # intelligence layer guide
INTELLIGENCE_RULES.md       # evidence & extraction rules
```

## 📚 Documentation

| Doc | What it covers |
|---|---|
| [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) | How the pipeline is put together |
| [`docs/SETUP.md`](docs/SETUP.md) | Setup, environment variables, CLI |
| [`docs/COSTS.md`](docs/COSTS.md) | Cost breakdown (≈ $0 at personal scale) |
| [`INTELLIGENCE_README.md`](INTELLIGENCE_README.md) | Querying & updating the intelligence layer |
| [`INTELLIGENCE_RULES.md`](INTELLIGENCE_RULES.md) | Evidence-quality rules, in full |

## ⚖️ Principles & Caveats

- **Accessible public content only.** No bypassing authentication,
  private accounts, or platform controls — ever.
- **Unverified stays unverified.** Promotional and uncheckable claims are
  flagged in `analysis.md` §E, not laundered into facts.
- **Gated means gated.** Comment-gated prompt/code texts that the platform
  does not return are recorded as structure only.
- **Public by owner's choice.** This repo contains extracted
  captions/transcripts of third-party Reels for personal research.
  Respect creators' copyright; do not redistribute.

---

<div align="center">

**🎬 Reel Library** · deep navy · warm ivory · gold

<sub>Built with Muse · Paste a link, get a knowledge package ·
[Index](index.json) · [All links](LINKS.md) ·
[Categories](categories/README.md) ·
[Intelligence](INTELLIGENCE_README.md)</sub>

</div>
