## A. Executive Summary
A practical anti-detection writing stack: (1) a watermark-remover skill that finds invisible characters (e.g. zero-width spaces), scores AI-styled text and rewrites only when the score is high; (2) a humanizer skill targeting pattern tells, optionally self-built from StoryScope research (University of Maryland + Google DeepMind; 61,608 stories, 10,272 prompts, human vs five AI models) whose finding is that AI fiction over-explains themes and uses tidy single-track plots. Tell Claude to run both on every writing task.

## B. Key Takeaways
- Layer mechanical cleanup (invisible characters) under stylistic cleanup (pattern tells).
- Research-derived tell lists beat intuition; five strongest: 'Not X but Y', one-line closers, deep-sounding sayings, staged run-ups, arguing with no one.
- Caption's honest caveat: pattern removal is not detector-proof; original specifics are the real human signal.

## C. Content Structure
Hook, skill one install/instruct, skill two options (install or build from paper), before/after blog demo, meme beats, links/CTA end card.

## D. Technical Breakdown
Named artefacts: github.com/guillaumemeyer/watermarks-remover, github.com/blader/humanizer, arxiv.org/abs/2604.03136, plus a step-by-step guide at yummyseo.com. Extraction does not include skill internals, licences, or safety review of third-party skills.

## E. Fact Verification
MIXED: star counts (78.3k humanizer, 30.0k watermark remover), paper stats and 'highest rated' are caption claims, plausible but unchecked here. Creator explicitly states ZeroGPT still marked the fixed post 100% AI and no tool can promise a detector score; the video title's 'avoid detection' overpromises relative to its own caption. On their test, zero hidden characters were found.

## F. Implementation Opportunities for Tushar
- Cradlekin/PM writing: run a humanizer pass on blog/LinkedIn drafts, then add Tushar's real numbers and opinions as the caption advises.
- Enterprise AI PM/agents: vet third-party skills before installing (code execution risk); pin versions and review diffs, as with any dependency.
- Partner Desk content: watermark/invisible-character stripping is a sensible hygiene step for AI-drafted partner communications.