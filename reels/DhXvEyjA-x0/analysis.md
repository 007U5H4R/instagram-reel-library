# AI thinking states: 8 ways to show an AI is working (comment Code)

## A. Executive Summary
UI component showcase, "AI Thinking States: 8 ways to show an AI is working": a vertical list of eight animated patterns for visualising an AI system mid-task — 1 Sub-agents (animated progress bars), 2 Shimmer text (cycling status phrases), 3 Token stream (character-by-character output), 4 Reasoning (Planning → Searching → Checking → Writing step indicator), 5 Tool call (icons wired to actions like Send email, Search docs, Query orders), 6 Image (placeholder → Creating image → Image ready), 7 Progress (file-reading counter 1/40 to 40/40), 8 Voice orb (waveform animation). Branded "AI Builder Components" (builder.atheros.ai on screen); caption offers the link to viewers who comment Code.

## B. Key Takeaways
- The taxonomy maps one-to-one onto real agent states: parallel work, generic waiting, streaming output, reasoning phases, tool use, media generation, bulk progress, voice input — each gets a distinct visual treatment instead of one generic spinner.
- Perceived speed is the explicit pitch: on-screen line "Streaming feels faster than waiting" — token streaming and shimmer phrases make latency feel shorter without changing it.
- Progress is made concrete with counts and filenames (Reading schema.sql 10/40), turning opaque waiting into legible work.
- Distribution runs through a comment-word gate; the component link/code is the gated asset and was not returned.

## C. Content Structure
Single static showcase page, eight numbered components stacked vertically, each animating in place while a cursor highlights them in sequence (per stored narrative). No spoken narration; licensed music underneath (Dean Martin, "Let It Snow", as returned). Caption summarised in source.md.

## D. Technical Breakdown
- Sub-agents: multiple concurrent progress bars, one per parallel worker.
- Shimmer text: gradient shimmer over rotating gerund phrases (Connecting ideas / Writing answer / Thinking).
- Token stream: incremental text reveal simulating streamed model output.
- Reasoning: discrete phase stepper with four labelled states.
- Tool call: node/icon graph from agent to named external actions.
- Image: skeleton placeholder with status label swap on completion.
- Progress: determinate bar plus item counter and current filename.
- Voice orb: animated waveform/orb for voice interaction state.

## E. Fact Verification
- "8 ways" is internally consistent: on-screen list enumerates exactly eight named components.
- Component behaviour is as described in stored narrative/on-screen text; no code was returned, so implementation quality, framework and reusability are unverified — gated behind commenting Code, not reconstructed.
- builder.atheros.ai is shown on screen; the site was not fetched and its contents are not verified here.
- Metrics at extraction (88 likes, 21,438 plays, 8 comments) are point-in-time; duration not returned and licensed track length is not recorded as Reel duration.
- No stored transcript returned; nothing spoken is recorded in transcript.md.

## F. Implementation Opportunities
- Reel Library dashboard: thinking-state patterns for ingest/refresh waiting states — reasoning stepper for extract → categorise → commit → intelligence, file-progress counter during batch ingests.
- AI agent workflows / Partner Desk PWA: sub-agent progress bars and tool-call icon graph as the standard pattern for showing parallel agents and MCP calls working.
- PM workflows: use the eight-state taxonomy as a checklist when speccing AI features — every latency state needs a named visual treatment, not a spinner.
- Portfolio/Cradlekin: shimmer-text and token-stream treatments for AI-assistant surfaces (Tushky assistant, content generation waits).
