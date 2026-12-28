# Analysis — Dg4nQjHnSHT

## A. Executive Summary
A 10-slide carousel by @finetoon.ai (Finetoon), "8 paper animations: 16 look + motion prompts (Paper Studio + Codex)" — the first set, preceding the "8 more paper animations" carousel (Dg7h7ablNUd) already in this library. Title slide, then eight looping paper-character animations — cut-paper pilot, torn-paper baker, origami sentinel, the keeper with lantern, paper fox run loop, poster inventor, ink-and-wash scholar, woodland hiker — each paired with an on-screen Look prompt and Motion prompt, then a closing slide with all eight characters gating the pack behind commenting "PAPER". The caption states the method: start with a finished pose, use that image as the reference for an exploded view, assemble the pieces, and animate them in Paper Studio.

## B. Key Takeaways
- Look + motion prompt pair per character: 16 prompts total, one for the look and one for the motion on each slide — separating still-generation from motion-generation, the same two-prompt recipe as the cartoon-worlds and "8 more" carousels in this library.
- Exploded-view rigging workflow (caption-stated): finished pose first → that image as reference for an exploded view of the pieces → assemble the pieces → animate in Paper Studio. This is a parts-based rig, not text-to-video: the character is decomposed into movable paper pieces before any motion is authored.
- Eight characters, eight ways to move: motion is character-specific, and the caption names the tells — the keeper's lantern follows his glove (secondary/prop motion locked to a limb), the fox gathers all four paws before leaping (anticipation in a run/leap cycle). Small named motion details are what sell paper stop-motion.
- Paper sub-styles as the menu axis: cut-paper, torn-paper, origami, ink-and-wash and poster treatments differentiate characters within one material family — material technique, not era or genre, is the variable.
- Comment-gated lead magnet plus save-bait: comment "PAPER" to receive it, save the carousel for the 16 prompts, and a closing question (which character should get a short film?) to drive comments. Creator bio confirms every video comes with its prompts via comment keyword.

## C. Content Structure
- Slide 1: title card, "8 PAPER ANIMATIONS" / "16 AI prompts", Paper Studio + Codex framing.
- Slides 2–9: one looping character each in order — cut-paper pilot, torn-paper baker, origami sentinel, keeper with lantern, paper fox run loop, poster inventor, ink-and-wash scholar, woodland hiker — each with Look prompt + Motion prompt text on screen.
- Slide 10: closing call-to-action, all eight characters, comment "PAPER", save for the prompts.
- Caption: comment gate first, tool claim (Paper Studio + Codex), eight characters/eight movements, 16-prompt offer, the exploded-view method in brief, two named motion details, short-film question.

## D. Technical Breakdown
- Medium: carousel of 10 video children, no audio dialogue, stored transcript null. Connector on_screen_text was empty and per-child media-understanding returned nothing for all 10 children; slide scenes/labels are from the parent stored narrative, summarised.
- Stated workflow (caption): (1) generate/choose a finished pose image; (2) use it as reference for an exploded view separating the character into pieces; (3) assemble the pieces; (4) animate the assembled rig in Paper Studio, with Codex as the companion tool. No settings, piece counts, frame rates, loop durations or prompt wording are stated in the accessible text.
- Motion design named in caption: prop-follow (lantern tracking the glove) and anticipation (fox gathering paws pre-leap) — both are rig/animation-craft details, consistent with parts-based animation rather than generative video, but the accessible record does not independently prove the pipeline.
- Exact look/motion prompt texts were not returned and are not invented here; only their two-prompt structure and the character labels are recorded.

## E. Fact Verification
- Eight characters, slide order, look+motion prompt pairing, closing comment-"PAPER" slide: consistent between caption and stored narrative.
- The exact 16 prompt texts were not returned (on_screen_text empty, per-child understanding empty, pack gated) — this package records labels, scenes and structure only.
- That the animations were made with Paper Studio + Codex via the exploded-view method is creator-stated and unverified — no screen recording, project files or before/after pieces are shown in the accessible record. Treat as promotional prompt-pack content.
- Comment-gate fulfilment (pack/product link actually delivered, completeness, usability) is unverified.
- Engagement at extraction (400 likes, 323 comments, 7,493 followers) is connector-returned, point-in-time, and will drift; per-slide durations were not returned. No frames/media were committed.

## F. Implementation Opportunities
- Cradlekin: the exploded-view rig is directly applicable to paper/origami treatments — lock Snehika's finished pose (uniform fixed), explode into pieces, reassemble and animate the rig, so character identity cannot drift frame-to-frame the way generative video can. Lantern-follows-glove is the template for prop-locked secondary motion (e.g. a held toy or bottle tracking her hand).
- Prompt-library schema: store each character as look prompt + motion prompt + paper sub-style + named motion tell; with Dg7h7ablNUd this gives 16 paper characters in one queryable set.
- Portfolio: Tushar's origami/paper portfolio style could use the same finished-pose → exploded-view → assemble → animate sequence for Tushky or origami-city loops with perfect loop control.
- Distribution: title card + specimens with prompts on-slide + closing all-characters gate + save prompt + short-film question is a repeatable carousel lead-magnet structure — with the caveat that the gate drives comments.
