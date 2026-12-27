## A. Summary
A long, sponsored, build-in-public tutorial whose real lesson is workflow design: let Claude propose placements and motion, generate a locked base character first, price before generating, batch poses/animations, then apply human design intent in Figma (consistent placement/size, speech bubbles, remove emoji/outline). No frames inspected; visual notes are caption cues only and on-screen text is null.

## B. Key Takeaways
- Mascot as personality layer across onboarding states, not decoration on one screen.
- State map first: welcome, thinking, scale, log set, intensity, celebration — expression + stance per user moment.
- Base-character lock, then poses, then animation; test one loop before batching (~30 min batch).
- Price-before-generate prompt habit; credits/times narrated (1.25 credits base, ~12 pose set, ~1/pose extra).
- Human intent pass: stand mascot on CTA, consistent size, contextual typed bubbles, no emojis.

## C. Structure / Format
Problem (lifeless app) → Figma starting point → MCP setup → Claude prototype (~8 min) → placement brainstorm (Claude vs creator) → base character → pose batch → insert into prototype/Figma → extra poses → motion list → single-loop test → full animation batch (~30 min) → Figma repositioning + speech bubbles in code → polish (remove emojis/outline) → before/after recap + sponsor CTA.

## D. Technical Details
Claude (model captioned 'Fable' — verify name), Higgsfield MCP (mcp.higgsfield.ai), Figma, image/video generation inside Higgsfield (model names as captioned, unverified), transparent-background 1:1 poses, 3s first=last-frame loops, locked camera, screen-colour backgrounds, simulator prototype. Prompts claimed in description (not reproduced here).

## E. Fact Verification
Sponsored by Higgsfield with discount link — outcomes and enthusiasm are not independent evidence. Times/credits are creator-reported for this run. Model names from auto-captions may be wrong. Reference-image likeness/IP, asset licensing for shipped apps, accessibility (motion sensitivity, reduced-motion), app size/performance of video loops, and retention impact are not addressed.

## F. Implementation Opportunities
- Cradlekin: directly transferable state-map method for Snehika/Tushky-style characters — locked base, pose/expression sheet per scene state, one-loop test before batch, consistent placement; keep character lock and check every generated pose.
- Design/PM: mascot + microcopy bubbles as onboarding delight, but A/B test completion and add reduced-motion/static fallback.
- Enterprise AI PM / Partner Desk: a restrained assistant character/state system (idle, thinking, success, error, empty) could humanise agent waiting states; avoid snark in enterprise contexts, keep tone configurable.
- Agents: MCP pattern — Claude orchestrates generation tools, shows price, waits for approval, inserts assets into prototype/Figma; replicate approval-before-spend in any generation agent.
