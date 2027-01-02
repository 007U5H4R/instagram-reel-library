"""LINKS.md catalogue: every original source URL, grouped by category.

Generated deterministically from index.json — never edit LINKS.md by hand.
Regenerated automatically on ingest (and by `python -m pipeline.cli links
--root .`), so it rides in the same package commit as index.json and the
category pages. No dates or counts that drift: identical index.json always
produces byte-identical LINKS.md.
"""
from __future__ import annotations
import json
from pathlib import Path
from .categories import CATEGORIES, SUBCATEGORIES, valid_category, valid_subcategory

def escape_markdown_text(text: str) -> str:
    """Escape characters that would break a Markdown link label / list line."""
    text = " ".join(str(text or "").split())  # collapse newlines/whitespace
    for ch in ("\\", "[", "]", "`"):
        text = text.replace(ch, "\\" + ch)
    return text

def _entry_line(r: dict) -> str:
    title = escape_markdown_text(r.get("title") or r["reel_id"])
    url = (r.get("source_url") or "").strip()
    creator = (r.get("creator_username") or "").strip().lstrip("@")
    creator_part = (f"@{escape_markdown_text(creator)}" if creator
                    else "creator unknown (needs review)")
    path = r.get("path") or f"reels/{r['reel_id']}/"
    return f"- [{title}]({url}) — {creator_part} · [Package]({path})"

def render_links(reels: list[dict]) -> str:
    """Render LINKS.md content from index entries (index order preserved)."""
    grouped: dict[str, list[dict]] = {slug: [] for slug in CATEGORIES}
    for r in reels:
        grouped[valid_category(r.get("category"))].append(r)
    lines = [
        "# Reel Library — every original link",
        "",
        f"{len(reels)} entries. Generated from `index.json` — do not edit by "
        "hand; it is regenerated on every ingest "
        "(`python -m pipeline.cli links --root .`).",
        "",
        "Tap a title to open the original Reel/Short/post. “Package” opens "
        "the extracted knowledge package in this repo.",
        "",
    ]
    for slug, (name, _desc, _kw) in CATEGORIES.items():
        entries = grouped[slug]
        lines += [f"## {name} (`{slug}`) ({len(entries)})", ""]
        if not entries:
            lines.append("_No entries yet._")
        elif slug == "design-ui-ux":
            for sub, (sub_name, _sub_desc) in SUBCATEGORIES.items():
                sub_entries = [r for r in entries
                               if valid_subcategory(slug, r.get("subcategory")) == sub]
                if not sub_entries:
                    continue
                lines += [f"### {sub_name} (`{sub}`) ({len(sub_entries)})", ""]
                lines += [_entry_line(r) for r in sub_entries]
                lines.append("")
            unlabelled = [r for r in entries
                          if not valid_subcategory(slug, r.get("subcategory"))]
            if unlabelled:
                lines += [f"### Unlabelled ({len(unlabelled)})", ""]
                lines += [_entry_line(r) for r in unlabelled]
                lines.append("")
        else:
            lines += [_entry_line(r) for r in entries]
        lines.append("")
    return "\n".join(lines).rstrip("\n") + "\n"

def regenerate_links(root: Path) -> int:
    """Rewrite <root>/LINKS.md from <root>/index.json. Returns entry count."""
    idx = json.loads((root / "index.json").read_text(encoding="utf-8"))
    reels = idx.get("reels", [])
    (root / "LINKS.md").write_text(render_links(reels), encoding="utf-8")
    return len(reels)
