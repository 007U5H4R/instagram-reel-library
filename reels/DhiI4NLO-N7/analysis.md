# Analysis — Dashboard looks expensive because of spacing: 248 sidebar, 32 rows, 16-in/12-between cards

## A. Executive Summary
@tamimalarafat argues a dashboard looks expensive mostly because of spacing, not colour, and proves it with exact numbers from his Tamim Studio mockup: 1440px canvas, 248px sidebar, every row 32px tall, cards with 16px inside and 12px between, one job per colour (blue means answered in sidebar, card and chart), only one task given a border so the starting point is obvious, a three-column grid with one gap, and small parts on the same scale (buttons 32, badges 24, small icons 16; stored narrative adds icons 16/20, radius 8/10, avatars 24/26). The caption adds the diagnostic: messy dashboards use a different gap everywhere — 14 here, 18 there, 23 elsewhere — and the fix is to list every gap you used and cut the list to six numbers or fewer before touching colour.

## B. Key Takeaways
- Inside bigger than outside: 16px card padding against 12px between cards makes each card read as one group — proximity doing the grouping work borders usually do.
- A short spacing scale is the system: the same few numbers everywhere, down to badges and icons, is what reads as expensive.
- One job per colour: blue means answered in every surface, so colour becomes a language instead of decoration.
- Exactly one bordered task creates a single obvious starting point; focus is rationed, not spread.
- The six-number audit is an actionable test any designer can run on their last screen today.

## C. Content Structure
1. Hook — this dashboard looks expensive, but it is mostly just spacing.
2. Sidebar — 248 wide, 32 rows, eyes slide down.
3. Cards — 16 inside, 12 between, same numbers everywhere.
4. Colour — one job each, blue means answered.
5. Focus — only one task gets a border.
6. Zoom out — one clean three-column grid, one gap, small parts on scale.
7. Call to action — save this and check your own spacing today; caption asks readers their card padding.

## D. Technical Breakdown
- Layout tokens stated: canvas 1440, sidebar 248, row height 32, card padding 16, card gap 12, button height 32, badge 24, icon 16 (16/20 in stored narrative), radius 8/10, avatar 24/26.
- The scale is mostly multiples of 4 with deliberate exceptions (248, 26, 10), suggesting a pragmatic token set rather than a strict 8-point grid.
- Semantic colour: a single hue bound to a single state across navigation, cards and charts.
- Emphasis budget: one bordered element per view.
- No framework, token file or responsive behaviour is shown; it is a desktop mockup with demo data and an AI voiceover, inspired by another creator's Reel per the caption.

## E. Fact Verification
- Pixel values are creator-stated and consistent across narration, caption and stored narrative, but were not independently measured from frames.
- Looks expensive is an aesthetic claim, not a usability result; no user testing, task data or before/after comparison is offered.
- Demo data and a mockup mean real-content edge cases (long labels, dense tables, localisation) are untested by this example.
- Likes 334 / comments 8 / plays 22,038 are point-in-time at extraction. Bio role claims were not checked, and a contact detail in the bio was omitted.

## F. Implementation Opportunities
- For Tushar's products: adopt the six-number gap audit as a design-review gate; any screen whose spacing list runs longer gets simplified before visual polish.
- Partner Desk PWA: 16-in/12-between card grouping and one-bordered-task focus translate directly to partner task lists.
- AI agent workflows: give generating agents an explicit spacing token set and one-job-per-colour rule; most AI dashboard slop is inconsistent gaps, exactly as diagnosed here.
- PM workflows: spacing tokens are a cheap, checkable acceptance criterion — list the numbers in the spec and lint designs against them.
