# Turn Any Image into a 3D Model with AI

## A. Summary
Image-to-exploded-view pipeline as a Claude skill: code-built parts, self-verification against the source image, human still-approval gate, then animated teardown with SFX.

## B. Key Takeaways
- Human approval gate on the still before filming — cheap checkpoint before expensive render.
- Self-check against reference image as an explicit step, not assumed fidelity.
- Exploded/teardown format suits product storytelling: parts, assembly, internals.

## C. Structure / Flow
0:00 hook/command → 0:07 octopus demo → 0:20 verification claim → 0:25 teardown film + SFX → 0:32 subscribe CTA.

## D. Technical Details
- Claude Code skill invoked as /cutaway; parts built in code (renderer not named in captions/description); free per creator; GitHub repo in description.

## E. Fact Verification
- Unverified: Freeness, fidelity/'line by line' checking, and generalisation beyond the octopus demo — unverified; no install steps shown.

## F. Implementation Opportunities
- Cradlekin: exploded-view product explainers (e.g. care-kit contents) from a single photo, with still-approval matching character-lock QA.
- Enterprise AI PM / Partner Desk: teardown animations for hardware/agent-device demos; approval-gate pattern for generative pipelines.
- Agents: image-grounded self-verification step as a reusable QA pattern.
