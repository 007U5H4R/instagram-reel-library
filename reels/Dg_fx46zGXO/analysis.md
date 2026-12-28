# Analysis — Origami pop-up cities: Claude + Artlist MCP + Omni Flash fold workflow

## A. Executive Summary
@aiwithchad (Chad Star) turns four cities — Tokyo, Paris, Rio, Cairo — into origami pop-up books that fold flat to a blank page and pop back up layer by layer, with "zero After Effects". The workflow is two model calls chained through an MCP: in Claude, via the Artlist MCP, GPT Image 2 builds a layered papercraft diorama of the city (Tokyo demo: Mount Fuji, Tokyo Tower, red pagoda, torii gate, cherry blossoms, origami clouds, paper sun, 9:16); that still goes to Omni Flash as the start frame with a fold-flat-then-pop-up image-to-video prompt. The same fold prompt is reused for every city so the set matches, and the prompt ends with "Return exactly to the original scene" so the rebuild lands clean. Full prompts are gated behind comment "ORIGAMI".

## B. Key Takeaways
- Still-first, motion-second: the look is fully locked in one layered papercraft still; the video model is only asked for one named transformation (fold flat → pop up layer by layer), not to invent the scene.
- One reusable motion prompt across subjects: identical fold instruction for Tokyo, Paris, Rio and Cairo is what makes four different landmarks read as one matched set — consistency from prompt reuse, not from a style reference.
- Loop-closure instruction: ending the animation prompt with "Return exactly to the original scene" is the clean-rebuild trick — the end frame is anchored to the start frame, which also makes the clip loopable.
- MCP as the glue: Claude orchestrates image generation through the Artlist MCP rather than the creator switching tools manually; the agent layer is the workflow UI.
- Landmark shorthand per city: 3–5 instantly readable icons per diorama (Eiffel Tower; Christ the Redeemer + Sugarloaf; Pyramids + Sphinx) carry recognition at Reel scale; detail lives in the paper material, not in geographic accuracy.
- Distribution: comment-gated prompt pack ("ORIGAMI") plus save-this-workflow framing; the two core prompts are shown on screen (summarised in this package), the gated pack is the lead magnet.

## C. Content Structure
- Hook: finished pop-up cities, "ORIGAMI POP-UP CITIES", "ZERO After Effects", save-this framing.
- Workflow card: 1 Claude + Artlist MCP, 2 GPT Image 2 → paper city, 3 Omni Flash → fold & pop-up.
- Demonstration: Tokyo built (step 01, image prompt on screen), then folded/popped (step 02, animation prompt on screen).
- Proof of reuse: Paris, Rio, Cairo montage, numbered 02/04–04/04, same workflow.
- Pro tip: "Return exactly to the original scene" for a clean rebuild.
- CTA: comment "ORIGAMI" for the prompts.

## D. Technical Breakdown
- Image stage as stated: GPT Image 2 accessed from Claude via the Artlist MCP; prompt specifies medium (all cut and folded paper), layered pop-up diorama composition, named landmarks, 9:16. Layering in the still is what gives the fold animation separable planes to collapse and rebuild.
- Animation stage as stated: Omni Flash image-to-video with the diorama as start frame; prompt asks for fold-flat into the page, then pop back up layer by layer with intricate paper folding, ending by returning exactly to the original scene.
- No settings, seeds, durations, costs, or failure/retake counts are given; Reel duration was not returned by the connector and segment times in transcript.md are estimated.
- The two on-screen prompts are summarised in visual_analysis.md, not reproduced verbatim; the full prompt pack behind the comment gate was not accessed.

## E. Fact Verification
- "Zero After Effects" and that the clips were produced by exactly this Claude/Artlist MCP → GPT Image 2 → Omni Flash chain are the creator's claims; no process footage, files, or settings shown — unverified.
- Model/tool names (GPT Image 2, Omni Flash, Artlist MCP) are as stated by the creator; availability, naming, and whether the MCP route works as described were not independently verified here.
- Comment-"ORIGAMI" fulfilment (what is sent, whether free) is unverified; treat as a lead magnet. Comment count (~1,301 vs ~603 likes at extraction) is consistent with a comment-gated post, point-in-time and will drift.
- Engagement at extraction (~603 likes, ~1,301 comments, ~27,869 plays, ~10,398 followers) is connector-returned and point-in-time.
- Stored transcript contained duplicated S1/S2 renditions of the same speech; one rendition is stored. No timing in source — segment times are word-count estimates, labelled approximate. No frames committed.

## F. Implementation Opportunities
- Portfolio (navy/ivory/gold origami identity): this is the closest library analogue to Tushar's own style — a layered papercraft still of his journey/world, folded flat and popped back up with the return-to-original-scene anchor, would make a loopable hero clip without hand animation; reuse one fold prompt across scenes (Amex → Quantiphi → Godrej → RailCite/TeachSpark) for a matched set.
- Cradlekin: pop-up-book fold/pop is a gentle, storybook transition device for episode title cards or scene changes; keep character lock — apply the fold to environments/props, not to Snehika's locked design.
- AI-video/agent workflows: adopt the two-call template (lock look in a layered still → one named transformation in image-to-video → end-frame anchor instruction) and MCP-orchestrated generation from Claude instead of manual tool-hopping; test whether the Artlist MCP route is real/accessible before depending on it.
- PM/content: numbered-set format (01/04–04/04), same-prompt reuse as the consistency story, and a pro-tip card are a repeatable Reel structure; verify DM fulfilment before copying the comment gate.
