# Setup, environment variables, deployment

## Default route (no extra accounts/keys)
Muse with Instagram + GitHub connected. Paste a Reel URL in chat; the
`instagram-reel-ingestion` skill extracts via the Instagram connector,
builds the package with this pipeline, commits via GitHub `push_files`,
reads it back, and returns the commit URL + folder path.

## Environment variables (all optional; never commit values)
| Variable | Purpose | Default |
|---|---|---|
| `APIFY_TOKEN` | Optional Apify extraction provider | unset (provider disabled) |
| `APIFY_INSTAGRAM_ACTOR` | Apify actor id (`~` separator) | `apify~instagram-reel-scraper` |
| `WHISPER_MODEL` | Local Whisper model size | `small` |

## Optional providers
- **Apify**: create a free Apify account, copy the API token into your
  secret store as `APIFY_TOKEN`. Only needed if the Muse Instagram route
  cannot access a public Reel. Subject to Instagram's terms; public content
  only.
- **Local Whisper** (transcription of user-authorized audio when no stored
  transcript exists): `pip install faster-whisper` (CPU int8; first run
  downloads the model). Supports English/Hindi/mixed via language
  auto-detection; timestamps + `[uncertain]` marking built in.
- **Gemini/other ASR**: implement `TranscriptionProvider` in
  `pipeline/providers.py`; core pipeline unchanged.
- **Official Meta/Instagram APIs**: only cover accounts/media you own or are
  authorized for (Graph API / oEmbed); they do not provide arbitrary public
  Reel video/transcript access, so they are not the primary route.

## CLI (local/package layer)
```sh
python3 -m pipeline.cli validate-url https://www.instagram.com/reel/DhbFapateJF/
python3 -m pipeline.cli check-duplicate <url> --root .
python3 -m pipeline.cli ingest <url> --root . --payload extraction.json \
    --title "…" --tags ai-agents,mcp --notes "…" [--analysis analysis.md] \
    [--video authorized-upload.mp4] [--force]   # --force = explicit overwrite only
python3 -m pipeline.cli validate <reel_id> --root .
python3 -m unittest discover -s tests
```
Payload schema is documented in `pipeline/cli.py`. `--video` accepts only
media you are authorized to process (your upload / your own content);
frames are sampled every ~4s (max 12, 720px JPEG, deduped).

## Deployment
No server to deploy: ingestion runs in Muse; storage is this GitHub repo.
Optional GitHub Actions validation workflow can run
`python3 -m unittest discover -s tests` + package validation on push.
Original videos are not committed; if retention is required use Git LFS
(`*.mp4 filter=lfs …` in `.gitattributes`) or external object storage and
record the location in `metadata.json` provenance.

## ChatGPT retrieval
Connect ChatGPT's GitHub connector to this private repo, then ask e.g.
"Read the latest Instagram Reel I uploaded" — README.md contains the
retrieval instructions ChatGPT follows (index.json first).
