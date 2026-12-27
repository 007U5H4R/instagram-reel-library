## A. Executive Summary
A pitch for Antialgorithm (github.com/mankidev/antialgorithm per description), a skill that counters model mode-collapse toward the most probable idea by explicitly identifying and rejecting the first, average pick before generating an alternative grounded in the project context.

## B. Key Takeaways
- The core mechanism is anti-anchoring: name the obvious answer first, then forbid it.
- Direction is claimed to be context-aware (based on what is being built), not random novelty.
- Zero workflow change is the selling point: one install command, same prompts.
- Applies beyond code to naming, stories, posters and app design; runs in Claude Code, Codex and Cursor per the clip.

## C. Content Structure
Hook → problem (average first pick, identical outputs) → mechanism (spot it, steer away, creative-director analogy) → install/usage → use cases and tool compatibility → subscribe CTA.

## D. Technical Breakdown
Described as a skill/repo installed with one command into agent coding tools. No code, prompt text, evaluation, or before/after examples are included in the captions or description, so the steering method (instructions, sampling, critique loop) cannot be determined from this extraction.

## E. Fact Verification
- Unverified/marketing: 'fixes average ideas', 'way less average output' and 'work stops blending in' are unmeasured claims with no examples or benchmarks in the clip.
- Unverified: free/open-source status, one-command install and Codex/Cursor compatibility are asserted; check the repo and licence before relying on them.
- No disclosure in the text of any affiliation with the repo author.

## F. Implementation Opportunities
- **Enterprise AI PM:** Useful pattern for enterprise AI ideation features: surface the default answer, then force differentiated options with rationale, while guarding against novelty for its own sake.
- **Cradlekin:** Could help generate less generic episode titles, poster concepts and promo hooks for Cradlekin, with human taste as the final filter.
- **Partner Desk:** Could differentiate partner-facing campaign names and creative concepts from competitor defaults.
- **Agent workflows:** Directly testable: install in a sandbox agent setup, run identical prompts with/without, and compare distinctiveness and usefulness before adopting.
- **PM workflows:** Add an 'anti-average' pass to brainstorming and naming workflows; keep the rejected default visible so stakeholders see what was avoided and why.
