"""Frame extraction from AUTHORIZED media bytes only (user upload, or media
the connected account may access). Never bypass access controls.
Sampling: opening, every 3-5s / scene change, closing. Dedupe + JPEG optimize.
"""
from __future__ import annotations
import hashlib, subprocess
from pathlib import Path
from .core import ReelError

def probe_duration(video: Path) -> float:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "csv=p=0", str(video)], capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError as e:
        raise ReelError(f"ffprobe could not read {video}: {r.stderr.strip()[:200]}") from e

def extract_frames(video: str | Path, out_dir: str | Path, *, every_seconds=4.0,
                   max_frames=12, width=720, quality=4) -> list[dict]:
    """Return [{file, timestamp_seconds}] deduped by content hash."""
    video, out_dir = Path(video), Path(out_dir)
    if not video.exists():
        raise ReelError(f"Video file not found: {video}")
    out_dir.mkdir(parents=True, exist_ok=True)
    duration = probe_duration(video)
    stamps = [0.5]
    t = every_seconds
    while t < duration - 0.5 and len(stamps) < max_frames - 1:
        stamps.append(round(t, 2)); t += every_seconds
    if duration > 1:
        stamps.append(round(duration - 0.5, 2))
    frames, seen = [], set()
    for ts in stamps:
        tmp = out_dir / f".tmp-{ts}.jpg"
        r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(ts), "-i", str(video),
                            "-frames:v", "1", "-vf", f"scale={width}:-2", "-q:v", str(quality),
                            str(tmp)], capture_output=True, text=True)
        if r.returncode != 0 or not tmp.exists():
            continue
        h = hashlib.sha256(tmp.read_bytes()).hexdigest()
        if h in seen:  # duplicate frame: drop
            tmp.unlink(); continue
        seen.add(h)
        name = f"frame-{len(frames)+1:03d}.jpg"
        tmp.rename(out_dir / name)
        frames.append({"file": f"frames/{name}", "timestamp_seconds": ts})
    return frames
