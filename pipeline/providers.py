"""Pluggable extraction / transcription providers.

Primary in Muse: instagram-cli post --url + media-understanding (stored
transcript / on_screen_text), hatch-zeitgeist --raw fallback. Those run in the
agent layer (see SKILL.md) and hand this package a JSON payload; this module
defines the interfaces + optional external providers.

Rules: public/accessible content only. Never bypass authentication,
private-account restrictions or rate limits. HTTP 429 = stop, do not retry.
No API key is required for the default Muse route.
"""
from __future__ import annotations
import json, os, urllib.request
from pathlib import Path
from .core import ReelError, retry

class ExtractionProvider:
    name = "base"
    def extract(self, url: str) -> dict:
        raise NotImplementedError

class PayloadProvider(ExtractionProvider):
    """Payload already extracted by the Muse layer (instagram-cli /
    media-understanding / hatch-zeitgeist) and saved as JSON."""
    name = "muse-instagram-connector"
    def __init__(self, payload_path: str | Path):
        self.payload_path = Path(payload_path)
    def extract(self, url: str) -> dict:
        if not self.payload_path.exists():
            raise ReelError(f"Extraction payload not found: {self.payload_path}")
        return json.loads(self.payload_path.read_text(encoding="utf-8"))

class ApifyProvider(ExtractionProvider):
    """Optional. Requires APIFY_TOKEN env var (never commit it).
    Actor configurable via APIFY_INSTAGRAM_ACTOR. Not required by default."""
    name = "apify"
    def extract(self, url: str) -> dict:
        token = os.environ.get("APIFY_TOKEN")
        if not token:
            raise ReelError("APIFY_TOKEN not set. Apify is optional; use the Muse "
                            "Instagram connector route or set the env var (see docs/SETUP.md).")
        actor = os.environ.get("APIFY_INSTAGRAM_ACTOR", "apify~instagram-reel-scraper")
        req = urllib.request.Request(
            f"https://api.apify.com/v2/acts/{actor}/run-sync-get-dataset-items",
            data=json.dumps({"directUrls": [url]}).encode(),
            headers={"Content-Type": "application/json", "Authorization": f"Bearer {token}"})
        def call():
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.loads(r.read())
        items = retry(call, attempts=3)
        if not items:
            raise ReelError("Apify returned no items (private, deleted, or inaccessible Reel?).")
        return {"provider": self.name, "raw": items[0]}

class TranscriptionProvider:
    name = "base"
    def transcribe(self, audio_path: str | Path) -> list[dict]:
        """Return [{start, end, speaker, text, uncertain}] with timestamps."""
        raise NotImplementedError

class StoredTranscriptProvider(TranscriptionProvider):
    """Preferred: Instagram's stored transcript from media-understanding."""
    name = "instagram-stored-transcript"

class WhisperProvider(TranscriptionProvider):
    """Local Whisper for user-authorized audio bytes only.
    English/Hindi/mixed: language auto-detect. Install: pip install faster-whisper
    (model via WHISPER_MODEL, default 'small'; CPU int8)."""
    name = "local-whisper"
    def transcribe(self, audio_path):
        try:
            from faster_whisper import WhisperModel
        except ImportError as e:
            raise ReelError("faster-whisper not installed: pip install faster-whisper "
                            "(see docs/SETUP.md), or use the stored-transcript route.") from e
        model = WhisperModel(os.environ.get("WHISPER_MODEL", "small"), device="cpu", compute_type="int8")
        segments, info = model.transcribe(str(audio_path), language=None, vad_filter=True,
                                          word_timestamps=False)
        out = []
        for s in segments:
            out.append({"start": round(s.start, 2), "end": round(s.end, 2),
                        "speaker": "Speaker 1", "text": s.text.strip(),
                        "uncertain": getattr(s, "avg_logprob", 0) < -1.0,
                        "language": info.language})
        return out

def get_extraction_provider(name: str, payload_path=None) -> ExtractionProvider:
    if name in ("muse", "payload"):
        if not payload_path:
            raise ReelError("--payload <extraction.json> is required for the Muse provider route")
        return PayloadProvider(payload_path)
    if name == "apify":
        return ApifyProvider()
    raise ReelError(f"Unknown extraction provider {name!r} (muse|apify)")

def format_transcript(segments: list[dict], *, provider: str, language: str | None = None) -> str:
    """transcript.md body. Uncertain spans are marked, never invented."""
    if not segments:
        return ("_No speech detected / no stored transcript available for this Reel. "
                "See visual_analysis.md for on-screen content._\n")
    lines = [f"<!-- provider: {provider}" + (f"; language: {language}" if language else "") + " -->", ""]
    for s in segments:
        def ts(x):
            x = float(x); return f"{int(x//60):02d}:{int(x%60):02d}"
        mark = " [uncertain]" if s.get("uncertain") else ""
        lines += [f"{ts(s['start'])}–{ts(s['end'])} | {s.get('speaker','Speaker 1')}{mark}",
                  s["text"].strip(), ""]
    return "\n".join(lines)
