# Analysis — Stop grey silhouettes: five avatar rules (hashed initials, shape, stack, status dot, fixed sizes) (comment AVATAR)

## A. Executive Summary
A 52-second talking-head Reel by @leohartman.ai (Leo Hartman) presenting a five-rule avatar design system over split-screen slides for a demo app, "Wrenmoor". The rules replace grey silhouette placeholders with hashed-colour initials and fix shape, stacking, status-dot and size conventions with exact numbers. A Claude prompt implementing all five is offered in exchange for a reply reading "AVATAR"; the rules themselves are fully stated in the Reel.

## B. Key Takeaways
- Rule 1 — Initials, hashed colour: two initials on a colour chosen by hashing the name into 8 fixed colours, so the same person keeps the same colour in comments, tasks and inboxes.
- Rule 2 — Shape encodes type: circles for people, rounded squares for teams, readable at a glance.
- Rule 3 — Stack geometry: overlap faces about 30%, give each a 2px ring, cap at four faces, then "+N".
- Rule 4 — Status dot: green dot a quarter of the avatar's width (25%), bottom right, same 2px ring.
- Rule 5 — Fixed scale: 24 / 32 / 48 / 64px only, initials at about 40% of the disc.
- The pitch is recognisability through consistency: identity cues (initials + stable colour + shape) survive at small sizes where photos often do not.

## C. Content Structure
1. Problem hook — grey silhouettes make an app look unfinished.
2. Rules 1–5 in order, each with a slide showing the spec as numbers (hash(name), 8 colours; 30% / 2px / +N after 4; dot 25%; 24–64px, text 40%).
3. Summary — "Five rules, every user recognizable."
4. Call to action — follow and reply "AVATAR" for the implementing prompt.

## D. Technical Breakdown
- Deterministic colour assignment: hash(name) mod 8 over a fixed palette — no storage needed, consistent across surfaces and sessions; collisions are acceptable because initials disambiguate.
- Shape as a type system: circle vs rounded square is a pre-attentive cue, cheaper than labels.
- Stack arithmetic: 30% overlap with a background-coloured 2px ring keeps faces separable; the four-face cap bounds width.
- Status dot scaled proportionally (25%) rather than fixed px, so it survives the size scale; ring matches the stack ring for one visual language.
- Type scale: initials at 40% of disc diameter across all four sizes — one ratio instead of per-size tuning.
- Implementation target named: a prompt for Claude (caption hashtags include Claude Code) to build the rules into an app; the prompt text itself is not in the accessible record.

## E. Fact Verification
- The five rules and their numbers: verified — stored transcript and on-screen text agree exactly.
- "Every user recognizable": a design claim, plausible but untested here; no usability evidence, accessibility check (colour-vision deficiency across 8 hashed colours, contrast of initials) or edge cases (single names, non-Latin scripts, duplicate initials+colour) are addressed.
- The implementing prompt: offered via reply mechanic, not returned or tested; whether it actually produces all five rules correctly is unverified.
- "Wrenmoor" demo app: named on screen; whether it is a real product or a mock is unstated.
- Metrics at extraction: 252 likes, 11 comments, 18,054 plays — point-in-time.
- Promotional context: educational spec content doubling as follower acquisition for a Gen AI lab account.

## F. Implementation Opportunities
- For Partner Desk PWA / Tushar's products: the five rules are directly implementable as an Avatar component spec — hashed initials, shape-by-type, 30% stack with +N, 25% status dot, 24–64 scale — no prompt needed since the numbers are all stated.
- For Cradlekin: caregiver/parent avatars in any parent-facing surface can use initials+stable colour where photos are sensitive, with shape distinguishing caregiver from family/team.
- AI agent workflows: this is a model example of a spec dense enough to hand to a coding agent as-is; the numbers remove the usual follow-up questions.
- PM workflows: a checklist for reviewing any identity surface — placeholder state, type encoding, stack cap, presence, size scale — each with a testable value.
