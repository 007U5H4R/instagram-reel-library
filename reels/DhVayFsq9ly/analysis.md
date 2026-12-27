## A. Executive Summary
News-style reel about agent-harness hygiene: old rules ('always double-check', 'never skip a step', 'force sub-agents') constrain newer models. Claimed skill commands: prompt-audit (scans CLAUDE.md, skills, system prompts) and harness-audit (flags dead hooks, loops, forced sub-agents), with auto-clean diff removing lines.

## B. Key Takeaways
- Harness debt is real conceptually: rules written for weaker models can hurt stronger ones.
- Audit targets are concrete files: CLAUDE.md, skills, hooks, agent router config.
- Forced sub-agents and verification rituals have cost/latency tradeoffs worth measuring.

## C. Content Structure
Admission hook, anti-pattern graphics, benchmark percentages, terminal demo with flags/diff, social-proof screenshot, comment AUDIT CTA.

## D. Technical Breakdown
No methodology for percentages, model/version, tasks, or whether auto-clean is safe/reversible (git diff shown, backup unstated). Command spelling on-screen varies ('//claude-api:prompt-audit').

## E. Fact Verification
HIGH UNVERIFIED/MARKETING RISK: 'Anthropic admitted', 'free official skill', -80%/+89%/+23-55%/-85%, 25,000 saves, 2.8M views are reel/on-screen assertions not independently verified here; dates (Dec 8 2026, '21 hours ago') are as shown in source. Do not auto-delete harness rules on this basis; verify on claude.dev/blog and Anthropic's official repo first, and review any diff manually.

## F. Implementation Opportunities for Tushar
- Agents/enterprise AI PM: schedule periodic harness audits for Tushar's agent setups; measure cost/accuracy before/after removing a rule, keep version control.
- PM prep: strong interview topic — evals, harness vs model, when verification helps vs hurts.
- Cradlekin/Partner Desk: prune stale prompts in content/demo pipelines, but keep character-lock/safety rules that are intentional constraints, not dead weight.
