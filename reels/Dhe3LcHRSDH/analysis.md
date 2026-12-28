# Analysis — 36 ways to press a button: micro-interaction specimen grid

## A. Executive Summary
A screen-recorded Reel by @builtbyzeroth (Calvin Moses, creative developer)
showcasing "36 Ways to Press a Button" — MICRO-INTERACTION SPECIMEN /
VOL. 04, credited on screen to @aweo_io. One button is held constant in a
6x6 grid on a light beige background ("one button, 36 reactions"; "Every
cell: the same button, a different reaction") and a cursor moves across the
grid triggering each cell's animation: press/ripple/jelly/magnetic/tilt
feedback, hover fills and sweeps, and stateful patterns (load-to-check,
hold-to-confirm, error shake, confetti, day/night, search expand). No
people or dialogue; licensed music only. The caption (summarised) frames it
as 36 ways to animate a button from subtle feedback to satisfying
micro-interactions, claims 8 open-source libraries can bring them to life,
and gates the resources behind comment "BUTTON".

## B. Key Takeaways
- Specimen-grid format: holding the component constant and varying only the
  reaction turns 36 micro-interactions into a comparable menu — the same
  named-menu pattern as the library's animation-style and rendering-term
  Reels, applied to UI feedback.
- The taxonomy is the content: each cell pairs a plain label with a named
  technique (Press Down, Ripple, Jelly, Magnetic, 3D Tilt, Echo Ring, Fill
  Sweep, Border Draw, Shine, Pixel Fill, Spotlight, Liquid Fill, Text Roll,
  Arrow Slide, Flip, Peel, Tooltip, Gooey Split), so viewers can ask for an
  effect by name instead of describing it.
- Beyond decoration, roughly half the grid is functional state feedback:
  Load to Check, Download, Hold to Confirm, Slide to Unlock, Copied, Error
  Shake, Like Burst, Add to Cart, Send, Delete, Bell Ring, Confetti,
  Day/Night, Play/Pause, Stepper, Share Split, Search Expand, Reactions —
  i.e. confirmation, progress, error, and destructive-action patterns, not
  just hover candy.
- Cursor-as-demo: a visible mouse cursor clicking through the grid proves
  interactivity in a way a static screenshot or autoplaying loop cannot, at
  zero narration cost.
- Distribution is comment-gated ("BUTTON") with a save-for-later prompt;
  the named 36-item list is itself the lead magnet's table of contents.

## C. Content Structure
- Title card in-frame: "36 Ways to Press a Button", MICRO-INTERACTION
  SPECIMEN / VOL. 04, "one button, 36 reactions".
- Body: 6x6 grid; cursor traverses cells, triggering colour fills, ripples,
  tilts, peels, confetti bursts, counter increments (Like Burst at 128),
  and state changes cell by cell.
- Footer line: "Every cell: the same button, a different reaction."
- Caption CTA: comment "BUTTON" for the resources; save for next project.
  Exact per-cell timestamps are unavailable from stored extraction, so the
  sequence above is structural, not timed.

## D. Technical Breakdown
- Press feedback physics: Press Down (scale/translate), Ripple (expanding
  circle from touch point), Jelly (squash-and-stretch spring), Magnetic
  (cursor attraction), 3D Tilt (perspective rotation toward cursor), Echo
  Ring (expanding outline pulse).
- Hover/attention effects: Fill Sweep, Border Draw (SVG stroke animation),
  Shine (gradient sweep), Pixel Fill, Spotlight (radial highlight tracking
  cursor), Liquid Fill (rising wave), Text Roll (label swap), Arrow Slide,
  Flip, Peel (corner fold), Tooltip, Gooey Split (metaball-style division).
- State and outcome feedback: Load to Check (spinner resolving to tick),
  Download (progress), Hold to Confirm and Slide to Unlock (deliberate-
  friction confirmation for consequential actions), Copied, Error Shake,
  Delete, Send, Add to Cart, Bell Ring, Confetti, Like Burst with counter.
- Composite controls: Day/Night toggle, Play/Pause, Stepper, Share Split,
  Search Expand (input grows from icon), Reactions (emoji picker burst).
- Implementation routes implied (not shown): CSS transitions/keyframes and
  transforms for most cells; JS pointer tracking for Magnetic/3D Tilt/
  Spotlight; SVG stroke-dashoffset for Border Draw; canvas or particle
  bursts for Confetti/Like Burst. The caption claims 8 open-source
  libraries cover these, but none are named in the extracted content.

## E. Fact Verification
- "36 ways": consistent with the extracted on-screen text — 36 named cells
  were enumerated from stored on_screen_text. Whether every cell is
  actually triggered on camera (vs merely displayed in the grid) is
  **unverified**; stored narrative says the cursor clicks "various" buttons.
- "8 open-source libraries to bring them to life": **unverified** — no
  library is named in the Reel or caption as extracted; the list sits
  behind the comment gate.
- Authorship: poster is @builtbyzeroth, but the specimen itself is credited
  on screen to @aweo_io (stored narrative also renders it once as
  @AWEIO_IO, likely an extraction typo). Who built the original demo is
  **unverified** from extracted evidence.
- Duration: not returned by the connector; the licensed track length
  (145.7s) is not the Reel duration, so duration is left unstated rather
  than guessed.
- Metrics (~18.3k plays, 299 likes, 16 comments, 3,223 followers) are
  point-in-time at extraction, 2026-12-28.

## F. Implementation Opportunities
- Portfolio (tusharpathak.com): adopt 3–5 named cells (Magnetic, Border
  Draw, Text Roll, Load to Check, Copied) as a reusable button-feedback
  vocabulary so CTAs confirm actions instead of sitting inert; the specimen
  grid itself is a strong "interaction lab" page format.
- Partner Desk PWA / product UI: Hold to Confirm and Slide to Unlock are
  ready-made patterns for destructive or irreversible actions; Error Shake
  + Copied + Load to Check cover form feedback states most MVPs skip.
- Cradlekin: Jelly, Gooey Split, Confetti, and Like Burst suit playful
  parent-facing moments (booking confirmed, caregiver verified) without a
  video model — pure CSS/JS.
- AI agent workflows: named-menu prompting again — "use Liquid Fill on
  hover, Load to Check on submit" is a precise, testable instruction to a
  coding agent, far better than "make the button delightful".
- PM workflows: the 36-cell grid is a prioritisation artefact — pick
  feedback patterns by user moment (confirm, error, progress, delight)
  rather than by novelty, and spec them by name in tickets.
