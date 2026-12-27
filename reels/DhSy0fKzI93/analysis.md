## A. Executive Summary
Fast animated promo/explainer: connect GitHub, select repo, Amplify auto-detects framework (narrative says Next.js), builds and deploys globally; PostgreSQL, authentication and Data API included; Friday-evening bad deploy rolled back in one click. Punchline: only missing ingredient is customers.

## B. Key Takeaways
- Consolidation pitch: one vendor/plan for hosting+DB+auth+API vs stitching Vercel+Supabase.
- Rollback story is the concrete reliability hook, not abstract scale.
- Free-tier limits are stated numerically, which makes the claim checkable.

## C. Content Structure
Problem tease (Vercel/Supabase, AWS bill fear), product reveal, deploy demo, backend features, Friday failure/rollback scenario, price reveal with limits, customers joke + comment AWS CTA.

## D. Technical Breakdown
No detail on regions, cold starts, DB size/compute limits, auth providers, API type, custom domains, egress beyond 100 GB, or migration path off Amplify. 'Globally live' mechanism unstated.

## E. Fact Verification
MARKETING/VERIFY BEFORE USE: $0 Basic, 25 apps/2 backends/100 GB/1M requests and pause-not-bill behaviour are creator claims attributed to AWS pricing FAQ/docs in caption; not independently verified here and pricing/terms change. 'Vercel+Supabase ka kaam ek jagah' is equivalence marketing — feature parity not demonstrated. Check current Amplify pricing page and limits before migrating anything.

## F. Implementation Opportunities for Tushar
- Partner Desk PWA / Cradlekin landing: candidate for a cheap prototype deploy if limits verified, especially with auth+Postgres in one place.
- Enterprise AI PM: useful vendor-consolidation framing (TCO, lock-in, rollback) for build-vs-buy discussions; demand limit/overage table.
- Do not move production on a reel; run a throwaway repo, test rollback, auth, and what happens at limit.
