# This one trick makes Claude disgustingly good at app design

## A. Summary
Design quality from AI is a reference problem: ground the model in shipped-product patterns via MCP, constrain it to a single style, and start from a PRD — rather than prompting harder in a vacuum.

## B. Key Takeaways
- Reference one design style, not many: 15 references = incoherent average; one = executable direction (junior-designer analogy). This is the video's central, repeated claim.
- PRD first: goals, success metrics, audience, scope, flow specs give the design step context; then go flow-by-flow.
- Shipped patterns carry trust details a model invents poorly: custom invite message, QR, status tracking, joined notification.
- Real assets (profile photos vs initials) materially change perceived polish; plan an asset step when the model can't generate images.
- Clean-room A/B discipline: fresh chat, new Figma file, identical prompt except the connector + one-style line.

## C. Structure / Flow
0:00 before/after hook → 1:01 PRD creation (~5 min) → 3:31 baseline Figma flow → 4:17 'AI slop' critique → 5:21 clean-room rerun + one-style instruction → 7:51 connecting Mobbin MCP → 8:41 reference pull → 9:51 result walkthrough → 11:01 profile-photo polish → 12:16 two takeaways.

## D. Technical Details
- Mobbin MCP server connected via Claude settings/customise; paid Mobbin required per captions; description claims 600,000+ screens (captions say 620,000).
- Output generated directly in Figma with auto-layout and frames; generation times ~5 min (PRD) and 10-15 min (referenced flow).

## E. Fact Verification
- Unverified: Screen counts (600k description vs 620k captions), Mobbin pricing/discount, and that results generalise beyond this one invite flow — unverified; Mobbin is the video sponsor.
- Unverified: App names in reference pull are as auto-captioned and may be misheard.

## F. Implementation Opportunities
- Enterprise AI PM / Partner Desk: adopt PRD → single-reference-style → Figma flow pipeline for agent-product UX; evaluate a Mobbin-style pattern library before building bespoke screens.
- Design: add 'reference exactly one style' + real-asset pass to AI design prompts/checklists.
- PM interview prep: concrete story for AI-assisted product development with controlled A/B evidence and its limits (n=1 flow, sponsored tool).
