## A. Executive Summary
Three tools to add sound to Claude motion graphics: Earshot (900+ sound designs stored as code — whooshes, clicks, hits — generating missing sounds, e.g. a laser door slam), sfxwright (Claude Code plugin turning a shot list into a frame-pinned sound list with a sync check), and the Openverse API (Claude searches/downloads openly licensed audio itself), with the caveat to restrict to Freesound + CC0 for free-to-use, no-credit sounds.

## B. Key Takeaways
- Diagnosis is structural: a text/code model can't audition audio, so SFX need a bank, a plan and a sync check.
- Frame-pinning (impact/whoosh/ticks at exact frames) is the professional step most AI video skips.
- Licence filtering (CC0 only) is built into the prompt, not left to chance.
- 'Stored as code' sounds are versionable and regenerable.

## C. Content Structure
Problem hook, three numbered tools each with demo graphic, catch/caveat for Openverse, comment-SOUND for tools + setup guide.

## D. Technical Breakdown
No install steps, repo verification, audio quality comparison, loudness/mixing guidance, or how sfxwright's sync check actually verifies landing. Openverse/Freesound API limits and attribution nuances beyond CC0 are not covered.

## E. Fact Verification
UNVERIFIED creator claims: 900+ designs, 'millions' of files, free status, sync-check reliability, and that most Openverse audio is field recordings/music. Licence claim 'CC0 = free to use, no credit' is broadly the CC0 intent but individual files still need checking; not legal advice.

## F. Implementation Opportunities for Tushar
- Cradlekin: frame-pinned SFX (soft whoosh, gentle pop, confirmation chime) could lift promo/Reel polish; keep levels baby-safe and test Earshot/sfxwright on one 30s cut before adopting.
- Enterprise AI PM / Partner Desk: shot-list to sound-list to sync-check is a reusable agent workflow pattern (plan, execute, verify) for demo videos.
- Content ops: maintain a small CC0-only SFX bank with licence log per file for commercial safety.
