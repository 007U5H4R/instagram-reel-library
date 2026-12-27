# You can tell when something's written by AI. One line in Claude's settings makes it write like a real human

## A. Summary
A copy-paste tone instruction for Claude's settings, plus where to put it.

## B. Key Takeaways
- Negative constraints do the work: ban buzzwords, corporate jargon, em dashes and press-release register; anchor persona as 'smart friend over coffee'.
- Persistent settings instruction beats repeating tone guidance per prompt.

## C. Structure / Flow
0:00 pain point → 0:03 settings path → 0:11 the exact prompt read out → 0:23 follow CTA.

## D. Technical Details
- Uses Claude account-level custom instructions ('instructions for Claude' in Settings) per captions; no model/version specified.

## E. Fact Verification
- Unverified: That this instruction reliably makes output undetectable/human-sounding — subjective, unverified; exact current settings UI labels may differ.

## F. Implementation Opportunities
- PM/enterprise AI: adapt as a house-style instruction for PRDs, stakeholder updates and interview prep answers; A/B against default output before adopting.
- Cradlekin: variant for parent-facing copy (warm, plain, no jargon) in captions/scripts.
- Agents: template for tone blocks in agent system prompts, with explicit banned-pattern lists.
