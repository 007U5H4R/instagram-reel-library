# Fairsy: skeuomorphic bill-split receipt printer UI concept

## A. Executive Summary
Looping 3D UI concept for "Fairsy", a bill-splitting app imagined as a real desk object: a soft-3D device showing "4 people" with one glowing orange "Split bill" button. One tap prints a paper receipt — "Weekend in Miami" trip expenses (Beach house $288.00, Airport ride $42.50, Coffee run $19.50, Burger night $34.00) totalling $384.00 — the per-person amount rolls to $96.00, a red "SPLIT 4 WAYS" stamp lands, and the button flips to "New split" before the loop resets. Caption frames it as skeuomorphic UI with tactile motion and printer sound, and asks viewers to save it for their next UI animation idea.

## B. Key Takeaways
- The interaction is one tap, three beats: print, roll the total, stamp. Each beat is a physical metaphor (printer, odometer, rubber stamp) mapped onto a computation step.
- Skeuomorphism is doing the communication work: the receipt is both the data display (itemised expenses, total, per-person) and the confirmation artifact, so no separate success screen is needed.
- A single glowing orange button carries the whole flow; state change is shown by relabelling it "New split" rather than navigating away.
- Sound is part of the concept (caption: sound on for the printer), though no dialogue or transcript was returned.

## C. Content Structure
Idle device state ("4 people", orange Split bill button), press, "Printing..." with the receipt emerging item by item, total and per-person amount resolving, red SPLIT 4 WAYS stamp, button relabelled "New split", then reset and loop. No people, no spoken narration in the accessible content; on-screen text is the interface itself.

## D. Technical Breakdown
- Visual style: minimalist computer-generated 3D, soft surfaces, one saturated orange accent against neutral tones, red stamp as the only other strong colour.
- Motion beats: receipt print-out, rolling total to $96.00 each, stamp impact, button state flip, seamless loop reset.
- Data shown: four expense lines, $384.00 total, $96.00 per person for 4 people — arithmetic is internally consistent (288 + 42.50 + 19.50 + 34 = 384; 384 / 4 = 96).
- Tools, implementation and whether this is a working app or a pure concept render are not stated in the accessible content; caption calls it a UI concept.

## E. Fact Verification
- Amounts are internally consistent across on-screen text and stored narrative: items sum to $384.00 and split four ways to $96.00 each.
- "Skeuomorphic UI concept" is the creator's own framing in the caption; no claim of a shipped product is made or verified here.
- No stored transcript was returned and stored narrative reports no dialogue; printer sound is asserted by the caption, not verified from audio.
- Metrics (182 likes, 8,217 plays, 8 comments) are point-in-time at extraction on 2027-01-02.
- Duration not asserted: original-audio length returned as 12000ms is not recorded as exact Reel duration.

## F. Implementation Opportunities
- Partner Desk / fintech UI: receipt-as-confirmation pattern for expense or settlement flows — itemised print-out, rolling per-person total, stamp as success state.
- Reel Library dashboard/portfolio: skeuomorphic soft-3D device with one glowing accent button as a hero interaction specimen; loopable three-beat motion.
- PM workflows: one-tap primary action with state relabel ("New split") instead of navigation; physical metaphors to make a computation feel trustworthy.
- Cradlekin: tactile print/stamp micro-interaction for a parent-facing confirmation moment, adapted to the navy/ivory/gold identity.
