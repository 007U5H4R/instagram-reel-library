# Analysis — 20 loader animations worth waiting for: gooey merge to grid ripple

## A. Executive Summary
@shiv.remastered (Shiv | Design and Dev) shows a static numbered grid of 20 named loading animations cycling simultaneously — gooey merge through grid ripple — under the question "Which loader would you wait for?". Midway the background flips from white to black and the header becomes a share/follow call while the loaders keep running. The caption frames the set as 20 loader ideas for websites, web apps or mobile apps, aimed at developers still using the default spinner. There is no speech, no code, and no per-loader breakdown; the value is the named menu itself.

## B. Key Takeaways
- The menu splits into families: physics toys (Newton's cradle, pendulum wave, gyroscope, rolling square), progress metaphors (liquid fill, hourglass, odometer, bending bar), morphing forms (gooey merge, shape morph, button morph, folding square), and ambient loops (DNA helix, heartbeat, spirograph, grid ripple, dot sphere, iso shuffle). Picking by family is faster than picking by name.
- Several entries encode progress rather than mere activity — odometer counts, liquid fill rises, hourglass drains — which suits determinate waits; the ambient loops suit indeterminate waits where no percentage exists. The grid does not make that distinction, but it is the decision that matters in product.
- One grid, all cells animating at once, is the comparison device: motion quality (easing, loop seam, rhythm) is judged side by side rather than from static thumbnails. The white-to-black flip midway doubles as a dark-mode check for the same set.
- Distribution is a share prompt ("send this to a developer who still uses the default spinner"), not a reply-word gate; nothing is offered in exchange for a comment.

## C. Content Structure
1. Hook — header question "Which loader would you wait for?" over the full 20-cell grid on white.
2. Specimen run — all 20 loaders cycling in their preview windows, red/black/white palette, names numbered 1–20 underneath.
3. Flip — background switches to black, header changes to "Share to someone who needs it / Follow for more", loaders unchanged.
4. Close — grid continues looping under the share/follow header; caption carries the website/app framing and hashtags.

## D. Technical Breakdown
- The 20 loaders in order: 1 Gooey merge, 2 Gyroscope, 3 Hourglass, 4 Infinity, 5 Endless stairs, 6 Dot sphere, 7 Liquid fill, 8 Folding square, 9 Newton's cradle, 10 Odometer, 11 Shape morph, 12 DNA helix, 13 Heartbeat, 14 Iso shuffle, 15 Pendulum wave, 16 Button morph, 17 Rolling square, 18 Spirograph, 19 Bending bar, 20 Grid ripple.
- Motion described in the stored record: merging blobs, rotating rings, filling circles, counting numbers, pulsing lines and morphing shapes, cycling continuously; small "Submit" and "100%" labels appear inside individual previews (button morph and a progress-style cell).
- No implementation is shown or returned: no CSS, SVG, canvas or library is named in the accessible record, and no timings, easing curves or code are recorded or reconstructed. Caption hashtags mention CSS animation, but that is positioning, not evidence of how these were built.
- Categorisation note: label assigned by Jev auto-categorisation (design-ui-ux, confidence 1.00) under criteria v2.1, per the library workflow from 2027-01-01.

## E. Fact Verification
- Count verified in the accessible record: exactly 20 named loaders in on-screen text, matching the caption's "20 loader animation ideas" claim.
- No performance, accessibility or usability claims are made in the Reel; nothing here evidences that any loader reduces perceived wait, and several (spirograph, DNA helix, grid ripple) are decorative loops that would need reduced-motion fallbacks in production.
- Whether the animations are original work, recreations of known loader patterns, or library demos is not stated in the accessible record; several names (Newton's cradle, gooey merge, spirograph) are long-standing loader motifs.
- Metrics at extraction: likes 3,789 / comments 171 / plays 370,413, point-in-time. Duration not returned; the licensed track length is not the Reel length and is not recorded as such.

## F. Implementation Opportunities
- For Tushar's products: adopt the family split as a loader picker for Cradlekin and portfolio surfaces — progress metaphors for uploads/generation, ambient loops for indeterminate waits — with a reduced-motion static fallback per loader.
- Partner Desk PWA: button morph and odometer map directly to submit and sync states; a determinate loader on long operations beats a spinner for trust in a work tool.
- AI agent workflows: generation waits are the modern loading state — a named loader menu with determinate/indeterminate guidance is a reusable spec an agent can pick from by wait type, the same typed-choice shape as Jev categorisation.
- PM workflows: the white-to-black flip is a cheap dark-mode proof; require both-mode previews in design reviews for any animated component.
