# Architecture — Instagram Reel Intelligence Pipeline

```
Tushar pastes Reel URL (+ optional title/tags/notes) into Muse
        │
        ▼
[Skill: instagram-reel-ingestion]  validate URL, extract Reel ID,
        │                          duplicate check against index.json (GitHub)
        ▼
EXTRACTING   instagram-cli post --url            (public/accessible only)
             media-understanding                 (stored transcript,
                                                  on_screen_text, narrative)
             hatch-zeitgeist --raw               (fallback: thumbnail/annotations)
             optional: Apify provider            (APIFY_TOKEN, configurable)
             optional: user-uploaded video       (authorized bytes)
        │   HTTP 429 → stop instagram-cli for the task, use fallbacks/report.
        ▼
TRANSCRIBING stored transcript preferred; else local Whisper
             (faster-whisper, EN/HI/mixed auto-detect) on authorized audio.
             Uncertain spans marked [uncertain], never invented.
        ▼
ANALYZING    visual_analysis.md  (what was SHOWN: on-screen text, frames,
             │                     observations — ffmpeg sampling if bytes exist)
             analysis.md         (summary/takeaways/structure/technical/
             │                     fact-verification/opportunities)
             transcript.md       (what was SAID — kept separate, always)
        ▼
COMMITTING   pipeline validation → index.json update → GitHub push_files
             commit "feat: add Instagram Reel {id} to knowledge library"
             → read back from GitHub → return commit URL + folder path
        ▼
COMPLETED    ChatGPT GitHub connector reads index.json → analysis/transcript/
             visual files (see README retrieval instructions)
```

Statuses: `PENDING → EXTRACTING → TRANSCRIBING → ANALYZING → COMMITTING →
COMPLETED`, any stage → `FAILED` with reason. A failed stage resumes from
that stage (payload/package files persist locally; duplicate check prevents
reprocessing a COMPLETED Reel). Transient provider errors retry with
exponential backoff (`pipeline.core.retry`); rate limits (429) are never
retried against Instagram.

Modules: `pipeline/core.py` (URL/status/index/validation/retry),
`pipeline/providers.py` (extraction + transcription provider interfaces),
`pipeline/frames.py` (ffmpeg frame sampling/dedupe), `pipeline/package.py`
(package writer), `pipeline/cli.py` (CLI). The Muse skill is the agent layer
that runs connectors and the GitHub commit; the Python pipeline never
handles credentials.

Security: public/accessible content only; no auth/private/rate-limit bypass;
secrets only in environment variables; validator rejects secret-like strings,
video binaries, external (signed) image references; repo is private; least
privilege via Muse GitHub App repository selection.
