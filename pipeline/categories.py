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

# --- Boundary conventions (criteria v2.1) -----------------------------------
# Adopted from the Jev categorisation pilot (2027-01-01): v1 criteria agreed
# with existing labels on 74.0% of 177 entries; these boundary conventions
# reached 89.3% on the same (tuned) set, 92.1% on later-era items.
# They define where each category boundary sits for any categoriser
# (human, Muse, or Jev in shadow mode). Slugs/taxonomy unchanged;
# existing entries are NOT relabelled by this change. These definitions
# are not rendered into categories/ pages (short descriptions above are).
CRITERIA_VERSION = 'v2.1'
CRITERIA_INSTRUCTIONS = 'Which single primary category best fits this Instagram Reel or post? Apply the boundary conventions in each definition: they override the surface topic. In particular, a named AI tool (Claude, Higgsfield, Gemini) does not by itself decide the category; decide by what the item teaches or showcases, using the precedence rules stated. Pick exactly one.'
BOUNDARY_CRITERIA: dict[str, str] = {
    '3d-rendering': "3D output and rendering realism: three.js/WebGL/Blender, 3D models, 3D animation, 3D games, shaders, lighting, materials, 'make it realistic' keywords. PRECEDENCE: if the subject/output is a 3D model, 3D animation, playable 3D game or rendered scene, choose this even when Claude Code, a skill pack or code builds it, and even when framed as a build story.",
    'ai-coding': 'Building with code/AI coding tools where the build capability itself is the subject: Claude Code workflows, GitHub repos and skill files for building software, dev infrastructure/hosting, procedural/code-generated media as a coding technique, app/game build walkthroughs. NARROW: a menu/list/grid of animation styles, website/video effects, loaders, micro-interactions or UI specimens is design-ui-ux even if code-drawn, Claude-built or prompt-gated; UI animation libraries and design plugins/skills for making sites look good are design-ui-ux. Skill/repo lists for a human developer are ai-coding, not ai-agents, unless harness/orchestration is the subject. Exceptions: 3D output -> 3d-rendering; publishable viral/documentary/cartoon content workflows -> marketing-content.',
    'ai-agents': 'Agent systems and their harness: autonomous/multi-agent setups, MCP/connectors as agent tooling, harness/prompt audits, Claude Code mods/plugins that change agent behaviour, automation that runs a job end-to-end, agentic-engineering talks. NARROW: ordinary skill files, skill lists and repos (even Claude Code skills) are ai-coding unless the subject is agent behaviour, orchestration, connection or audit. Design plugins/MCP for visual output are design-ui-ux.',
    'ai-models-tools': 'NARROW residual: the model/tool/prompt itself is the subject and no output domain dominates — prompting language (vague vs specific words), model settings/custom instructions, model routing/cost choices (e.g. Sonnet main + Opus advisor), capability workarounds (give Claude ears/eyes), tool lists for a model capability. Do NOT choose this merely because Claude/an AI tool is named, and not for style/effect menus (design-ui-ux), skill/repo build capability (ai-coding), agent systems (ai-agents), viral/content workflows (marketing-content) or 3D output (3d-rendering). A settings/prompt trick to make writing sound human is ai-models-tools unless framed as blog/audience content production.',
    'product-management': 'Product management: PM frameworks, discovery, prioritisation, metrics, interviews, product strategy.',
    'design-ui-ux': 'Visual design and UI/UX craft: UI/UX patterns, spacing/hierarchy rules, dashboards/app walkthroughs as design (including AI-assistant app concepts), design systems/design.md style files, design plugins and UI/animation libraries, typography, branding, illustration/graphic/anime/photo-editing/paper-animation style menus, specimen grids (including code-drawn loaders, AI-thinking states, paper folds), micro-interactions, website/video effects lists, motion-design/showreel specimens and motion-prompt galleries, navigation patterns, editing styles/effects breakdowns, templates. PRECEDENCE: these stay design even when made with Claude/Codex/prompts, code-drawn, or gated behind a comment word. Exceptions: hooks/viral formats and workflows explicitly to produce viral/documentary/cartoon audience content -> marketing-content; repos/skills whose subject is build capability rather than a visual menu -> ai-coding; 3D models/scenes -> 3d-rendering (a specimen grid of folds/animations is design, not 3d).',
    'marketing-content': 'Content and audience growth: visual hooks, viral formats, LinkedIn/social graphic formats, talking-head/Reels craft for growth, humanising/AI-detection framed for blogs/audience writing, agency/client-acquisition stories and tools, and workflows explicitly to produce publishable viral/documentary/cartoon/animated-short audience content. NARROW: motion-design specimens, showreels, paper animations and motion-prompt galleries without a viral/audience/client frame are design-ui-ux; editing styles/effects breakdowns are design-ui-ux. Choose marketing over ai-coding/ai-models-tools only when audience/client content production is the explicit end.',
    'business-startups': 'Business itself is the subject: business models, pricing, sales systems, founder lessons, finance. NARROW: agency marketing stories, client proposals and growth content are marketing-content, not this.',
    'parenting-childcare': 'Parenting and childcare: baby care, childcare, parenting guidance, nanny topics.',
    'other': 'No clear craft/tech subject: sparse teasers with little extracted content, consumer gadgets, desk companions/toys, miscellaneous products. A planner/app screen shown as UI design is design-ui-ux, not this.',
}

# --- design-ui-ux subcategories (subcat-v1) --------------------------------
# Adopted 2027-01-02 after a Jev pilot on all 128 design-ui-ux entries:
# blind-sample agreement 29/30 (96.7%), >=0.85 confidence on 100/128.
# Criteria text below is verbatim from the pilot (subcat-v1-pilot) for
# auditability; the two optional tweaks discussed post-pilot (planner/
# dashboard hybrids -> dashboard-dataviz; app walkthroughs with design
# content -> ui-ux-patterns) were NOT folded in. Primary taxonomy above
# is unchanged; subcategory refines design-ui-ux only and is null for
# every other category.
SUBCAT_CRITERIA_VERSION = 'subcat-v1'
SUBCAT_CRITERIA_INSTRUCTIONS = 'Which single subcategory best fits this design-ui-ux Reel/post? Apply the boundary conventions in each definition: they override surface keywords. A named AI tool (Claude, Higgsfield, Kling) does not decide; decide by output medium and retrieval intent: what would someone be looking for when they retrieve this? Pick exactly one.'
# slug -> (display name, short description for category page)
SUBCATEGORIES: dict[str, tuple[str, str]] = {
    "animation-style-menus": ("Animation Style Menus",
        "Aesthetic catalogues of animation/anime/cartoon/paper-animation looks, explainer/story animation formats"),
    "ui-motion": ("UI Motion",
        "Implementable interface motion: loaders, micro-interactions, toggles, UI transitions, motion specimens"),
    "ui-ux-patterns": ("UI/UX Patterns",
        "Static interface design: components, layouts, spacing/hierarchy rules, UX principles, app/screen design"),
    "poster-graphic": ("Poster & Graphic Styles",
        "Static visual styles: poster/graphic/illustration/art styles, typographic and print treatments"),
    "video-editing": ("Video Editing & Effects",
        "Effects on source footage/talking-head: editing styles, VOX, camera moves, video transitions"),
    "web-design": ("Web Design",
        "Whole-site/page design: landing pages, website styles/templates, hero sections, anti-slop website fixes"),
    "dashboard-dataviz": ("Dashboards & Data Viz",
        "Dashboard design/concepts, charts, funnels, animated data displays"),
    "other-design": ("Other Design",
        "Escape hatch: templates, planners, app tours/showcases, misc design-adjacent items"),
}
SUBCATEGORY_CRITERIA: dict[str, str] = {
    'animation-style-menus': "Aesthetic catalogues of animation LOOKS: menus/lists/grids of named animation, anime, cartoon, paper-animation or illustration-animation styles applied to a scene/character/story (e.g. '10 Claude animation styles', anime style menus), plus explainer/story animation formats and animated-film craft. PRECEDENCE: if the output is an animated scene/character/story whose style is the subject, choose this even when prompts/code/AI tools make it. NOT interface motion: loaders, toggles, transitions inside a product UI are ui-motion even if called animation styles.",
    'dashboard-dataviz': "Dashboards and data displays: dashboard design/concepts, charts, funnels, animated data, data-visualisation specimens. PRECEDENCE: data display is here even when animated or inside an app; generic app screens without data focus are ui-ux-patterns.",
    'other-design': "Escape hatch only: templates (recap/Polaroid), planners, app tours/showcases with no design lesson, misc design-adjacent items fitting none above. Do not use merely because an item is a carousel, prompt pack or tool list; classify those by their output above.",
    'poster-graphic': "Static visual styles with still-image output: poster design styles, graphic design styles, illustration/art styles, typographic treatment menus, print/risograph/Memphis-style looks. PRECEDENCE: still image/poster/graphic output is here even when AI-generated or prompt-gated; if the same styles are shown as animated scenes, animation-style-menus; UI screens restyled are ui-ux-patterns.",
    'ui-motion': "Implementable interface motion inside a product/app/website UI: loaders and waiting states, micro-interactions, toggles/buttons/cursors, UI transitions, text/number animation specimens for headlines/UI, pull-to-refresh, navigation expansion motion, UI animation libraries/patterns named for prompting. PRECEDENCE: motion behaviour of a UI element is ui-motion even in specimen-grid/menu form; static component/layout/rules without motion behaviour are ui-ux-patterns; animated scenes/stories are animation-style-menus.",
    'ui-ux-patterns': "Static interface design: components, layouts, spacing/hierarchy rules, UX principles, app/screen design, UI style treatments of an app/screen, design resources/tools for app UI, mobile design mistakes/checklists. PRECEDENCE: component/screen-level static design is here even for websites; whole-site/page design is web-design; if motion behaviour of the element is the subject, ui-motion.",
    'video-editing': "Effects applied to source footage or a talking-head/edit: editing styles, VOX/talking-head effects, After Effects effects in an edit, camera moves on a scene, video page transitions, named video effects demoed over footage. PRECEDENCE: needs source footage/a presenter/an edit timeline; generated animated scenes without footage are animation-style-menus; UI element transitions are ui-motion.",
    'web-design': "Whole-site/page design: landing pages, website styles/templates, SaaS site walkthroughs, anti-AI-slop website fixes, hero sections as page design. PRECEDENCE: full page/site is here; a single component, layout rule or UX principle is ui-ux-patterns; animated UI elements are ui-motion; dashboards are dashboard-dataviz.",
}

def valid_subcategory(category: str | None, subcategory: str | None) -> str | None:
    """Subcategory slug if valid for the category, else None.
    Only design-ui-ux entries carry a subcategory."""
    if category == "design-ui-ux" and subcategory in SUBCATEGORIES:
        return subcategory
    return None

def subcategory_problems(category: str | None, subcategory: str | None) -> list[str]:
    """Validation problems for a (category, subcategory) pair; [] = valid.
    A missing subcategory on design-ui-ux is allowed (pre-backfill /
    backward compatibility) but a present one must be a known slug, and
    non-design categories must not carry one."""
    if subcategory is None:
        return []
    if category != "design-ui-ux":
        return [f"subcategory {subcategory!r} set on non-design category {category!r}"]
    if subcategory not in SUBCATEGORIES:
        return [f"unknown subcategory {subcategory!r}"]
    return []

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
        if slug == "design-ui-ux":
            page += ["## Subcategories", "",
                     "| Subcategory | Reels | What belongs here |", "|---|---|---|"]
            for sub, (sub_name, sub_desc) in SUBCATEGORIES.items():
                n = sum(1 for r in entries
                        if valid_subcategory(slug, r.get("subcategory")) == sub)
                page.append(f"| {sub_name} (`{sub}`) | {n} | {sub_desc} |")
            unlabelled = [r for r in entries
                          if not valid_subcategory(slug, r.get("subcategory"))]
            if unlabelled:
                page.append(f"| Unlabelled | {len(unlabelled)} | "
                            "Awaiting subcategory backfill |")
            page.append("")
            for sub, (sub_name, sub_desc) in SUBCATEGORIES.items():
                sub_entries = [r for r in entries
                               if valid_subcategory(slug, r.get("subcategory")) == sub]
                if not sub_entries:
                    continue
                page += [f"## {sub_name} (`{sub}`) — {len(sub_entries)}", "",
                         sub_desc + ".", ""]
                page += [_entry_line(r) for r in sub_entries]
                page.append("")
            if unlabelled:
                page += [f"## Unlabelled — {len(unlabelled)}", ""]
                page += [_entry_line(r) for r in unlabelled]
                page.append("")
        else:
            page += [_entry_line(r) for r in entries]
        (cat_dir / f"{slug}.md").write_text("\n".join(page) + "\n", encoding="utf-8")
    return counts
