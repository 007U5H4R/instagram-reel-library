# Analysis — Your thumb exposes AI apps: 20 mobile mistakes + 6 native iOS rebuild steps (comment MENU)

## A. Executive Summary
@ali.builds.things argues AI builders shrink websites into a phone instead of building mobile apps, and tears down a food-ordering app through a claimed 20 mistakes: Dynamic Island collision, hamburger menu, six cramped tabs, top-right thumb dead zone, web promo banner, raw select/pills, 22px touch targets, nested cards, broken corner math, metadata soup, toast over navigation, web dropdown, back-trap push, eight-field form, dead spinner, blocking modal, static stepper. Even at zero mistakes it "still feels like a template", so six native steps follow: safe-area hero bleed, concentric cards (R_in = R_out - pad) with 3-level hierarchy, 60% thumb-zone bag dock over 4 tabs, 3D recessed bottom sheet (scale 0.90), zero-typing Apple Pay slide-to-pay, Dynamic Island Live Activity.

## B. Key Takeaways
- The diagnostic is ergonomic, not visual: reach, hit areas and safe areas expose web-shrunk apps before styling does.
- Fixing mistakes is necessary but not sufficient — the cleaned template still lacks native behaviours (spring sheets, Live Activity, slide-to-pay morph).
- Concentric corner math is stated as a formula, making one aesthetic judgement checkable.
- Checkout is where web patterns break hardest: typing forms, blocking modals and frozen spinners vs zero-typing payment and non-blocking status.
- The full checklist, playground and build prompt are DM-gated behind commenting MENU; the Reel itself names the mistakes and steps.

## C. Content Structure
1. Hook — your thumb exposes an AI-built app in half a second; AI shrinks websites into an iPhone.
2. Teardown — numbered mistakes in batches, with a "ten fixed, still a website" interlude and a "last five break checkout" escalation.
3. Reframe — zero mistakes, still a template.
4. Rebuild — six native iOS steps demonstrated on the same pizza order.
5. Close — side-by-side, recipe summary (60% thumb reach, concentric corners, spring sheets), comment MENU.

## D. Technical Breakdown
- Format: screen-recorded app teardown/rebuild with numbered cards and spoken narration over licensed music.
- Accessible on-screen labels cover mistakes 01-08 and 11-19; 09, 10 and 20 are not labelled in the returned text, so the full twenty are not independently enumerable from this record.
- Native values stated: 44pt+ targets, 4-tab bar, sheet scale 0.90, 60% thumb reach, corner formula R_in = R_out - pad (caption).
- No code is shown; SwiftUI/Expo/Cursor prompt, playground and checklist are DM-delivered and were not returned or inspected.

## E. Fact Verification
- "AI doesn't build mobile apps" and the half-second exposure claim are rhetorical framing, unverified as general claims about AI builders.
- Which AI tool built the torn-down app, and whether the native version is a working build or a mockup, are unstated; capabilities are demonstrated screens, unverified.
- 60% thumb reach and 30% screen-waste figures are asserted without sources in the accessible record.
- Stored transcript arrived as two overlapping tracks with wording differences; the longer is stored. Metrics: likes 121 / comments 97 / plays 8,760, point-in-time; comments include MENU replies. Duration not returned.

## F. Implementation Opportunities
- For Tushar's products: run the named-mistake checklist against any AI-built mobile screen before release — safe areas, tab count, target sizes, dropdowns, typing fields.
- Partner Desk PWA: even as a PWA, apply thumb-zone placement, 44pt+ targets, bottom-sheet patterns and non-blocking status to partner flows.
- AI agent workflows: encode the six native steps and corner formula into mobile build prompts so agents generate native patterns first time.
- PM workflows: use "clean but still a template" as an acceptance bar — zero defects is not the same as platform-native feel.
