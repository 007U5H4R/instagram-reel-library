# Analysis — Six prompts that make a Claude jet game look realistic

## A. Executive Summary
A 33-second Reel by @adilet.fndr contrasting a low-poly cartoon jet game
(asked of Claude as "Top Gun") with a photorealistic version flying over
cliffs and a cloud-filled valley. Central message: don't prompt "make it
realistic" — name six specific rendering techniques instead. It addresses
AI-generated games/demos that play fine but look cheap.

## B. Key Takeaways
- Specificity beats adjectives in prompting: each upgrade is a named
  technique with a plain-English visual effect.
- The six techniques, in order: procedural geometry, PBR textures,
  atmospheric scattering, volumetric clouds, GPU particles, and motion
  blur plus color grading.
- Layering order matters: world geometry first, then surface detail,
  atmosphere/sky, volumetrics, effects, and finally motion/post-processing.
- Practical recommendation: keep a named quality-lever checklist for any
  generated visual product instead of asking for "realism".

## C. Content Structure
- Opening hook: "You asked Claude for Top Gun and it gave you this" —
  photorealistic jet, then low-poly version.
- Problem statement: "Don't type 'make it realistic.' Ask for these six
  things instead."
- Explanation/demonstration: six numbered upgrades, each shown with
  split-screen comparisons and on-screen labels (1/6 to 6/6).
- Conclusion: "Same game, same jet, six prompts later."
- Call to action: comment JET to receive 10 prompts.

## D. Technical Breakdown
- Procedural geometry: generated mountains, forests and a detailed jet
  model instead of hand-placed low-poly shapes.
- PBR textures: physically based rock, snow and scratched paint materials
  responding plausibly to light.
- Atmospheric scattering: sky and distance haze so far mountains fade.
- Volumetric clouds: clouds with volume filling the valley to fly through.
- GPU particles: missile smoke, sparks and fire simulated on the GPU.
- Motion blur + color grading: post-processing that sells 900 km/h speed
  and a filmic look; an 846 km/h readout is shown on screen.

## E. Fact Verification
- The six techniques are standard, well-documented real-time rendering
  methods; their described effects are accurate in general terms.
- **Unverified:** that the game was actually built by Claude, that only six
  prompts produced the transformation, and that the promised 10 prompts
  "make any game look realistic" — asserted in the Reel/caption, not
  independently verified.
- **Unverified:** the 900 km/h claim vs the 846 km/h on-screen readout.
- Engagement metrics in metadata.json are as returned at extraction and
  drift on viral Reels.

## F. Implementation Opportunities
- Agent prompting: replace vague quality adjectives with named, checkable
  levers in prompts/specs for generated media, games and UI.
- Product management: reuse the six-lever checklist (geometry, materials,
  atmosphere, volumetrics, particles, motion/grade) when reviewing
  AI-generated product demos.
- Partner Desk PWA / other software: apply the same layered checklist to
  demo and dashboard polish reviews.
- Cradlekin content: hook -> named levers -> before/after -> keyword CTA
  is a reusable Reel format; compare with reels/DhbFapateJF/ (twelve
  techniques, snow rally) already in this library.
