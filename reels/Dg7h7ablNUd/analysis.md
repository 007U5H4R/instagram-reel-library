# Analysis — Dg7h7ablNUd

## A. Executive Summary
A 10-slide carousel (all 10 slides video) by @finetoon.ai, "Part 2" of a paper-animation series made with Paper Studio and Codex: eight new paper characters — cut-paper clockmaker, collage florist, origami wanderer, deep-sea diver, paper cheetah, risograph beat-walker, ink-and-gold stargazer, kraft frog traveler — each looping on its own slide with two prompts, one for the look and one for the motion (16 prompts total, gated behind comment "PAPER"). The stated workflow is the transferable core: lock a finished pose first, use it as the reference for an exploded parts sheet, then assemble and animate the pieces in Paper Studio. Central message: separating look from motion, and pose from parts, is how paper-style AI animation avoids looking generic.

## B. Key Takeaways
- Split the prompt in two: a "look prompt" (medium, palette, character construction) and a "motion prompt" (one named movement) per character. Each slide is a specimen of exactly one look + one motion.
- Pose-first, parts-second: lock the finished pose, derive an exploded parts sheet from it as reference, then rig/assemble the pieces — consistency comes from the reference sheet, not from re-prompting.
- Motion is character-specific and physical: the diver's jellyfish jar swings from his glove (pendulum secondary motion), the cheetah stretches into a full four-paw leap (spine stretch), the clockmaker's pocket watch swings. One readable motion verb per character.
- Medium variety inside one family: cut paper, newsprint collage, origami, risograph, ink-and-gold, kraft — same "paper" umbrella, eight distinct material identities.
- Distribution: comment-gated prompt pack ("PAPER") plus a save-worthy carousel format and a "which one gets a short film?" engagement question; Part 2 framing implies a repeatable series.

## C. Content Structure
- Hook (slide 1): title card, eight characters, "8 MORE PAPER ANIMATIONS / 16 AI prompts for Paper Studio + Codex".
- Demonstration (slides 2–9): one looping character per slide, each labelled with its look prompt and motion prompt.
- Conclusion/CTA (slide 10): all eight characters again; comment "PAPER" for the prompts/link. Caption asks which V2 character should get a short film.

## D. Technical Breakdown
- Tools as stated: Paper Studio (assembly/animation of paper pieces) and Codex; no model versions, settings, or the 16 prompt texts were returned by the connector — the prompts are the gated product, so this package records their structure, not their wording.
- Pipeline as stated: finished pose (reference) → exploded parts sheet → assemble pieces → animate in Paper Studio. This is a cutout/rig workflow, not frame-by-frame generation.
- Secondary motion (swinging jar/watch) and squash-and-stretch (cheetah leap) suggest per-part transform animation with easing rather than regenerated frames.
- Per-slide durations, frame rates and resolution were not returned; all 10 children are video per the connector.

## E. Fact Verification
- "16 prompts" and the look/motion split: consistent between caption and stored narrative, but the prompt wording itself was not accessible (connector on_screen_text empty; per-child media-understanding empty) — unverified beyond the labels.
- That the animations were actually produced with Paper Studio + Codex via the stated pose→parts workflow is the creator's claim; no process footage or files shown — unverified.
- Comment-"PAPER" fulfilment (what is sent, whether free) is unverified; treat as a lead magnet.
- Engagement at extraction (~61 likes, ~42 comments, ~7,415 followers) is connector-returned, point-in-time, and will drift.
- No speech; stored transcript null, audio null. Slide/character order follows the stored narrative listing; no frames were committed.

## F. Implementation Opportunities
- Portfolio (navy/ivory/gold origami identity): directly adjacent — the origami wanderer and ink-and-gold stargazer are proof the paper look carries character; a look-prompt + motion-prompt pair per portfolio scene (e.g. Tushky) with a locked pose and parts sheet would keep the handcrafted identity consistent across cuts.
- Cradlekin: pose-first + exploded parts sheet is a character-lock technique — derive Snehika's parts from one approved finished pose so uniform/identity cannot drift between scenes; keep within the existing character lock.
- AI-video/agent workflows: adopt the two-prompt template (look vs motion) and the reference-sheet step in generation briefs; one motion verb per shot, with named secondary motion (swing, stretch) instead of "animate this".
- PM/content: comment-gated prompt packs and Part-N series framing are a repeatable distribution pattern; verify DM fulfilment before copying.
