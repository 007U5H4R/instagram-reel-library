"""CLI: python -m pipeline.cli <command>

  validate-url <url>
  ingest <url> --root <library> --payload extraction.json [--title T] [--tags a,b]
               [--notes N] [--analysis analysis.md] [--video authorized.mp4] [--force]
  validate <reel_id> --root <library>
  check-duplicate <url> --root <library>
  links --root <library>   # regenerate LINKS.md from index.json

Extraction payload JSON (from Muse instagram-cli/media-understanding/
hatch-zeitgeist, or Apify adapter): {creator_username, caption, published_at,
duration_seconds, audio_info, metrics, transcript_segments:[{start,end,speaker,
text,uncertain}], transcript_language, on_screen_text, visual_observations:
[{timestamp, observation}], provider}
GitHub commit is done by the Muse layer (github push-files) per SKILL.md;
this CLI never handles credentials.
"""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
from .core import ReelError, ReelPackage, Status, parse_reel_url, canonical_url, is_duplicate, validate_package
from .package import write_package
from .frames import extract_frames
from .categories import (classify, valid_category, regenerate_category_pages,
                         CATEGORIES, subcategory_problems)
from .links import regenerate_links

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="reel-pipeline")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("validate-url"); p.add_argument("url")
    p = sub.add_parser("check-duplicate"); p.add_argument("url"); p.add_argument("--root", default=".")
    p = sub.add_parser("validate"); p.add_argument("reel_id"); p.add_argument("--root", default=".")
    p = sub.add_parser("ingest"); p.add_argument("url"); p.add_argument("--root", default=".")
    p.add_argument("--payload", required=True); p.add_argument("--title", default="")
    p.add_argument("--tags", default=""); p.add_argument("--notes", default="")
    p.add_argument("--analysis"); p.add_argument("--video"); p.add_argument("--force", action="store_true")
    p.add_argument("--category", default=""); p.add_argument("--summary", default="")
    p.add_argument("--subcategory", default="")
    p = sub.add_parser("recategorise"); p.add_argument("--root", default=".")
    p = sub.add_parser("links"); p.add_argument("--root", default=".")
    p = sub.add_parser("backfill-index"); p.add_argument("--root", default=".")
    a = ap.parse_args(argv)
    try:
        if a.cmd == "validate-url":
            rid = parse_reel_url(a.url); print(json.dumps({"reel_id": rid, "canonical_url": canonical_url(rid)}))
        elif a.cmd == "check-duplicate":
            rid = parse_reel_url(a.url)
            print(json.dumps({"reel_id": rid, "duplicate": is_duplicate(Path(a.root), rid)}))
        elif a.cmd == "validate":
            problems = validate_package(Path(a.root), a.reel_id)
            from .core import load_index as _load_index
            for _r in _load_index(Path(a.root))["reels"]:
                if _r["reel_id"] == a.reel_id:
                    problems += subcategory_problems(_r.get("category"),
                                                     _r.get("subcategory"))
            print(json.dumps({"reel_id": a.reel_id, "valid": not problems, "problems": problems}))
            return 0 if not problems else 1
        elif a.cmd == "recategorise":
            root = Path(a.root)
            from .core import load_index
            idx = load_index(root)
            for r in idx["reels"]:
                analysis = root / r.get("path", f"reels/{r['reel_id']}/") / "analysis.md"
                text = analysis.read_text(encoding="utf-8") if analysis.exists() else ""
                if not r.get("category") or r["category"] not in CATEGORIES:
                    r["category"] = classify(r.get("title", ""), r.get("tags"), text)
                r.setdefault("summary", "")
            (root / "index.json").write_text(json.dumps(idx, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            counts = regenerate_category_pages(root)
            print(json.dumps({"category_counts": counts, "links_entries": regenerate_links(root)}))
        elif a.cmd == "backfill-index":
            from .core import backfill_index
            import collections
            idx = backfill_index(Path(a.root))
            reels = idx["reels"]
            print(json.dumps({
                "entries": len(reels),
                "platform": dict(collections.Counter(r.get("platform") for r in reels)),
                "engagement_known": {k: sum(1 for r in reels if (r.get("engagement") or {}).get(k) is not None)
                                      for k in ("likes", "views", "comments")},
            }))
        elif a.cmd == "links":
            print(json.dumps({"links_entries": regenerate_links(Path(a.root))}))
        elif a.cmd == "ingest":
            rid = parse_reel_url(a.url); root = Path(a.root)
            if is_duplicate(root, rid) and not a.force:
                raise ReelError(f"Duplicate Reel {rid}: already in library. Use --force only with explicit authorization.")
            payload = json.loads(Path(a.payload).read_text(encoding="utf-8"))
            frames = []
            if a.video:  # authorized media bytes only
                frames = extract_frames(a.video, root / "reels" / rid / "frames")
            analysis_text = Path(a.analysis).read_text(encoding="utf-8") if a.analysis else ""
            tags = [t.strip() for t in a.tags.split(",") if t.strip()]
            category = valid_category(a.category) if a.category else classify(
                a.title, tags, analysis_text + " " + str(payload.get("caption") or ""))
            subcategory = a.subcategory or None
            problems = subcategory_problems(category, subcategory)
            if problems:
                raise ReelError("; ".join(problems))
            pkg = ReelPackage(
                reel_id=rid, source_url=canonical_url(rid), title=a.title,
                category=category, subcategory=subcategory, summary=a.summary, tags=tags, notes=a.notes,
                creator_username=payload.get("creator_username"), caption=payload.get("caption"),
                published_at=payload.get("published_at"), duration_seconds=payload.get("duration_seconds"),
                audio_info=payload.get("audio_info"), metrics=payload.get("metrics") or {},
                extraction_provider=payload.get("provider", "muse-instagram-connector"),
                transcription_provider=payload.get("transcription_provider", "instagram-stored-transcript"),
                platform=payload.get("platform"),
                status=Status.ANALYZING.value, provenance=payload.get("provenance") or {})
            d = write_package(root, pkg, transcript_segments=payload.get("transcript_segments"),
                              transcript_language=payload.get("transcript_language"),
                              on_screen_text=payload.get("on_screen_text"),
                              visual_observations=payload.get("visual_observations"),
                              frames=frames or payload.get("frames") or [],
                              analysis_md=analysis_text or None,
                              force=a.force)
            counts = regenerate_category_pages(root)
            links_entries = regenerate_links(root)
            print(json.dumps({"status": Status.COMPLETED.value, "reel_id": rid, "path": str(d), "category": category, "subcategory": subcategory, "category_counts": counts, "links_entries": links_entries}))
        return 0
    except ReelError as e:
        print(json.dumps({"status": Status.FAILED.value, "error": str(e)}), file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
