# Analysis — Konark Sun Temple in Blender: six keywords from grey boxes to reconstruction

## A. Executive Summary
A 53-second Reel by @suyash.tldr (Suyash Patel) showing two Claude-built
Blender versions of the Konark Sun Temple, Odisha. Prompt 1 (plain grey boxes
and flat discs for wheels, flat matte colours, flat ground, sunrise) yields a
blocky placeholder. Prompt 2 adds six keywords — point cloud, meshing, stone
wear, fracture, reverse physics, rigging — plus PBR materials, global
illumination, a physical sky and a camera path, and is presented as a detailed
reconstruction including the long-collapsed main tower ("LOST TOWER = 3D
RECONSTRUCTION" on screen). Each keyword is demonstrated in sequence, ending
with the 24 rigged wheels turning and a sunrise-to-noon shadow change. The
caption gates the full 3D file, exact prompt and keyword list behind comment
SUN, and asks viewers which keyword changed it most, 1 to 6.

## B. Key Takeaways
- Named-technique prompting, again: six domain keywords (point cloud,
  meshing, stone wear, fracture, reverse physics, rigging) replace a vague
  "make it realistic" and each maps to a visible transformation step.
- Same AI, same subject, controlled comparison: holding temple, tool and
  sunrise constant isolates prompt vocabulary as the only variable.
- Reconstruction as storytelling: fracture + reverse physics turns the lost
  tower's collapse into a rebuild animation — blocks fall, then fly up and
  lock into place — making heritage loss/recovery the emotional beat.
- Functional detail sells realism: rigging the 24 chariot wheels and moving
  sunrise to noon so sundial shadows shift ties rendering to the temple's
  actual astronomical design.
- Source overlays (Archaeological Survey of India, Google Arts & Culture,
  Sahapedia/Wikipedia dates-differ note) borrow authority while honestly
  flagging that historians disagree on when/why the tower fell.

## C. Content Structure
- Hook: "Claude built this" (grey boxes) vs "it also built this" (detailed
  reconstruction); difference is six keywords; both prompts shown on screen.
- Steps 1–3, surface: point cloud draws today's ruin as dots; meshing joins
  dots into solid walls; stone wear rounds edges and darkens cracks.
- Steps 4–5, lost tower: fracture breaks a new tower into hundreds of falling
  blocks; reverse physics replays the fall backwards into place; when/why
  caveat shown.
- Step 6, rigging: 24 wheels turn; giant chariot for the sun god; wheels as
  sundials; sunrise changed to noon, shadow moves.
- CTA: comment SUN for full 3D file + exact prompt; caption adds the
  which-keyword-changed-it-most engagement question.

## D. Technical Breakdown
- Point cloud: scene represented as sampled points (blue dots) approximating
  the ruin's geometry before surfaces exist.
- Meshing: points converted to continuous solid geometry/walls.
- Stone wear: edge rounding plus crack darkening/ageing so new geometry reads
  as centuries-old stone (procedural wear rather than sculpted detail).
- Fracture: tower pre-broken into hundreds of rigid blocks for a collapse
  simulation.
- Reverse physics: simulation played backwards so debris reassembles —
  a cheap, legible reconstruction animation without hand keyframing.
- Rigging: wheels given rotation controls; combined with PBR materials,
  global illumination, physical sky and a camera path (finishing terms in
  Prompt 2) and time-of-day change for sundial shadows.
- Caption states Claude Code wrote the Blender code for both versions —
  i.e. generated bpy-style scripting, not manual modelling, is the claim.

## E. Fact Verification
- That Claude Code alone wrote Blender code producing both renders as shown:
  **unverified** — no code, process footage or file is shown; the 3D file and
  exact prompt sit behind the comment gate.
- Historical accuracy of the reconstructed lost tower: **unverified and
  inherently speculative** — the Reel itself labels it a 3D reconstruction and
  notes dates/sources differ (Sahapedia, Wikipedia) on when/why it fell.
- "24 wheels still work as sundials": broadly consistent with the temple's
  known chariot design and on-screen ASI/Google Arts & Culture citations, but
  **not independently verified** during ingestion; shadow accuracy of the
  render is likewise unverified.
- Whether each keyword individually caused its shown step, versus iterative
  prompting/manual fixes between takes: **unverified** from extracted evidence.
- Metrics (~5.8k plays, 121 likes, 104 comments) are point-in-time at
  extraction.

## F. Implementation Opportunities
- Portfolio/Cradlekin heritage shorts: the fracture + reverse-physics rebuild
  is a reusable beat for Indian heritage subjects (temples, forts) in
  origami/paper style — collapse and restoration in one gesture.
- Prompt-vocabulary library: add the six keywords to the library's rendering
  term menus; each term is a testable recipe in Blender/three.js code, not
  just a style label.
- PM/product storytelling: controlled A/B prompt comparison (same subject,
  one variable) is a clean demo format for showing AI capability deltas to
  stakeholders without cherry-picking different examples.
- Partner Desk PWA / explainer content: point-cloud-to-mesh and
  time-of-day shadow moves translate to property/site visualisations where
  sun position matters.
- AI agent workflows: comment-gated file+prompt delivery remains the
  distribution pattern to study — the engagement question (which keyword,
  1 to 6) is a low-friction comment prompt worth reusing.
