# Analysis — 36 Ways to Move a Cursor: cursor effect specimen

## A. Executive Summary
A specimen grid of thirty-six named cursor effects — trails, lagging followers, gooey blobs, magnetic snap, spotlight, magnifier, click ripples, tilt cards and more — demonstrated by one pointer moving cell to cell in a 6x6 grid. Central message: the cursor is a designed surface, not a default; small pointer behaviours are what make a site feel interactive, expressive and premium. It addresses the common gap where web experiences are designed for layout and content but the pointer — the thing the user touches constantly — is left as the OS default.

## B. Key Takeaways
- Cursor behaviour decomposes into families: trails (dot/line/ghost/comet/ink/pixel), followers (lag ring, elastic blob, gooey follow, orbit dots, follow chain), hover affordances (hover grow, magnetic, snap to button, view label, tooltip, text ring), click feedback (ripple, burst, hold to fill), selection states (drag select, text select), and ambient field effects (repel dots, grid bulge, compass field, tilt card, rubber band).
- Naming the effect is the design tool: a shared vocabulary ('magnetic', 'lag ring', 'invert circle') lets a team specify pointer feel in a brief or prompt without prototyping first.
- Restraint is implied by the specimen format: one effect per cell, black line art, single red accent — premium feel comes from one well-tuned behaviour, not stacking several.
- Several effects carry functional value beyond decoration: magnifier, spotlight, tooltip, view label and snap-to-button communicate affordance and state.
- Desktop-pointer only: none of this transfers to touch, so it is an enhancement layer, never the sole carrier of meaning.

## C. Content Structure
- Hook: title card framing — '36 Ways to Move a Cursor', 'one pointer, 36 effects'.
- Problem statement: implicit, via caption — the default cursor is boring.
- Explanation/demonstration: the pointer tours all 36 numbered cells sequentially, each cell looping its named effect.
- Conclusion: footer line — 'Every cell: the same pointer, a different effect.'
- Call to action: caption offers resources to viewers who comment the keyword 'CURSOR' and suggests saving the Reel for a future project.

## D. Technical Breakdown
- Implementation pattern (inferred from the named effects, not shown in code): pointer position tracked on mousemove; followers use lerp/spring easing toward the pointer (lag ring, elastic blob, gooey follow, rubber band); trails spawn fading particles or canvas strokes (dot/comet/ink/pixel trail, sparkles, confetti).
- Hover states are hit-test driven: magnetic and snap-to-button translate the target or cursor toward element centres; view label/tooltip/text ring swap cursor content contextually; invert circle and spotlight use blend modes or radial masks; magnifier samples/scales underlying content.
- Field effects (repel dots, grid bulge, compass field, tilt card) compute per-element vectors from pointer distance — typically canvas or transform-based.
- Performance/accessibility considerations the Reel does not cover: prefers-reduced-motion, hiding the native cursor only when a replacement is reliable, keeping interactive targets usable if the effect fails, and disabling on touch/coarse pointers.

## E. Fact Verification
- The 36 effect names are taken from stored on-screen text; each is an established interaction pattern, not a novel invention — no novelty claim is verified.
- Caption claim that these make sites feel 'interactive, expressive and premium' is a subjective design assertion, not a measured result.
- Attribution is unverified: posted by @builtbyzeroth, specimen credits @AWEIO_IO (stored narrative also renders the credit inconsistently); the relationship between poster and credited creator is not established.
- The keyword-comment resource offer ('CURSOR') is stated in the caption; fulfilment and resource quality are unverified.
- Metrics at extraction (about 231k plays, 3.2k likes, 311 comments) are a point-in-time snapshot and will drift.

## F. Implementation Opportunities
- Portfolio (tusharpathak.com): one restrained effect fits the origami/paper identity — e.g. an ink-brush or dot trail in gold, or magnetic hover on project cards — chosen singly, with reduced-motion fallback.
- Partner Desk PWA / enterprise AI products: skip decorative cursors in dense work tools; borrow only the functional subset (tooltip, snap, view label) where it clarifies affordance.
- AI agent workflows: the named-effect vocabulary is directly usable as prompt language when asking a coding agent for pointer interactions — specify family, easing and fallback in one line.
- PM workflows: a useful review checklist item — 'what does the pointer do here?' — for landing/marketing surfaces, with an explicit touch and accessibility fallback requirement.
- Cradlekin: parent-facing trust surfaces should stay calm and conventional; at most a gentle hover-grow on desktop CTAs. Character/brand consistency matters more than pointer novelty.
