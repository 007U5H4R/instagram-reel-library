## A. Executive Summary
A workflow tutorial: generic humanizing fails because the model keeps its own tells. Instead, source an explicit tell list (Wikipedia's 'Signs of AI writing'), inspect a draft against it, then persist the rules as a Claude skill so every future caption, post and email avoids em-dash overuse, AI vocabulary, negative parallelisms and rule-of-three cadence by default.

## B. Key Takeaways
- Constraints beat vibes: an enumerated ban-list outperforms 'sound human'.
- Persist rules as a skill rather than re-prompting each chat.
- The tell list is externally sourced (Wikipedia), so it updates independently of the creator.

## C. Content Structure
Failure demo with score, tell-list extraction, draft annotation, skill creation in same chat, before/after outputs, share/follow/comment CTA.

## D. Technical Breakdown
Two prompts: (1) fetch and list patterns from the Wikipedia page; (2) /skill-creator to encode them as SKILL.md rules. Extraction shows rule examples but not the full skill file, model, or whether web access was used live.

## E. Fact Verification
UNVERIFIED/MARKETING: 96%/97%-to-0% 'AI look' figures are illustrative graphics, not a named detector result. Removing tells improves style; it does not guarantee any detector outcome. Wikipedia list contents shown are partial in extraction.

## F. Implementation Opportunities for Tushar
- Cradlekin marketing: a human-voice skill tuned to Tushar's register (brief, warm, direct) for captions and parent-facing copy.
- Enterprise AI PM / Partner Desk: same pattern for agent output style guides: explicit do/don't lists loaded as skills beat per-prompt tone instructions.
- PM practice: keep a personal banned-phrase list for PRDs and stakeholder updates.