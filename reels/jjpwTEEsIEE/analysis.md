# Analysis — jjpwTEEsIEE

## A. Executive Summary
A 52-second YouTube Short by Charles Liu (@charles.unemployed), titled "Just ask Claude for these by name, like 'give this toggle an overshoot'". On-screen framing (thumbnail): "10 Insane Transitions AI Won't Do Unless You Ask (in under 55 seconds)", with a numbered list filling in as he presents each transition to camera with a live demo card, against a running timer. The ten named transitions: physics drag and drop, hue rotation, flipping chevron, morphing icons, reasoning scroll, overshoot toggle, stacking banners, diagonal badge pop, ease-out resize, and dot field reveal. Description credits David Feldman and Jakub Antalik as inspiration ("IB:") and tags UI motion design / easing curves / animation craft / interaction details / micro-UX.

## B. Key Takeaways
- Name-the-effect prompting: the core claim is vocabulary, not code — AI coding tools default to plain fades/slides, but asking for a transition by its craft name ("give this toggle an overshoot") gets the specific motion. A named menu of micro-interactions as a prompt vocabulary.
- Each name encodes a motion spec: physics drag and drop (photo leans more the faster you drag — velocity-coupled rotation), hue rotation (word colours cycle the rainbow), flipping chevron (panel grows, arrow flips with it), morphing icons (menu icon turns into an X), reasoning scroll (AI thinking text moves up two lines at a time, edges fade), overshoot toggle (switch goes a bit too far, then settles), stacking banners (new banner on top, old shrinks and fades behind), diagonal badge pop (red badge slides in from the corner and pops, bell stays still), ease-out resize (card starts fast, slows right before stopping), dot field reveal (dots blink out of sync while loading, then photo fades in).
- Several are AI-product-specific patterns: reasoning scroll is a thinking-state treatment for LLM UIs; dot field reveal is a loading-state treatment — motion design for AI surfaces, not generic web chrome.
- Restraint as craft: diagonal badge pop explicitly keeps the bell still while the badge moves; overshoot is "a bit" too far. The named effects include what does NOT move.
- Specimen-list format with timer: numbered index filling in (thumbnail shows 1–7 named, 7 highlighted as current, 8–10 blank), countdown-style timer (30.66 at item 7), talking head plus demo card — the named-menu specimen pattern with pace pressure.

## C. Content Structure
- Hook/framing: "10 Insane Transitions AI Won't Do Unless You Ask (in under 55 seconds)"; title/description frame it as asking Claude by name.
- Items 1–5: physics drag and drop, hue rotation, flipping chevron, morphing icons, reasoning scroll — each named, demoed, one-line behaviour explanation.
- Items 6–10: overshoot toggle, stacking banners, diagonal badge pop, ease-out resize, dot field reveal — same rhythm, roughly five seconds each.
- No comment gate or CTA in the accessible record; description is the title line, inspiration credit, and hashtags.

## D. Technical Breakdown
- Medium: vertical Short, presenter to camera with demo UI card and persistent numbered list/timer overlay (thumbnail-observed at item 7, timer 30.66, "Stacking banners" caption, demo card with banner pill and "Add banner" button). Per-item visuals beyond the thumbnail are inferred from narration, labelled as such in visual_analysis.md.
- Motion parameters implied by names/descriptions: velocity-coupled tilt (drag), continuous hue cycling, coupled panel-expand + chevron rotation, icon path morph, stepped two-line scroll with edge fade masks, spring overshoot-and-settle, stack scale-down + fade-behind, diagonal translate + scale pop with static anchor, ease-out (fast start, slow arrival) resize, desynchronised dot blink as loading placeholder resolving to fade-in.
- No code, easing values, durations, spring constants or prompts are shown in the accessible record; the deliverable is the vocabulary and behaviour descriptions, not implementations.
- Transcript is YouTube auto-captions (en-orig) grouped into sentences; "car" in raw captions normalised to "card" (ease-out resize) as the only sensible reading.

## E. Fact Verification
- Ten transition names and order: consistent between auto-caption narration and the thumbnail's numbered list (1–7 visible, 7 highlighted); items 8–10 from narration only.
- "AI won't do unless you ask" / ask-Claude-by-name efficacy is the creator's claim, unverified — no before/after prompting demonstration is in the accessible record. Treat as a prompting heuristic, not a measured result.
- Inspiration credit to David Feldman and Jakub Antalik is description-stated; which transitions derive from whom is not specified.
- Metrics at extraction (11,903 views, 980 likes, 11 comments; uploaded 2026-12-27) are yt-dlp-returned, point-in-time, and will drift. Duration 52s as returned; "under 55 seconds" on-screen is consistent.
- No media/frames committed; thumbnail inspected only. Visual beats beyond the thumbnail are inferred from narration and labelled.

## F. Implementation Opportunities
- Prompt vocabulary for Tushar's builds: keep this as a named-effects menu to paste into Claude/Claude Code requests for Partner Desk PWA and portfolio work — e.g. "overshoot toggle", "flipping chevron on the accordion", "stacking banners for toasts", "ease-out resize on cards" — instead of describing motion from scratch each time.
- AI-surface patterns: reasoning scroll (two-line step + edge fade) for agent thinking states, and dot field reveal for image/content loading states, are directly reusable in AI product UIs Tushar designs.
- Micro-interaction specimen records: store each effect as name + trigger + what moves + what stays still + timing feel; combined with the button/micro-animation specimen Reels in this library, that becomes a queryable interaction-design menu.
- Cradlekin/parent-facing UI: stacking banners and badge pop are candidate notification treatments; keep the restraint rule (anchor stays still) for a calm, trustworthy feel.
