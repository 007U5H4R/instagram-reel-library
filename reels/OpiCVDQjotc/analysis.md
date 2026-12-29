# 10 high-craft transitions AI won't do unless you ask: edge glow to ring-to-checkbox

## A. Executive Summary
Charles Liu (@charles.unemployed) names 10 high-craft UI transitions "AI won't do unless you ask", each demoed in a card beside the presenter with a numbered list filling in: edge glow, arc paths, squash and stretch, text morph, stagger, genie effect, icon swap, odometer, icon-to-search-bar, ring-to-checkbox. Sequel to his earlier 10-transitions Short in this library (jjpwTEEsIEE), same format. Title hook: squash and stretch comes from Disney animators in the 1930s.

## B. Key Takeaways
- Prompt vocabulary is the product: ask for transitions by craft name (genie effect, odometer, stagger) rather than describing behaviour.
- Several items are shared-element morphs: icon→search bar, ring→checkbox, text morph (overlapping letters slide, new letters fade), icon swap with blur crossfade.
- Classical animation principles transfer directly to UI: squash and stretch (Disney's 12 rules), arc paths, stagger.
- Loading states as motion opportunities: edge glow (Siri-style) and ring-to-checkbox turn waiting into feedback.

## C. Content Structure
Presenter to camera, title + numbered list top of frame, demo card below, red elapsed timer; ~4s per item, name then one-sentence definition/demo. No comment gate, no code shown; inspiration credits in description (David Feldman, Josh Puckett, Marijana Pavlinić, Jakub Antalik, Emil Kowalski).

## D. Technical Breakdown
- Edge glow: screen-edge gradient glow during loading, Siri reference.
- Arc paths / squash and stretch / stagger: timing-and-spacing fundamentals; stagger = sequential fan-out instead of simultaneous.
- Genie effect: element sucked into its target button, Mac minimize-window analogy.
- Odometer: per-digit roll with motion blur. Icon swap: blur crossfade between icons.
- Morphs preserve identity across states (magnifier→search bar, loading ring→checkbox drawing its own check).

## E. Fact Verification
- Verified from accessible record: 10 named items and definitions (auto-captions), creator, duration 43s, description credits, metrics point-in-time, thumbnail layout/list/timer.
- Historical claim (Disney animators, 1930s; squash and stretch among Disney's 12 rules) is creator-stated and broadly consistent with known animation history, not independently verified here.
- "AI won't do unless you ask" is a framing claim, unverified. Auto-caption normalizations: 'Dizzy'→Disney, 'Autodometer'→Odometer; 'close a postcard' as captioned, possibly misheard.

## F. Implementation Opportunities
- Tushar's products/Partner Desk PWA: ring-to-checkbox and edge glow are directly usable loading/success states; stagger for action menus; odometer for metrics counters.
- AI agent workflows: keep a named-transition vocabulary list in prompts/specs so generated UI includes craft details by default.
- PM workflows: transition names make design-review feedback precise ("add stagger", "genie into the FAB") instead of vague "make it smoother".
