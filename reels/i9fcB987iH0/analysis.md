## A. Summary
Advisor is presented as model routing inside Claude Code: a cheaper main model does routine work, a stronger model advises on hard moments, and the cheapest tier handles small sub-agent jobs.

## B. Takeaways
- Match model strength to task difficulty instead of defaulting to the strongest model.
- Reserve Opus for plan, stuck-loop debugging and final review.
- Haiku sub-agents for search/rename-style work (examples in description).

## C. Structure
Token-burn hook -> Advisor introduction -> Sonnet/Opus configuration -> when Opus intervenes -> Haiku sub-agents -> limits benefit -> subscribe CTA.

## D. Technical
Named: Claude Code Advisor, Sonnet main, Opus advisor, Haiku sub-agents; docs URLs in description. No settings syntax, pricing, quality comparison or trigger mechanics in captions.

## E. Fact Verification
Based only on extracted automatic captions and the video description/metadata in the staging file; visuals were not directly inspected, so visual observations are caption/description cues at approximate timestamps and on-screen text is not verified. No quantified savings or quality data are given; 'smartest model' and limit benefits are creator claims. Feature availability/plan eligibility should be checked in the linked docs before relying on it.

## F. Implementation Opportunities
- Enterprise AI PM/agents: tiered routing (worker/advisor/scout) is directly applicable to agent cost governance, with escalation triggers and audit of advisor interventions.
- Cradlekin/Partner Desk: use cheap models for search/tagging, strong model for script/strategy review.
- PM: instrument cost per task and rework rate to prove routing does not hurt quality.
