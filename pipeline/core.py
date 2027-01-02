"""Core: URL validation, statuses, retry, index, validation, package writing."""
from __future__ import annotations
import json, re, time
from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from enum import Enum
from pathlib import Path
from urllib.parse import urlparse

REEL_RE = re.compile(r"^/(?:reel|reels|p)/([A-Za-z0-9_-]{5,30})/?$")

class Status(str, Enum):
    PENDING="PENDING"; EXTRACTING="EXTRACTING"; TRANSCRIBING="TRANSCRIBING"
    ANALYZING="ANALYZING"; COMMITTING="COMMITTING"; COMPLETED="COMPLETED"; FAILED="FAILED"

class ReelError(Exception):
    """Clear, user-facing pipeline error."""

def utcnow() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")

def parse_reel_url(url: str) -> str:
    """Validate an Instagram Reel/post URL and return its shortcode ID."""
    if not url or not isinstance(url, str):
        raise ReelError("Empty URL: paste an Instagram Reel URL, e.g. https://www.instagram.com/reel/<id>/")
    p = urlparse(url.strip())
    if p.scheme not in ("http", "https") or p.netloc.lower() not in ("instagram.com", "www.instagram.com", "m.instagram.com"):
        raise ReelError(f"Not an Instagram URL: {url!r}. Only instagram.com Reel URLs are supported.")
    m = REEL_RE.match(p.path)
    if not m:
        raise ReelError(f"Could not extract a Reel ID from {url!r}. Expected https://www.instagram.com/reel/<id>/")
    return m.group(1)

def canonical_url(reel_id: str) -> str:
    return f"https://www.instagram.com/reel/{reel_id}/"

def retry(fn, *, attempts=3, base_delay=1.0, retryable=(TimeoutError, ConnectionError), sleep=time.sleep):
    """Exponential backoff. Rate-limit (429) errors must NOT be retried by callers:
    raise ReelError for those before reaching here."""
    last = None
    for i in range(attempts):
        try:
            return fn()
        except retryable as e:  # transient only
            last = e
            if i < attempts - 1:
                sleep(base_delay * (2 ** i))
    raise ReelError(f"Failed after {attempts} attempts: {last}")

@dataclass
class ReelPackage:
    reel_id: str
    source_url: str
    title: str = ""
    category: str = "other"  # one primary category, see pipeline/categories.py
    subcategory: str | None = None  # design-ui-ux only; null otherwise
    summary: str = ""  # one-line summary for category pages
    tags: list = field(default_factory=list)
    notes: str = ""
    creator_username: str | None = None
    caption: str | None = None
    published_at: str | None = None
    duration_seconds: float | None = None
    audio_info: dict | None = None
    metrics: dict = field(default_factory=dict)
    thumbnail: str | None = None  # repo-relative path or None; never a signed URL
    extraction_provider: str = "unknown"
    transcription_provider: str = "none"
    status: str = Status.PENDING.value
    processed_at: str = field(default_factory=utcnow)
    provenance: dict = field(default_factory=dict)

    def metadata(self) -> dict:
        d = asdict(self)
        d["schema_version"] = 1
        return d

# ---------- index ----------
def load_index(root: Path) -> dict:
    f = root / "index.json"
    if f.exists():
        return json.loads(f.read_text(encoding="utf-8"))
    return {"schema_version": 1, "updated_at": None, "reels": []}

def index_entry(pkg: ReelPackage) -> dict:
    return {
        "reel_id": pkg.reel_id, "title": pkg.title or pkg.reel_id,
        "creator_username": pkg.creator_username, "source_url": pkg.source_url,
        "published_at": pkg.published_at, "processed_at": pkg.processed_at,
        "category": pkg.category, "subcategory": pkg.subcategory,
        "summary": pkg.summary,
        "tags": pkg.tags, "status": pkg.status,
        "path": f"reels/{pkg.reel_id}/",
        "files": ["source.md", "metadata.json", "transcript.md",
                  "visual_analysis.md", "analysis.md", "timestamps.json"],
    }

def upsert_index(root: Path, pkg: ReelPackage, *, allow_overwrite=False) -> dict:
    idx = load_index(root)
    existing = [r for r in idx["reels"] if r["reel_id"] == pkg.reel_id]
    if existing and not allow_overwrite:
        raise ReelError(
            f"Duplicate Reel {pkg.reel_id}: already in index at reels/{pkg.reel_id}/. "
            "Refusing to overwrite without explicit authorization (--force).")
    idx["reels"] = [r for r in idx["reels"] if r["reel_id"] != pkg.reel_id]
    idx["reels"].append(index_entry(pkg))
    idx["reels"].sort(key=lambda r: r["processed_at"], reverse=True)  # newest first: "latest reel"
    idx["updated_at"] = utcnow()
    (root / "index.json").write_text(json.dumps(idx, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return idx

def is_duplicate(root: Path, reel_id: str) -> bool:
    return (root / "reels" / reel_id / "metadata.json").exists() or any(
        r["reel_id"] == reel_id for r in load_index(root)["reels"])

# ---------- validation ----------
REQUIRED = ["source.md", "metadata.json", "transcript.md", "visual_analysis.md", "analysis.md", "timestamps.json"]
SECRET_RE = re.compile(r"(?i)(api[_-]?key|secret|token|password)\s*[:=]\s*['\"][^'\"]{8,}")

def validate_package(root: Path, reel_id: str) -> list[str]:
    """Return list of problems; empty means valid."""
    problems, d = [], root / "reels" / reel_id
    for name in REQUIRED:
        f = d / name
        if not f.exists():
            problems.append(f"missing {name}")
        elif f.stat().st_size == 0:
            problems.append(f"empty {name}")
    if not problems:
        try:
            meta = json.loads((d / "metadata.json").read_text(encoding="utf-8"))
            if meta.get("reel_id") != reel_id:
                problems.append("metadata.json reel_id mismatch")
            json.loads((d / "timestamps.json").read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            problems.append(f"invalid JSON: {e}")
        # transcript must have content or an explicit no-speech/unavailable marker
        t = (d / "transcript.md").read_text(encoding="utf-8")
        if len(t.strip()) < 40:
            problems.append("transcript.md too short / effectively empty")
        # image references must resolve
        for md in ("visual_analysis.md", "source.md"):
            for ref in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", (d / md).read_text(encoding="utf-8")):
                if ref.startswith("http"):
                    problems.append(f"{md}: external image ref not allowed (signed URLs expire): {ref[:60]}")
                elif not (d / ref).exists():
                    problems.append(f"{md}: unresolved image reference {ref}")
        # no secrets, no large binaries
        for f in d.rglob("*"):
            if f.is_file():
                if f.suffix.lower() in (".mp4", ".mov", ".webm") :
                    problems.append(f"video binary must not be committed: {f.name} (use Git LFS/external storage)")
                if f.suffix.lower() in (".md", ".json") and SECRET_RE.search(f.read_text(encoding="utf-8", errors="ignore")):
                    problems.append(f"possible secret in {f.name}")
    return problems
