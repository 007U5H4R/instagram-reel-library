# Analysis — "Make It Realistic" Doesn't Work. Say These 12 Words to Claude

## A. Executive Summary
A 47-second YouTube Short by Expert Devs (@ExpertDev1) showing the same
Blender scene — a Ford F-150 driving through a Mexican desert town, stated
as built by Claude using only code — transformed from flat and matte to
golden-hour cinematic. Central message: "make it realistic" does not work;
add 12 named rendering words one at a time instead. Same truck, same road,
same shot; only the 12 words differ.

## B. Key Takeaways
- Specificity beats adjectives in prompting: each upgrade is a named
  rendering term paired with one concrete visible effect in the scene.
- The 12 terms, in order: procedural textures, normal map, roughness,
  golden hour sun, soft shadows, ambient occlusion, subsurface scattering,
  reflections, volumetric fog, bloom, motion blur, ACES tone mapping.
- One-at-a-time application makes each change attributable — you can see
  exactly what each word bought before adding the next.
- Fourth entry in this library's "named rendering words" family, after
  reels/DhbFapateJF/ (12, snow rally), reels/Dha4nHfovpc/ (6, jet game) and
  reels/QrL8yWt7HMM/ (12, ramen stand); this one is Blender/code-driven and
  adds golden-hour lighting and motion blur as named levers.

## C. Content Structure
- Hook: "You wanted this. You got this." — desired vs actual result blamed
  on the vague prompt; "These 12 words will."
- Demonstration: twelve technique -> visible-effect beats tied to scene
  elements (tar, paint, road, paper flags, puddles, lamps).
- Proof line: "Same truck, same road, same shot."
- Call to action: comment anything to be sent all 12 prompts.

## D. Technical Breakdown
- Procedural textures: generated surface detail — dust, rust, cracked tar.
- Normal map: fake relief — dents and ripples without extra geometry.
- Roughness: per-surface shininess — dusty paint vs shiny wet road.
- Golden hour sun: one low, warm key light for long shadows and warm grade.
- Soft shadows: diffuse shadow edges that ground the truck on the road.
- Ambient occlusion: darkening in gaps/creases for contact depth.
- Subsurface scattering: light glowing through translucent paper flags.
- Reflections: puddles acting as mirrors.
- Volumetric fog: atmospheric depth separating foreground from distance.
- Bloom: lamp glow bleeding into surrounding pixels.
- Motion blur: camera-like streaking on movement.
- ACES tone mapping: filmic highlight roll-off and colour response.

## E. Fact Verification
- All 12 are standard, well-documented Blender/3D rendering concepts, and
  the one-line effect descriptions are accurate in general terms.
- **Unverified:** that Claude built the scene in Blender using only code,
  that each effect came from a single added word/prompt, and that the
  promised 12 prompts are sent to commenters — asserted in the
  video/description, not independently verified. Description itself notes
  no affiliation with Ford.
- **Caveat:** visual observations are from the thumbnail + description, not
  frame-by-frame inspection; transcript is YouTube auto-captions (en-orig),
  which can mishear terms ("Aces" normalized to ACES; one fog line marked
  uncertain).
- Engagement metrics in metadata.json are as returned at extraction and drift.

## F. Implementation Opportunities
- Agent prompting: keep this 12-term Blender checklist beside the Three.js
  ones in reels/QrL8yWt7HMM/ and reels/DhbFapateJF/; replace "make it
  realistic/pop" with named, checkable levers in specs for generated 3D,
  video and UI work.
- Cradlekin / video production: golden-hour sun, soft shadows, fog, bloom,
  motion blur and ACES are directly reusable as named shot-spec terms in
  Reel briefs, with before/after stills as acceptance evidence.
- Product management: technique -> visible-effect pairing is a template for
  design acceptance criteria; one-change-at-a-time is an attributable
  review loop for AI-generated demos and Partner Desk PWA polish alike.
- Content format: wanted/got hook -> named levers -> same-shot proof ->
  comment-for-resource CTA is a reusable Shorts/Reels structure.
