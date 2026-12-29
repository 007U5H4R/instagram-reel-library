# PATTERN-3D-001 — Layered Realism Stack

Visual realism is built in ordered layers: surface, lighting, atmosphere, motion, grade — named one by one.

- **Maturity:** recurring · **Review state:** published · **Confidence:** 53 · **Evidence:** inferred (core-evidenced)
- **Recurrence:** 8 reels / 8 creators / 8 source clusters · **Core reels:** 5 across 5 source clusters · **Dominant share:** 0.88
- **Discovery:** existing-pattern-matching: 6 techniques, 8 reels / 8 creators / 8 source clusters, 5 core reels, dominant share 0.88.

## Proof — shared mechanism

- **Physically Based Rendering** (TECH-3D-001): Material/lighting model using surface maps so light responds plausibly to roughness and micro-geometry. (trigger: scene render → realistic surface response)
- **Procedural Texture & Geometry Generation** (TECH-3D-002): Generate surface detail or geometry from noise/functions instead of hand-made assets. (trigger: scene setup → varied detail without asset files)
- **Ambient Occlusion** (TECH-3D-003): Darken crevices/contact areas to ground objects in the scene. (trigger: scene render → contact shading and depth)
- **HDRI Environment Lighting** (TECH-3D-004): Light a scene from a high-dynamic-range environment image for coherent reflections and ambience. (trigger: scene render → coherent environmental light)
- **Volumetric Lighting & Atmosphere** (TECH-3D-008): Visible light shafts/haze that give air depth. (trigger: scene render → atmospheric depth)
- **Bloom & Post-Processing Grade** (TECH-3D-010): Glow on highlights plus filmic tone mapping/grade as a final image pass. (trigger: final render pass → cinematic finished image)

Co-occurrence: 5 core reel(s) evidence ≥2 supporting techniques together: Dha4nHfovpc, Dha7VQXqbCS, DhbFapateJF, QrL8yWt7HMM, RsUVvO-knGo

## Differences

- Different renderers (three.js vs Blender)
- Different layer subsets per scene

## Evidence grouped by core reel (complete in JSON: 32 excerpts across 5 core reels; Markdown may sample per reel)

### Core reel Dha4nHfovpc

- TECH-3D-001 · analysis.md · B-takeaways · inferred · matched `pbr`: - The six techniques, in order: procedural geometry, PBR textures,
- TECH-3D-001 · analysis.md · D-technical · demonstrated · matched `physically based`: - PBR textures: physically based rock, snow and scratched paint materials
- TECH-3D-002 · analysis.md · B-takeaways · inferred · matched `procedural geometry`: - The six techniques, in order: procedural geometry, PBR textures,
- TECH-3D-008 · analysis.md · B-takeaways · inferred · matched `atmosphere`: atmosphere/sky, volumetrics, effects, and finally motion/post-processing.
- TECH-3D-008 · analysis.md · B-takeaways · inferred · matched `volumetric`: atmospheric scattering, volumetric clouds, GPU particles, and motion

### Core reel Dha7VQXqbCS

- TECH-3D-001 · analysis.md · B-takeaways · inferred · matched `pbr`: - Specificity beats adjectives: name the technique (geometry instancing, PBR
- TECH-3D-001 · analysis.md · D-technical · demonstrated · matched `physically based`: - PBR textures: physically based bark/mud/worn-leather surface response.
- TECH-3D-004 · analysis.md · B-takeaways · inferred · matched `hdri`: textures, HDRI sky, wet shaders + rain particles, volumetric fog, color
- TECH-3D-008 · analysis.md · B-takeaways · inferred · matched `atmosphere`: sky/light, then weather/wetness, then atmosphere, then final grade.
- TECH-3D-008 · analysis.md · B-takeaways · inferred · matched `fog`: textures, HDRI sky, wet shaders + rain particles, volumetric fog, color
- TECH-3D-008 · analysis.md · B-takeaways · inferred · matched `volumetric`: textures, HDRI sky, wet shaders + rain particles, volumetric fog, color

### Core reel DhbFapateJF

- TECH-3D-001 · analysis.md · B-takeaways · inferred · matched `normal map`: - The twelve techniques, in order: procedural noise, normal maps, roughness
- TECH-3D-001 · analysis.md · D-technical · demonstrated · matched `roughness map`: roughness maps (ice vs rubber specular response), ambient occlusion
- TECH-3D-002 · analysis.md · B-takeaways · inferred · matched `procedural noise`: - The twelve techniques, in order: procedural noise, normal maps, roughness
- TECH-3D-003 · analysis.md · B-takeaways · inferred · matched `ambient occlusion`: maps, ambient occlusion, HDRI sky, soft shadows, planar reflection,
- TECH-3D-004 · analysis.md · B-takeaways · inferred · matched `hdri`: maps, ambient occlusion, HDRI sky, soft shadows, planar reflection,
- TECH-3D-008 · analysis.md · B-takeaways · inferred · matched `volumetric`: subsurface scattering, particles, volumetric light, motion blur, color grade.

### Core reel QrL8yWt7HMM

- TECH-3D-001 · analysis.md · D-technical · demonstrated · matched `roughness map`: - Roughness map: per-area shininess — wet puddles vs dry wood.
- TECH-3D-001 · index.json · metadata · inferred · matched `pbr`: Three.js ramen stand: 12 named rendering techniques (noise, PBR maps, AO, caustics, Fresnel, bloom, ACES) switched on one by one..
- TECH-3D-002 · analysis.md · B-takeaways · inferred · matched `procedural noise`: - The 12 techniques, in order: procedural noise, normal mapping, roughness
- TECH-3D-003 · analysis.md · B-takeaways · inferred · matched `ambient occlusion`: map, ambient occlusion, soft directional shadows, subsurface scattering,
- TECH-3D-008 · analysis.md · B-takeaways · inferred · matched `fog`: planar reflection, water caustics, Fresnel rim light, volumetric fog,
- TECH-3D-008 · analysis.md · B-takeaways · inferred · matched `volumetric`: planar reflection, water caustics, Fresnel rim light, volumetric fog,
- TECH-3D-010 · analysis.md · B-takeaways · inferred · matched `aces`: emissive bloom, ACES filmic tone mapping.
- TECH-3D-010 · analysis.md · B-takeaways · inferred · matched `bloom`: emissive bloom, ACES filmic tone mapping.

### Core reel RsUVvO-knGo

- TECH-3D-001 · analysis.md · B-takeaways · inferred · matched `normal map`: - The 12 terms, in order: procedural textures, normal map, roughness,
- TECH-3D-002 · analysis.md · B-takeaways · inferred · matched `procedural texture`: - The 12 terms, in order: procedural textures, normal map, roughness,
- TECH-3D-003 · analysis.md · B-takeaways · inferred · matched `ambient occlusion`: golden hour sun, soft shadows, ambient occlusion, subsurface scattering,
- TECH-3D-008 · analysis.md · B-takeaways · inferred · matched `fog`: reflections, volumetric fog, bloom, motion blur, ACES tone mapping.
- TECH-3D-008 · analysis.md · B-takeaways · inferred · matched `volumetric`: reflections, volumetric fog, bloom, motion blur, ACES tone mapping.
- TECH-3D-010 · analysis.md · B-takeaways · inferred · matched `aces`: reflections, volumetric fog, bloom, motion blur, ACES tone mapping.
- TECH-3D-010 · analysis.md · B-takeaways · inferred · matched `bloom`: reflections, volumetric fog, bloom, motion blur, ACES tone mapping.

## Source reels

- [DgkCXJVCNOF](../../../reels/DgkCXJVCNOF/analysis.md)
- [Dha4nHfovpc](../../../reels/Dha4nHfovpc/analysis.md)
- [Dha7VQXqbCS](../../../reels/Dha7VQXqbCS/analysis.md)
- [DhbFapateJF](../../../reels/DhbFapateJF/analysis.md)
- [Dhc2RgeoZrY](../../../reels/Dhc2RgeoZrY/analysis.md)
- [QrL8yWt7HMM](../../../reels/QrL8yWt7HMM/analysis.md)
- [RsUVvO-knGo](../../../reels/RsUVvO-knGo/analysis.md)
- [rIWmppww07s](../../../reels/rIWmppww07s/analysis.md)
