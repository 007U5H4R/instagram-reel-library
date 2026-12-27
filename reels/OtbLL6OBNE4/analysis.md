# How to Make Viral Animated Shorts Using Claude (Full Workflow)

## A. Summary
Full workflow for cloning a shorts *style* (not story) with Claude: measure references quantitatively, extract script+visual rules into a style bible, write an original story to the formula, build in Three.js/Remotion, then run specialist agents to measure and fix the delta against reference frames.

## B. Key Takeaways
- Measure, don't eyeball: 'You can't recreate an opinion. You can recreate a number.' Contact sheets + phase correlation + colour stats beat impressionistic analysis — but validate the tool (it missed slow push-ins; camera actually moves in 65% of frames, not still 80%).
- Script formula: paradox hook first sentence, escalation, 'you see' pivot, payoff/twist; relentless ~4 words/sec, near-zero dead air.
- Visual signature: 2D characters physically lit in 3D geometry, ink outlines on ~3/4 of edges, no pure black, purple sunset shadows, background blur, camera glides (~23 frames, slow in/out) instead of cuts/snaps.
- Multi-agent pattern: split by concern (colour, ink, light, texture, character, depth, motion) AND split files — each agent gets its own project copy/owned files, merge file-by-file to avoid clobbering.
- Check still frames before rendering video (caught camera-inside-house, teal trees, chain across faces); fact-check story details before writing; check topic isn't already covered by the reference channel.

## C. Structure / Flow
0:00 hook/comparison → 0:34 analysing 20 shorts at 30fps → 1:35 three-layer workflow (script, visuals, measurement) → 3:50 original story selection/fact-check → 4:55 Blender→Three.js build → 6:44 why v1 looked cheap → 7:35 12-agent team → 8:35 measured findings (incl. correcting own earlier notes) → 9:44 free GitHub skill → 10:28 realistic-3D teaser.

## D. Technical Details
- Three.js (browser 3D in code) + Remotion frame-by-frame rendering; Blender used for early tests/inclines.
- Custom measurement tooling written by Claude: contact sheets, phase-correlation camera tracking, per-shot brightness/contrast/saturation.
- Custom ink-outline edge effect; bug: blur pass in same step wiped outlines out.
- 37 free 3D models; code-painted textures; 14 character faces; 15 shots, 2,025 frames; ~1 hour from Three.js switch to working shots; 10 hours allotted for final polish.
- Free skill repo named in description: github.com/mromidev/claude-animated-shorts (per description).

## E. Fact Verification
- Unverified: View counts (29M single short; 200M+ over last 80 shorts) and channel claims — not independently checked.
- Unverified: Historical bridge story details (1831, 74 soldiers, 2 ft river) as presented; creator says Claude fact-checked them, not verified here.
- Unverified: Blood-vessel length (~100,000 km) in teaser; pricing of competing tutorials ($67/mo / $97); 'only two other tutorials' claim.
- Unverified: All quantitative style findings are the creator's/agent measurements from captions only; no frames were inspected for this analysis.

## F. Implementation Opportunities
- Cradlekin: adopt measure-first style bible for Little Lessons — quantify reference Reels (hook timing, cut rate, colour, camera) into a reusable skill, keep character lock, and run specialist critique agents (colour, motion, character consistency) on stills before rendering.
- Enterprise AI PM: the split-jobs-and-files multi-agent pattern is a concrete reference architecture for parallel agent work with merge discipline — useful in agent-product specs and demos.
- Partner Desk / agents: contact-sheet + numeric QA agent as a template for visual-output evaluation harnesses.
- PM practice: paradox-hook-first-sentence formula for product demos, launch videos and stakeholder updates.
