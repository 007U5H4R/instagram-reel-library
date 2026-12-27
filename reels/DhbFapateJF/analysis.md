# Analysis — Twelve words that make an AI game look real (snow rally)

## A. Executive Summary
A 48-second Reel by @holcdenis showing a three.js snow-rally game transformed
from flat, low-poly "white paper" visuals into a cinematic scene by toggling on
twelve named rendering techniques one by one during a single race. Central
message: vague prompts like "make it look real" fail; naming specific
techniques gives an AI (or a renderer) concrete switches to flip. It addresses
the problem of AI-generated games/demos looking cheap despite working gameplay.

## B. Key Takeaways
- Specificity beats adjectives in prompting: each "word" is a named technique
  with a plain-English effect.
- The twelve techniques, in order: procedural noise, normal maps, roughness
  maps, ambient occlusion, HDRI sky, soft shadows, planar reflection,
  subsurface scattering, particles, volumetric light, motion blur, color grade.
- Visual quality is layered: surface detail first, then lighting, then
  atmosphere/motion, then grade — order matters for the reveal.
- Practical recommendation: keep a checklist of named quality levers for any
  generated visual product instead of asking for "realism".

## C. Content Structure
- Opening hook (00:00–00:09): "You asked AI for a snow rally. It gave you
  this. 'Make it look real' won't help. Say these twelve words."
- Problem statement: flat, paper-like visuals; later "the light is still
  wrong" and "it doesn't feel fast" as mid-video problems.
- Explanation/demonstration (00:09–00:48): each technique toggled on during
  the race, labelled on screen; car improves P4 → P1 as effects accumulate.
- Conclusion: "Same road, twelve words later."
- Call to action: "Send this to someone building a game. Comment RALLY for
  the 12 prompts and the game."

## D. Technical Breakdown
- Stack claimed: three.js snow-rally game; caption claims code written by
  Claude Opus 5.6 (see fact verification).
- Surface: procedural noise (snow texture), normal maps (tyre tracks),
  roughness maps (ice vs rubber specular response), ambient occlusion
  (contact shading under trees).
- Lighting: HDRI environment sky (evening light), soft shadows, volumetric
  light (headlight beams), subsurface scattering (snow glow).
- Reflection/atmosphere: planar reflection (lake mirror), particles (snow
  spray from wheels).
- Post/motion: motion blur (speed feel), color grade (film look).

## E. Fact Verification
- The twelve techniques are standard, well-documented real-time rendering
  methods; their described effects are accurate in general terms.
- **Unverified:** the claim that "Claude Opus 5.6 made this snow rally" /
  wrote the whole game — asserted on screen and in the caption, not
  independently verified.
- **Unverified:** the caption's claim that the video is one unedited recorded
  race.
- Engagement metrics in metadata.json are as returned at extraction and drift
  on viral Reels.

## F. Implementation Opportunities
- Agent prompting: replace vague quality adjectives with named, checkable
  levers in prompts/specs for generated media and UI.
- Product management: a visual-quality checklist (surface, lighting,
  atmosphere, motion, grade) for reviewing AI-generated product demos.
- Partner Desk PWA / other software: apply the same layered checklist to
  dashboard/demo polish reviews.
- Cradlekin content: the hook → named-levers → before/after → CTA structure
  is a reusable Reel format.
