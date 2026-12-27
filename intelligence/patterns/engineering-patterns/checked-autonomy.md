# PATTERN-AI-003 — Checked Autonomy

Agents act, but humans/adversarial reviewers gate external or consequential actions.

- **Maturity:** emerging · **Review state:** published · **Confidence:** 56 · **Evidence:** inferred (core-evidenced)
- **Recurrence:** 10 reels / 10 creators / 10 independent clusters · **Core reels:** 1 across 1 creator clusters · **Dominant share:** 0.5
- **Discovery:** existing-pattern-matching: 4 techniques, 10 reels / 10 creators / 10 independent clusters, 1 core reels, dominant share 0.5.

## Proof — shared mechanism

- **Human-in-the-Loop Approval Gates** (TECH-AG-003): Agent drafts/prepares; human approves before anything external happens. (trigger: external action → safe automation)
- **Maker/Checker Agent Patterns** (TECH-AI-006): Separate generation from adversarial review (council/personas) to counter sycophancy/errors. (trigger: decision point → checked output)
- **Guardrails & Safety Limits for Agents** (TECH-AG-006): Explicit limits, permission checks and default-off risky capabilities for autonomous agents. (trigger: agent setup → bounded autonomy)
- **Agent Observability & Permission Gates** (TECH-AI-007): Live pane showing model, cost, context, subagents and permission checks during agent runs. (trigger: agent run → visible, controllable agents)

Co-occurrence: 1 core reel(s) evidence ≥2 supporting techniques together: coR_heX82LI

## Differences

- Human gate vs model-vs-model review vs hard limits

## Evidence grouped by core reel (complete in JSON: 6 excerpts across 1 core reels; Markdown may sample per reel)

### Core reel coR_heX82LI

- TECH-AG-006 · analysis.md · A · mentioned · matched `safety`: Observability for agentic coding: make subagent lanes, permission decisions and cost visible in-session, while honestly labelling inferred/encrypted/unavailable signals — plus a self-audit safety check before trusting a third-party mod.
- TECH-AG-006 · index.json · metadata · mentioned · matched `permissions`: DIY Smart Code (131s) reviews FlightDeck, a third-party Claude Code mod loaded for one session via --plugin-dir: a right-docked pane showing main-loop model/effort/permissions/context/cost/limits, subagent swimlanes, and a per-permission-check gate strip — audited by five subagen
- TECH-AI-007 · analysis.md · A · mentioned · matched `observability`: Observability for agentic coding: make subagent lanes, permission decisions and cost visible in-session, while honestly labelling inferred/encrypted/unavailable signals — plus a self-audit safety check before trusting a third-party mod.
- TECH-AI-007 · analysis.md · B-takeaways · inferred · matched `permission gate`: - Permission gate strip is the killer feature for auto mode: every check visible, classified (allowed/classifier/denied), drill-down by type.
- TECH-AI-007 · analysis.md · D-technical · demonstrated · matched `flightdeck`: - Test config per description: Claude Code 2.1.309 on Windows, Sonnet 5.5 (xhigh), auto mode, FlightDeck 0.4.0 at commit 6150b9f; audit clip at 4.4x.
- TECH-AI-007 · index.json · metadata · mentioned · matched `swimlane`: DIY Smart Code (131s) reviews FlightDeck, a third-party Claude Code mod loaded for one session via --plugin-dir: a right-docked pane showing main-loop model/effort/permissions/context/cost/limits, subagent swimlanes, and a per-permission-check gate strip — audited by five subagen

## Source reels

- [5f6LW1V72Do](../../../reels/5f6LW1V72Do/analysis.md)
- [6_MrVEXM06E](../../../reels/6_MrVEXM06E/analysis.md)
- [DhOjdVPDbxu](../../../reels/DhOjdVPDbxu/analysis.md)
- [aq-qxoXvpes](../../../reels/aq-qxoXvpes/analysis.md)
- [cDb-wPq0Iyk](../../../reels/cDb-wPq0Iyk/analysis.md)
- [coR_heX82LI](../../../reels/coR_heX82LI/analysis.md)
- [g9xoKm5DEeU](../../../reels/g9xoKm5DEeU/analysis.md)
- [oDaixpTfUHk](../../../reels/oDaixpTfUHk/analysis.md)
- [qzQT1K8Z0yM](../../../reels/qzQT1K8Z0yM/analysis.md)
- [uIiUlZZdinM](../../../reels/uIiUlZZdinM/analysis.md)
