# Source Independence Report (v2.1.1)

- Reels: 186 · unique creators: 141 · unknown-creator reels: 1
- Content families: 184 (multi-reel families: 2) · source clusters: 141 · human-confirmed independent reels: 0
- Independence states: {'likely-related': 73, 'not-detected-as-related': 112, 'unknown-independence': 1}
- `confirmed-independent` is never auto-assigned: absence of detected similarity is not proof of independence. It requires an explicit human approval record in `taxonomy/independence-approvals.json` (approver, reason, evidence, date). Singleton families are `not-detected-as-related`; multi-reel families and same-creator siblings are `likely-related`; missing creator metadata is `unknown-independence` and forms no source cluster.

## Largest source clusters

- @builtbyzeroth: 7 reels
- @itssssss_jack: 6 reels
- @charles.unemployed: 4 reels
- @ali.builds.things: 3 reels
- @codewithimrannn: 3 reels
- @uiximran: 3 reels
- @wyattfeaster: 3 reels
- @aisenseii: 2 reels
- @aiwithabhijay: 2 reels
- @alexmediacrafts: 2 reels

## Content families (multi-reel only)

- FAM-119: DheqiA8s40g, Dhoq31mo_7j
- FAM-128: Dhiad6IKG7b, DhnvGAaKCCh

## Method & uncertainty

Creator = normalised handle from index/metadata (different handles are NOT assumed to be the same person, nor assumed independent). Content families union reels only with a recorded reason: same-creator + title/summary Jaccard ≥0.50; same-creator series markers + similarity ≥0.30; near-duplicate title/caption/transcript Jaccard ≥0.75; or transcript similarity ≥0.50 (repeated demonstration). Three distinct concepts: unique creators, content families, and source clusters (connected components over same known creator OR same content family; unknown creators form no source cluster). One shared calculation (`source_clusters()`) feeds this summary and every technique/pattern metric. Recurrence/confidence count source clusters; raw reel counts remain visible. Series/campaign membership without textual similarity is unresolved uncertainty, flagged via `not-detected-as-related`, never upgraded to confirmed independence.
