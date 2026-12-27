"""Category taxonomy: one primary category per Reel + free tags.

Stable, small (<=10) top-level categories so retrieval by category stays
easy for ChatGPT and humans. Category pages under categories/ are generated
from index.json — never edit them by hand; run `python -m pipeline.cli
recategorise --root .` (ingest does this automatically).
"""
from __future__ import annotations
import json
from pathlib import Path

# slug -> (display name, description, keyword signals for auto-classify)
CATEGORIES: dict[str, tuple[str, str, tuple[str, ...]]] = {
    "3d-rendering": ("3D & Rendering",
        "three.js/WebGL/Blender, shaders, lighting, materials, visual realism techniques",
        ("rendering", "threejs", "three.js", "webgl", "blender", "shader", "pbr",
         "ambient occlusion", "volumetric", "ray tracing", "realistic", "3d")),
    "ai-coding": ("AI Coding",
        "Claude Code / AI pair-programming, code generation, dev workflows, building with AI",
        ("claude code", "claudecode", "cursor", "copilot", "vibe coding",
         "code generation", "programming", "developer", "animation styles", "coding agent")),
    "ai-agents": ("AI Agents & Automation",
        "Agents, MCP, multi-agent systems, automation workflows, agent tooling",
        ("agent", "mcp", "automation", "workflow", "multi-agent", "langchain")),
    "ai-models-tools": ("AI Models & Tools",
        "New models, AI products/tools, prompting techniques, model comparisons",
        ("gpt", "gemini", "llm", "ai model", "ai tool", "model release", "chatgpt")),
    "product-management": ("Product Management",
        "PM frameworks, discovery, prioritisation, metrics, interviews, strategy",
        ("product management", "product manager", "prioritisation", "prioritization",
         "roadmap", "discovery", "metrics", "pm interview")),
    "design-ui-ux": ("Design, UI & UX",
        "Product/website/UI/UX design, design systems, Figma, visual design",
        ("ui design", "ux design", "figma", "design system", "website design",
         "product design", "typography", "branding")),
    "marketing-content": ("Marketing & Content",
        "Content creation, social growth, video/Reels craft, distribution, SEO",
        ("marketing", "content creation", "instagram growth", "viral", "seo",
         "copywriting", "audience")),
    "business-startups": ("Business & Startups",
        "Startups, business models, pricing, sales, founder lessons, finance",
        ("startup", "business model", "pricing", "revenue", "founder", "sales")),
    "parenting-childcare": ("Parenting & Childcare",
        "Baby care, childcare, parenting guidance (e.g. Cradlekin-relevant)",
        ("baby", "childcare", "parenting", "toddler", "nanny", "newborn")),
    "other": ("Other", "Anything that does not fit the categories above", ()),
}
DEFAULT_CATEGORY = "other"

def classify(title: str = "", tags: list | None = None, text: str = "") -> str:
    """Pick the primary category by keyword score over title+tags+text.
    Title/tag hits weigh more. Ties break by taxonomy order above, so
    3d-rendering beats generic ai-models-tools for rendering Reels."""
    hay_title = (title or "").lower()
    hay_tags = " ".join(tags or []).lower()
    hay_text = (text or "").lower()[:8000]
    best, best_score = DEFAULT_CATEGORY, 0
    for slug, (_name, _desc, keywords) in CATEGORIES.items():
        score = sum(3 for k in keywords if k in hay_title)
        score += sum(3 for k in keywords if k in hay_tags)
        score += sum(1 for k in keywords if k in hay_text)
        if score > best_score:
            best, best_score = slug, score
    return best

def valid_category(slug: str | None) -> str:
    return slug if slug in CATEGORIES else DEFAULT_CATEGORY

def _entry_line(r: dict) -> str:
    date = (r.get("published_at") or r.get("processed_at") or "")[:10]
    summary = r.get("summary") or ""
    tags = ", ".join(r.get("tags") or [])
    return (f"- **[{r['reel_id']}](../{r.get('path', 'reels/' + r['reel_id'] + '/')})** — "
            f"{r.get('title') or r['reel_id']} · @{r.get('creator_username') or 'unknown'} · {date}"
            + (f"\n  - {summary}" if summary else "")
            + (f"\n  - Tags: {tags}" if tags else ""))

def regenerate_category_pages(root: Path) -> dict[str, int]:
    """Rewrite categories/README.md + categories/<slug>.md from index.json.
    Returns {category: count} for used categories. Entries newest first
    (index.json order)."""
    idx = json.loads((root / "index.json").read_text(encoding="utf-8"))
    reels = idx.get("reels", [])
    for r in reels:  # backfill safety
        r["category"] = valid_category(r.get("category"))
    counts: dict[str, int] = {}
    for r in reels:
        counts[r["category"]] = counts.get(r["category"], 0) + 1
    cat_dir = root / "categories"
    cat_dir.mkdir(exist_ok=True)
    lines = ["# Categories", "",
             "Every Reel has exactly one primary category (plus free-form tags in",
             "`index.json`). These pages are generated from `index.json` — do not edit",
             "by hand. To retrieve by category, read the category page first, then open",
             "the listed Reel folders (`transcript.md`, `visual_analysis.md`, `analysis.md`).",
             "", "| Category | Reels | What belongs here |", "|---|---|---|"]
    for slug, (name, desc, _kw) in CATEGORIES.items():
        n = counts.get(slug, 0)
        label = f"[{name}]({slug}.md)" if n else name
        lines.append(f"| {label} (`{slug}`) | {n} | {desc} |")
    lines += ["", f"Total: {len(reels)} Reels. Taxonomy is fixed at {len(CATEGORIES)} "
              "categories; new topics go in tags, not new categories, unless a category "
              "is deliberately added to `pipeline/categories.py`."]
    (cat_dir / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    for slug, (name, desc, _kw) in CATEGORIES.items():
        entries = [r for r in reels if r["category"] == slug]
        if not entries:
            continue
        page = [f"# {name} (`{slug}`)", "", desc + ".", "",
                f"{len(entries)} Reel(s), newest first. Read a Reel's `analysis.md` for the "
                "breakdown, `transcript.md` for what was said, `visual_analysis.md` for "
                "what was shown.", ""]
        page += [_entry_line(r) for r in entries]
        (cat_dir / f"{slug}.md").write_text("\n".join(page) + "\n", encoding="utf-8")
    return counts
