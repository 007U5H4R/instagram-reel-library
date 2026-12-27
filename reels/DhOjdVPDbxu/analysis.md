## A. Executive Summary
The core lesson: match verb strength to intent. Vague asks ('Can you suggest some changes?', 'Make it look premium', 'Add some animations') produce vague or merely suggestive output; specific directives ('Change this function to improve its performance', concrete design instructions) produce action. Over-weighting ('CRITICAL: you MUST') makes Claude overdo it. Slide 1 covers code/formatting/clarity, slide 2 creative direction for video/motion.

## B. Key Takeaways
- Verb choice is an instruction: suggest vs change vs must produce different behaviours.
- Specificity beats intensity — concrete parameters over shouted emphasis.
- Same principle spans code tasks and creative direction.
- Forbidden-words framing makes prompting hygiene memorable.

## C. Content Structure
Shock-image hook slide, Anthropic-guide table, creator-experience table. Full table rows beyond the examples in the extraction are not reproduced here.

## D. Technical Breakdown
No model version, system-prompt context, or measured comparisons. Advice is heuristic; in agentic setups, tool permissions and eval criteria matter as much as phrasing.

## E. Fact Verification
UNVERIFIED: 'straight from Anthropic's own guide' attribution and '4M+ views' are creator claims not checked here; on-screen text extraction was empty, so exact table contents beyond narrative examples cannot be verified. 'Never say' is exaggeration for effect.

## F. Implementation Opportunities for Tushar
- Enterprise AI PM / agents: adopt a prompt style guide for agent tasks — action verb + scope + acceptance criteria, reserve MUST for true constraints, and log which phrasings correlate with rework.
- Cradlekin: replace 'make it premium/cute' with concrete specs (palette, character lock, beat timings, subtitle rules) in every generation brief.
- PM interviews: a crisp story on instruction design as product design for AI features.
