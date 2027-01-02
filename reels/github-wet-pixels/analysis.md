# Analysis — Wet Pixels: pixel art with dynamic lighting, AI skill and Python toolkit

## A. Executive Summary
Wet Pixels (DeadInternetStudios) is an AI agent skill plus Python toolkit for pixel art with dynamic lighting: real 2D pixel art whose pixels act as smart objects in a game engine, with real-time 3D lighting, weather and time of day in Godot. Drawing, animation and sprite-sheet export work without Godot; the live lighting/weather renderer uses Godot 4.8 stable. MIT licensed, version 0.3.0 alpha.1 per README. Provenance: Tushar previously referenced this repo on 2027-01-02 for the Reel Library Dashboard's shiny/wet finish; its lighting technique (normal-mapped sprites, moving lamps, specular highlights, wet reflections) was translated to CSS then, no code copied. This entry records the repo itself.

## B. Key Takeaways
- Core idea: pixels keep links to their original layers, so a fix traces back to the drawing and lighting/shadows/reflections update around it.
- Agent-first distribution: point Claude Code (/pixel) or Codex ($pixel) at the repo; the LLM calls the same local Python/CLI tools a human can.
- Problems targeted: inconsistent art/palettes/pixel sizes, flat lighting, sliding feet, jittery animation, flickering outlines, broken parallax, static shadows, rain through roofs.
- Every solved scene problem becomes a reusable tool for the next scene (e.g. hand socket for lantern/sword/rod).

## C. Content Structure
- Hero demos: Last Train (moving lamp, puddle reflections, snow tracks), Tidekeeper (Sprite Fusion VFX adapted: 25 effects into 43 styles), Light at three sizes (16/32/64px under moving lamps).
- Agent skill install, then Try it: Python 3.10+ and Pillow 10+, export PNG/JSON/WebP.
- Workflow: import (ZIP/Aseprite) → edit (hands, feet, pivots) → inspect (trace pixel to layer) → export sheets + frame data.

## D. Technical Breakdown
- Python package with pixel CLI: doctor health check, import/proof/export, catalog/plan/stage for own art packs, vfx catalog, live/stage for Godot scenes and offline Chrome HTML export.
- Normal mapping + dynamic lamps: direct light, bounced light, puddle reflections as separate views; weather/time controls (noon/midnight, snow, rain).
- Frame data JSON carries frame positions, durations and pivots; editable layers retained.

## E. Fact Verification
- Stars 5,665 / forks 287 / open issues 4 / created 2026-12-30 / updated 2027-01-02 as returned by GitHub search at extraction; point-in-time.
- Demo claims (reflections, tracks, 43 VFX styles, model recommendations Astra 6.3 / Opus 5.6 / Sonnet 5.6) are README claims, **unverified** here; no code was run in this ingest.
- Licence: MIT per README badge/link (LICENSE file not separately read in this ingest).
- Alpha status (0.3.0 alpha.1) signals immaturity despite rapid star growth.

## F. Implementation Opportunities
- Dashboard shine already borrowed its lighting model; future retro UI work can reference lamp/specular/wet-reflection vocabulary from this entry.
- Agent-skill packaging (skill + local tools + health check) is a reference pattern for Tushar's AI agent workflows.
- Sprite/lighting pipeline is relevant to Cradlekin-style animated production if a pixel-art direction is ever chosen.
