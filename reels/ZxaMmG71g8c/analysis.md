# Claude Makes 3D Animations Easy Now

## A. Summary
Three.js turns Claude into a scene-describing 3D animator; reusable style prompts (with code + SFX embedded) and transcript-driven timing make explainer production repeatable and brand-consistent.

## B. Key Takeaways
- Specify aesthetics or get generic output: style is a prompt asset — build/buy a style library, then templatise topics into it.
- Embedding full style code in the prompt trades prompt length for token savings and consistency across a series.
- Voiceover sync via SRT timestamps (line- or word-level) rather than manual keyframing.
- Iterate a style once, then freeze it as a skill for reuse.
- All-code output = cheap edits to scene, errors, colours, recurring characters.

## C. Structure / Flow
0:00 intro/Atlas tease → 0:28 how Three.js differs from 2D frame painting → 2:07 one-prompt data-centre explainer → 3:05 free 37-style Atlas → 3:53 low-poly volcano from a style → 5:19 voiceover/SRT workflow + paper pop-up result → 7:02 close.

## D. Technical Details
- Three.js (free JS 3D library); Claude high-effort generation ~12 min for demo; Atlas prompts include JS sound-effects library.
- Google AI Studio TTS + Claude-generated SRT for sync; model names as captioned ('Fable', 'Gemini 3.8 Flash TTS') — treat as unverified labels.

## E. Fact Verification
- Unverified: Model names/versions as auto-captioned, Atlas size/quality/freeness, generation time and 'syncs perfectly' claim — unverified; Atlas is the creator's lead magnet (description links).

## F. Implementation Opportunities
- Cradlekin: paper pop-up / low-poly explainer styles for baby-care tips with voiceover sync; freeze Cradlekin look as a reusable style skill with character lock.
- Enterprise AI PM: 15s Three.js explainers for agent/architecture concepts in stakeholder decks; style-atlas pattern for a team prompt library.
- Partner Desk: consistent-style product explainers from one template across features.
