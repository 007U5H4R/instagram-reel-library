# PATTERN-ANIM-003 — Audio as the Finishing Layer

Motion/video work is finished by a designed audio pass: SFX/music, voiceover timing and sound-last sequencing make generated motion feel professional.

- **Maturity:** strong · **Review state:** published · **Confidence:** 62 · **Evidence:** inferred (core-evidenced)
- **Recurrence:** 17 reels / 17 creators / 17 source clusters · **Core reels:** 6 across 6 source clusters · **Dominant share:** 0.76
- **Discovery:** co-occurrence-discovery-reviewed: 4 techniques, 17 reels / 17 creators / 17 source clusters, 6 core reels, dominant share 0.76.

## Proof — shared mechanism

- **Sound Design for Motion Graphics** (TECH-ANIM-007): Add designed SFX/music so motion graphics feel finished; tooling to source licensed sounds. (trigger: edit stage → audible motion feedback)
- **Voiceover-Synced Animation** (TECH-ANIM-004): Animation timed to narration via transcript/SRT timestamps. (trigger: narration track → synced explainer video)
- **Storyboard-First Video Production** (TECH-ANIM-005): Approve a numbered storyboard/scene plan before building, then add sound last. (trigger: production start → controlled video build)
- **Faceless Documentary/Explainer Pipelines** (TECH-MK-006): End-to-end pipeline: research, script, voiceover, code visuals, assembly for faceless channels. (trigger: topic input → finished explainer video)

Co-occurrence: 6 core reel(s) evidence ≥2 supporting techniques together: 6_MrVEXM06E, ZxaMmG71g8c, cDb-wPq0Iyk, g9xoKm5DEeU, kEXtgrjOxlM, wRQjaZg6RKk

## Differences

- SFX sweetening vs narration timing vs pipeline assembly
- Sound as polish vs sound as structural clock

## Evidence grouped by core reel (complete in JSON: 27 excerpts across 6 core reels; Markdown may sample per reel)

### Core reel 6_MrVEXM06E

- TECH-ANIM-004 · analysis.md · B-takeaways · inferred · matched `srt`: - Voiceover: generate in ElevenLabs, attach MP3 + prompt; Claude derives SRT word timings and matches visuals to speech; duration then follows audio.
- TECH-ANIM-004 · index.json · metadata · mentioned · matched `voiceover sync`: Explainer Videos With Claude Artifacts: Code-Animated Motion Graphics, Styles and Voiceover Sync.
- TECH-ANIM-005 · analysis.md · B-takeaways · inferred · matched `storyboard`: - Style library (8 styles) with preview + customisable prompt + optional storyboard approval before rendering.
- TECH-ANIM-007 · transcript.md · transcript · mentioned · matched `sound effects`: The music and sound effects are generated in code as well.
- TECH-MK-006 · transcript.md · transcript · mentioned · matched `explainer video`: I've spent the last few weeks creating motion graphics and explainer videos with Claude.

### Core reel ZxaMmG71g8c

- TECH-ANIM-004 · analysis.md · B-takeaways · inferred · matched `srt`: - Voiceover sync via SRT timestamps (line- or word-level) rather than manual keyframing.
- TECH-ANIM-004 · analysis.md · B-takeaways · inferred · matched `voiceover sync`: - Voiceover sync via SRT timestamps (line- or word-level) rather than manual keyframing.
- TECH-ANIM-004 · index.json · metadata · inferred · matched `voiceover-synced`: Futurepedia (471s) explains Claude 3D animation via Three.js — describing a lit 3D world rather than painting 2D frames — then demos a one-prompt explainer, a free 37-style copy-paste Style Atlas with built-in sound effects, and a voiceover-synced variant using an SRT transcript.
- TECH-ANIM-007 · analysis.md · A · mentioned · matched `sfx`: Three.js turns Claude into a scene-describing 3D animator; reusable style prompts (with code + SFX embedded) and transcript-driven timing make explainer production repeatable and brand-consistent.
- TECH-ANIM-007 · transcript.md · transcript · mentioned · matched `sound design`: And these also include a whole JavaScript-based sound effects library so it can do all the sound design natively as well.
- TECH-ANIM-007 · transcript.md · transcript · mentioned · matched `sound effects`: This one didn't have sound effects, but you can ask it to create them and it will.

### Core reel cDb-wPq0Iyk

- TECH-ANIM-005 · analysis.md · A · mentioned · matched `storyboard`: A production system, not a prompt trick: asset folder + skill, storyboard approval gate, transform-don't-dissolve direction, sound-last, duration-fitted voice/music via connectors, and Blender-via-Claude for real 3D lighting.
- TECH-ANIM-005 · transcript.md · transcript · mentioned · matched `numbered storyboard`: Before you go and animate anything, you need to ask Claude to create a numbered storyboard that basically breaks out the sequence
- TECH-ANIM-007 · analysis.md · B-takeaways · inferred · matched `sfx`: - Sound design last; SFX library quality is a differentiator worth budgeting for.
- TECH-ANIM-007 · analysis.md · B-takeaways · inferred · matched `sound design`: - Sound design last; SFX library quality is a differentiator worth budgeting for.
- TECH-ANIM-007 · transcript.md · transcript · mentioned · matched `sound effects`: sound effects that you've downloaded to actually go and create the sound design for your videos.

### Core reel g9xoKm5DEeU

- TECH-ANIM-004 · index.json · metadata · inferred · matched `word-level transcript`: A ~21-minute tutorial deconstructs the premium minimal 'Arthur Brooks' talking-head style into 10 principles, shows how to train Claude on it using 20 reference videos plus a Figma breakdown board (~130 screenshots, 225 extracted animations), then plans and builds an edit of an A
- TECH-ANIM-005 · index.json · metadata · inferred · matched `scene plan`: A ~21-minute tutorial deconstructs the premium minimal 'Arthur Brooks' talking-head style into 10 principles, shows how to train Claude on it using 20 reference videos plus a Figma breakdown board (~130 screenshots, 225 extracted animations), then plans and builds an edit of an A
- TECH-ANIM-007 · analysis.md · C · mentioned · matched `sound design`: Promise/setup -> 10 principles -> why editors must understand the style -> course promotion -> training workflow (20 videos, Figma, Claude skill) -> plan the clip scene-by-scene -> build in Remotion -> revisions -> sound design -> final playthrough -> time/cost -> course promotio

### Core reel kEXtgrjOxlM

- TECH-ANIM-007 · analysis.md · B-takeaways · inferred · matched `sfx`: - Assembly, BGM/SFX and thumbnail remain manual, separate steps.
- TECH-MK-006 · analysis.md · other · inferred · matched `master prompt`: The workflow chains ChatGPT (story), ElevenLabs (voice) and Gemini Task Mode (code-rendered 2D animation synced to audio) using two master prompts and reference videos, producing a long mythology video segment by segment.
- TECH-MK-006 · index.json · metadata · mentioned · matched `faceless`: Gemini Task Mode 2D animation mythology videos master prompt ElevenLabs faceless YouTube Python rendering Hindi voiceover

### Core reel wRQjaZg6RKk

- TECH-ANIM-005 · analysis.md · B-takeaways · inferred · matched `storyboard`: - 66 preset styles as a catalog; plain-English idea in, story/voiceover/storyboard/music/SFX/render out.
- TECH-ANIM-007 · analysis.md · B-takeaways · inferred · matched `sfx`: - 66 preset styles as a catalog; plain-English idea in, story/voiceover/storyboard/music/SFX/render out.
- TECH-ANIM-007 · transcript.md · transcript · inferred · matched `sound effects`: sound effects, and finally render the whole thing frame by frame in code.
- TECH-MK-006 · transcript.md · transcript · mentioned · matched `documentary`: teaches your Claude to animate in 66 different art styles like whiteboard explainer, cartoon animations, watercolor documentary, and much more.
- TECH-MK-006 · transcript.md · transcript · mentioned · matched `explainer video`: Here's how you can make these viral animated explainer videos in under 10 minutes with Claude code completely free.

## Source reels

- [1x38WvVdvO8](../../../reels/1x38WvVdvO8/analysis.md)
- [6_MrVEXM06E](../../../reels/6_MrVEXM06E/analysis.md)
- [DfFGLzcon-T](../../../reels/DfFGLzcon-T/analysis.md)
- [DgkCXJVCNOF](../../../reels/DgkCXJVCNOF/analysis.md)
- [Dgve4ZjCj-L](../../../reels/Dgve4ZjCj-L/analysis.md)
- [DhH2XMYCUnW](../../../reels/DhH2XMYCUnW/analysis.md)
- [DhXg4LbQBCe](../../../reels/DhXg4LbQBCe/analysis.md)
- [DhYsjx5P5zY](../../../reels/DhYsjx5P5zY/analysis.md)
- [DhaBjAkBo-L](../../../reels/DhaBjAkBo-L/analysis.md)
- [Duv4RQZVtSo](../../../reels/Duv4RQZVtSo/analysis.md)
- [ZxaMmG71g8c](../../../reels/ZxaMmG71g8c/analysis.md)
- [aq-qxoXvpes](../../../reels/aq-qxoXvpes/analysis.md)
- [cDb-wPq0Iyk](../../../reels/cDb-wPq0Iyk/analysis.md)
- [g9xoKm5DEeU](../../../reels/g9xoKm5DEeU/analysis.md)
- [kEXtgrjOxlM](../../../reels/kEXtgrjOxlM/analysis.md)
- [vbNXhtxBNUc](../../../reels/vbNXhtxBNUc/analysis.md)
- [wRQjaZg6RKk](../../../reels/wRQjaZg6RKk/analysis.md)
