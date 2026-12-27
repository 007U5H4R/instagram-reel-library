## A. Executive Summary
A connector stack pitch covering five capability layers for a business agent: live research (Perplexity), web extraction (Firecrawl), product analytics (PostHog), browser actuation (Playwright), and broad SaaS integration (Composio). The description gates links/setup guide behind a comment.

## B. Key Takeaways
- The stack maps to sense → analyse → act: research/scrape, analytics diagnosis, browser execution, app integration.
- Playwright is positioned for tools with no AI integration, i.e. browser as universal API.
- Composio's value is consolidation: one connector for Gmail/Slack/Notion-type apps vs per-app setup.
- Firecrawl use case is competitive/brand teardown from a single link.

## C. Content Structure
Hook → numbered connectors 1–5, each with a metaphor (research engine, detective, hands) and concrete task → comment-keyword CTA for link and setup guide.

## D. Technical Breakdown
No setup, authentication, pricing, rate-limit, or security/permission detail is given. Capabilities are described at marketing level; actual connector availability in Claude, scopes granted, and data flows are not addressed in the text.

## E. Fact Verification
- Unverified/marketing: 'EVERY business must use', 'breaks down your competitor in seconds' and 'hundreds of apps' are unmeasured claims.
- Unverified/risk: granting browser control and broad app access (Gmail/Slack/Notion) has security and data-governance implications the clip does not mention; verify connector provenance, scopes and pricing before connecting business accounts.
- Marketing mechanic: setup guide withheld behind follow/comment funnel.

## F. Implementation Opportunities
- **Enterprise AI PM:** A capability-layer checklist for enterprise AI agent architecture, to be balanced with identity, permissions, audit and data-residency requirements.
- **Cradlekin:** Research + scraping connectors could support Cradlekin competitor/content research; analytics connector patterns could track funnel drop-off for parent sign-ups.
- **Partner Desk:** PostHog-style drop-off detection and Composio-style integrations are relevant to Partner Desk partner onboarding and comms.
- **Agent workflows:** Directly relevant: evaluate each connector in a sandbox with least-privilege scopes, especially Playwright actuation and Composio breadth, before production use.
- **PM workflows:** Prioritise connectors by workflow pain (research, QA testing, analytics) and define approval gates for actions agents may take in connected apps.
