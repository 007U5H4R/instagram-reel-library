"""Write a Reel knowledge package. transcript.md and visual_analysis.md are
kept strictly separate: what was SAID vs what was SHOWN."""
from __future__ import annotations
import json
from pathlib import Path
from .core import ReelPackage, ReelError, Status, is_duplicate, upsert_index, validate_package
from .providers import format_transcript

def _fmt(v, default="_not available_"):
    return str(v) if v not in (None, "", [], {}) else default

def write_package(root: Path, pkg: ReelPackage, *, transcript_segments=None,
                  transcript_language=None, on_screen_text=None,
                  visual_observations=None, frames=None, analysis_md=None,
                  force=False) -> Path:
    root = Path(root)
    if is_duplicate(root, pkg.reel_id) and not force:
        raise ReelError(f"Duplicate Reel {pkg.reel_id}: already exists at reels/{pkg.reel_id}/. "
                        "Refusing to overwrite without explicit authorization (--force).")
    d = root / "reels" / pkg.reel_id
    (d / "frames").mkdir(parents=True, exist_ok=True)
    frames = frames or []

    (d / "source.md").write_text(f"""# Source — {pkg.title or pkg.reel_id}

- **Reel ID:** `{pkg.reel_id}`
- **Original URL:** {pkg.source_url}
- **Creator:** {_fmt('@' + pkg.creator_username if pkg.creator_username else None)}
- **Published:** {_fmt(pkg.published_at)}
- **Duration (seconds):** {_fmt(pkg.duration_seconds)}
- **Audio:** {_fmt(json.dumps(pkg.audio_info) if pkg.audio_info else None)}
- **Engagement metrics (at extraction):** {_fmt(json.dumps(pkg.metrics) if pkg.metrics else None)}
- **Tags:** {_fmt(', '.join(pkg.tags) if pkg.tags else None)}
- **Notes:** {_fmt(pkg.notes)}
- **Extraction provider:** {pkg.extraction_provider}
- **Transcription provider:** {pkg.transcription_provider}
- **Processed at:** {pkg.processed_at}
- **Status:** {pkg.status}

## Caption (verbatim)

{_fmt(pkg.caption, '_No caption returned by the extraction provider._')}
""", encoding="utf-8")

    (d / "metadata.json").write_text(json.dumps(pkg.metadata(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    (d / "transcript.md").write_text(
        f"# Transcript — {pkg.title or pkg.reel_id}\n\n"
        + format_transcript(transcript_segments or [], provider=pkg.transcription_provider,
                            language=transcript_language), encoding="utf-8")

    vis = [f"# Visual Analysis — {pkg.title or pkg.reel_id}", "",
           "_What was shown/demonstrated. Spoken content is in transcript.md (kept separate)._", ""]
    if on_screen_text:
        vis += ["## On-screen text (stored, from media understanding)", "", str(on_screen_text), ""]
    vis += ["## Timestamped visual observations", ""]
    if visual_observations:
        for o in visual_observations:
            vis.append(f"- **{o.get('timestamp', '?')}** — {o['observation']}")
    else:
        vis.append("_No frame-level visual observations were available for this Reel "
                   "(no authorized media bytes/thumbnail could be inspected). "
                   "On-screen text above, if present, is the stored record._")
    if frames:
        vis += ["", "## Frames", ""]
        for f in frames:
            vis += [f"![Frame at {f['timestamp_seconds']}s]({f['file']})",
                    f"_Frame at {f['timestamp_seconds']}s_", ""]
    (d / "visual_analysis.md").write_text("\n".join(vis) + "\n", encoding="utf-8")

    (d / "analysis.md").write_text(analysis_md or default_analysis(pkg), encoding="utf-8")

    timestamps = {
        "reel_id": pkg.reel_id, "duration_seconds": pkg.duration_seconds,
        "transcript_segments": transcript_segments or [],
        "frames": frames,
        "visual_observations": visual_observations or [],
    }
    (d / "timestamps.json").write_text(json.dumps(timestamps, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    pkg.status = Status.COMPLETED.value
    # rewrite metadata/source status after completion
    (d / "metadata.json").write_text(json.dumps(pkg.metadata(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    problems = validate_package(root, pkg.reel_id)
    if problems:
        pkg.status = Status.FAILED.value
        (d / "metadata.json").write_text(json.dumps(pkg.metadata(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        raise ReelError("Package validation failed: " + "; ".join(problems))
    upsert_index(root, pkg, allow_overwrite=force)
    return d

def default_analysis(pkg: ReelPackage) -> str:
    return f"""# Analysis — {pkg.title or pkg.reel_id}

## A. Executive Summary
_Not generated: insufficient extracted content. See transcript.md and visual_analysis.md._

## B. Key Takeaways
- _None recorded._

## C. Content Structure
- Opening hook / problem / explanation / demonstration / conclusion / CTA: _not assessed._

## D. Technical Breakdown
_Not applicable or not assessed._

## E. Fact Verification
- Claims in this Reel are **unverified** unless stated otherwise here.

## F. Implementation Opportunities
_Not assessed._
"""
