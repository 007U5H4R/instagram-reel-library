# Source Independence Report (v2.1.1)

- Reels: 106 · unique creators: 83 · unknown-creator reels: 0
- Content families: 106 (multi-reel families: 0) · independent source clusters (known creators): 83
- Independence states: {'likely-related': 38, 'not-detected-as-related': 68}
- `confirmed-independent` is never auto-assigned: absence of detected similarity is not proof of independence. Singleton families are `not-detected-as-related`; multi-reel families are `likely-related`; missing creator metadata is `unknown-independence` and never counts as an independent cluster.

## Largest creator clusters

- @itssssss_jack: 6 reels
- @builtbyzeroth: 4 reels
- @codewithimrannn: 3 reels
- @wyattfeaster: 3 reels
- @aiwithabhijay: 2 reels
- @ali.builds.things: 2 reels
- @allenbuttsai: 2 reels
- @amanaryaai: 2 reels
- @charles.unemployed: 2 reels
- @code.xr: 2 reels

## Content families (multi-reel only)

- none detected at current thresholds

## Method & uncertainty

Creator = normalised handle from index/metadata (different handles are NOT assumed to be the same person, nor assumed independent). Content families union reels only with a recorded reason: same-creator + title/summary Jaccard ≥0.50; same-creator series markers + similarity ≥0.30; near-duplicate title/caption/transcript Jaccard ≥0.75; or transcript similarity ≥0.50 (repeated demonstration). Three distinct concepts: unique creators, content families, and independent source clusters (connected components over same known creator OR same family; unknown creators form no cluster). Recurrence/confidence use clusters with capped per-creator/family contribution; raw reel counts remain visible. Series/campaign membership without textual similarity is unresolved uncertainty, flagged via `not-detected-as-related`, never upgraded to confirmed independence.
