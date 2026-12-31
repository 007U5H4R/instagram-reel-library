# Analysis — Floe cash-flow dashboard: Sankey money flow, accounts and waiting approvals

## A. Executive Summary
@mohammad_ali_121211 walks through Floe, a cash-flow dashboard concept, set to music with no narration. The September view opens with four figures — opening balance, money in (up 12% on August), money out (up 4%) and closing balance — then a Sankey diagram, Where the money went, flows four income sources (Subscriptions, Services, Marketplace, Interest) through an operating account out to six destinations (Payroll, Cloud and tools, Marketing, Tax and fees, Offices, Reserves), with hover tooltips adding judgement: payroll is 39% of costs and over plan, reserves were moved to a 90-day deposit. Below sit four bank accounts with entities, balances and 30-day sparklines, and a Waiting for you panel of three pending approvals; approving one flips it to Approved with an undo confirmation.

## B. Key Takeaways
- The Sankey is the insight, not decoration: sources, one operating account, destinations — the whole month's money story in one diagram.
- Tooltips carry the judgement layer: share of costs, variance to plan, and where reserves went, revealed on hover rather than cluttering the chart.
- Waiting for you turns a reporting dashboard into an action surface: three approvals with amounts, due dates and one-click approve plus undo.
- Accounts are grouped by entity and purpose (main operating, payroll, local costs, deposit), which is how finance teams actually think about balances.
- Month-over-month deltas on money in and out give the headline figures immediate context.

## C. Content Structure
1. Headline figures — opening, in, out, closing for September with August deltas.
2. Sankey — Where the money went, income to operating account to costs and reserves.
3. Hover detail — payroll share and over-plan note; reserves destination.
4. Accounts — four banks, entities, balances, 30-day trends.
5. Waiting for you — three approvals; one approved with undo toast.

## D. Technical Breakdown
- Visualisation: Sankey flow diagram with animated entry and hover tooltips; sparklines for account trends; no chart library or stack is stated.
- Information architecture: summary figures, flow, accounts, actions — reading order moves from what happened to what needs you.
- Interaction details shown: hover states on flow bands, approve button state change, undo in the confirmation.
- Data shown is internally coherent demo data in euros across German and Portuguese entities; no real integration, permissions, audit trail or error state is demonstrated.
- Name discrepancies in the stored record (Floe on screen versus Flow in one narrative; Hetwerk versus Hetzwerk for a vendor) are preserved in provenance.

## E. Fact Verification
- Whether Floe is a shipped product, client work or a concept is unstated; all capabilities are designed screens and unverified.
- Figures appear to be demo data; arithmetic coherence was not independently audited here.
- Less complexity, more financial clarity is a positioning claim; no user evidence is offered.
- Likes 60 / comments 1 / plays 3,548 are point-in-time at extraction. Bio claims about premium design for funded startups and years of experience were not checked.

## F. Implementation Opportunities
- For Tushar's products: a Sankey money-flow view plus a waiting-for-you approval queue is a strong template for any finance or operations surface.
- Partner Desk PWA: approvals with amount, due date, one-click approve and undo map directly onto partner payment workflows.
- AI agent workflows: an agent-prepared cash-flow brief could mirror this structure — headline figures, flow, accounts, then only the items waiting on a human.
- PM workflows: hover-to-reveal judgement (share, variance, destination) is a reusable pattern for keeping dense financial charts readable.
