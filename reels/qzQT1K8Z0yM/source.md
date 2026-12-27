# Source — Someone Built Claude Code, but for Hacking

- **Reel ID:** `qzQT1K8Z0yM`
- **Original URL:** https://www.youtube.com/watch?v=qzQT1K8Z0yM
- **Creator:** @betterstack
- **Published:** 2026-12-13
- **Duration (seconds):** 372
- **Audio:** _not available_
- **Engagement metrics (at extraction):** {"view_count": 730826, "like_count": 8052, "comment_count": 287}
- **Tags:** decepticon, ai-pentesting, autonomous-agents, claude-code, xbow-benchmark, guardrails, tmux, security
- **Notes:** _not available_
- **Extraction provider:** yt-dlp metadata + auto-captions only (no media downloaded)
- **Transcription provider:** youtube-auto-captions en-orig
- **Processed at:** 2026-12-27T09:51:06+00:00
- **Status:** ANALYZING

## Caption (verbatim)

Summary (not verbatim): Auto-captions (en-orig) available; note errors e.g. 'Expo' for XBOW, 'capture' for captcha. Decepticon scouts, breaks in, gets admin, moves laterally and plants persistence. Install spins up Kali Linux + database/graph; orchestrator writes an objective checklist and delegates to recon/exploit/post-exploit and other specialists, each with fresh context, brief, rules and prior notes. Captcha example: only 8 of 14 chars shown, full answer encrypted in cookie; differing 'invalid padding' error enables a padding-oracle attack to recover it. Interactive tools are driven via persistent tmux sessions. 300+ skill markdown files are loaded on demand (short descriptions first), model-agnostic across Anthropic/OpenAI/Gemini/local. Benchmark caveats: vulnerability hints given, prompts/skills tuned over rounds on failures, XBOW now calls its set outdated/saturated (~100% industry standard). Guardrails: scope is user-typed targets, command checker removed, sandbox network rules remain, ask-before-passwords/destruction off by default; Shadowserver reportedly spots it in the wild and founder warned of misuse in Dec. Stealable ideas: fresh-context sub-agents with one job, keep interactive tools on an open line, treat external input as untrusted.
