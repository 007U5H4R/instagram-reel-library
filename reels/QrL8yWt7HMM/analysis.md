# Analysis — Stop prompting "make it realistic". Use these 12 words

## A. Executive Summary
A 40-second YouTube Short by Shorts by Code (@shortsbycode) showing a single
Three.js ramen-stand scene (stated as made with Claude Code) transformed from
flat daylight cartoon to dusk-lit cinematic render. Central message: "make it
realistic" does not tell an AI what to change — name 12 specific rendering
techniques instead, switching on one at a time and inspecting the render
before adding the next.

## B. Key Takeaways
- Specificity beats adjectives in prompting: each upgrade is a named
  rendering term paired with one concrete visible effect in the scene.
- The 12 techniques, in order: procedural noise, normal mapping, roughness
  map, ambient occlusion, soft directional shadows, subsurface scattering,
  planar reflection, water caustics, Fresnel rim light, volumetric fog,
  emissive bloom, ACES filmic tone mapping.
- Workflow advice from the description: enable one effect at a time and look
  at the render before adding the next — incremental, attributable changes.
- Same family as reels/DhbFapateJF/ (twelve techniques, snow rally) and
  reels/Dha4nHfovpc/ (six prompts, jet game) already in this library; this
  one adds material/light terms (roughness, subsurface, Fresnel, caustics)
  the other two do not name.

## C. Content Structure
- Opening hook: stop prompting "make it realistic"; use these 12 rendering
  words — over a before/after split-screen.
- Demonstration: twelve one-line technique -> effect beats, each tied to a
  visible element (planks, puddles, stools, lanterns, water, stones,
  rooftops, neon sign).
- Conclusion: ACES filmic tone mapping "balances it all."
- Call to action (description): a free guide with a copyable prompt line per
  technique, linked from the pinned comment (YouTube has no DMs).

## D. Technical Breakdown
- Procedural noise: adds grain / surface variation.
- Normal mapping: fake surface relief — grooves in planks without geometry.
- Roughness map: per-area shininess — wet puddles vs dry wood.
- Ambient occlusion: darkening in creases/contact areas for depth.
- Soft directional shadows: grounded objects (stools stop "floating").
- Subsurface scattering: light passing through translucent material —
  lanterns lit from inside.
- Planar reflection: mirror reflection of the stand in flat water.
- Water caustics: rippling focused-light patterns on sunken stones.
- Fresnel rim light: edge highlight stronger at grazing angles.
- Volumetric fog: depth cueing — far rooftops pushed back.
- Emissive bloom: glow bleeding from bright emissive surfaces (neon sign).
- ACES filmic tone mapping: filmic highlight roll-off / final grade balance.

## E. Fact Verification
- All 12 are standard, well-documented real-time rendering / Three.js /
  WebGL techniques, and the one-line effect descriptions are accurate in
  general terms.
- **Unverified:** that the scene was made with Claude Code, that each effect
  was added by a single prompt, and the contents/quality of the free guide —
  asserted in the video/description, not independently verified.
- **Caveat:** visual observations are from the thumbnail + description, not
  frame-by-frame inspection; transcript is YouTube auto-captions (en-orig),
  which can mishear terms ("Aces" normalized to ACES).
- Engagement metrics in metadata.json are as returned at extraction and drift.

## F. Implementation Opportunities
- Agent prompting: replace vague quality adjectives with named, checkable
  levers in prompts/specs for generated 3D, games, video and UI; keep a
  12-term rendering checklist beside the six-term one in reels/Dha4nHfovpc/.
- Incremental verification: "one at a time, look before adding the next" is
  a reusable review loop for AI-generated visuals and product demos alike.
- Product management: use technique->visible-effect pairing when writing
  acceptance criteria for design/3D work instead of "make it pop/realistic."
- Partner Desk PWA / Cradlekin: apply the checklist to demo polish and to
  Reel production briefs (lighting, materials, fog, bloom, tone mapping as
  named shot-spec terms); hook -> named levers -> before/after -> guide CTA
  is a reusable Shorts/Reels format.
