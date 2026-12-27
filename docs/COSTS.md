# Cost breakdown (checked 27 Dec 2026; free tiers change — recheck before budgeting)

| Component | Default choice | Cost |
|---|---|---|
| Extraction | Muse Instagram connector (stored transcript/on-screen text) | $0 marginal |
| Extraction (optional) | Apify Instagram Scraper | Free plan: $5/mo prepaid credit, no card; actor $2.70/1,000 results on Free tier ≈ 1,850 results/mo; Starter $19/mo ($2.30/1k). Sources: use-apify.com, apifyscout.com (verified Dec 2026) |
| Transcription | Stored transcript; else local faster-whisper | $0 (local CPU; model download once) |
| Frames | Local ffmpeg | $0 |
| Storage | GitHub private repo, text + capped frames (~0.1–1.5 MB/Reel) | $0 within GitHub limits (files <100 MiB; repo ideally <1 GB, <5 GB recommended) |
| Git LFS (only if storing video) | Avoid by default | 10 GiB storage + 10 GiB bandwidth included Free/Pro; overage ~$0.07/GiB-mo stored |
| GitHub Actions (optional validation) | ~1 min/Reel | Free private-repo allowance ≈ $12/mo pool ≈ 2,000 Linux minutes (since Oct 2026 pricing); effectively $0 at this scale. Set a $0 budget cap |
| Analysis | Muse in-chat | Included in Muse usage |

Expected running cost at personal scale (tens of Reels/month): **$0**.
Providers are configurable (`pipeline/providers.py`) so Apify/Gemini/Whisper
can be swapped without changing the core pipeline.
