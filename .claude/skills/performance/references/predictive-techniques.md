# Predictive techniques

Doing work before it's asked for: prefetching, optimistic updates, speculative and parallel execution, value prediction, overprovisioning and prewarming. All of them trade resources (and often consistency) for perceived latency, and all of them can make things worse when the prediction misses. Conflict resolution mechanics (LWW, logical clocks, CRDTs, OT) are owned by **distributed-systems** `replication.md`; autoscaling mechanics by **devops-sre** (`references/capacity-and-load-testing.md` §4).

Format: **Rule** → *Why* →.

Contents: 1. When to predict · 2. Prefetching · 3. Optimistic updates · 4. Speculation · 5. Resource prewarming · 6. Disagreements

## 1. When to predict

- **Predict only for latency you can't reduce.** Steps: identify the irreducible operation, define a predictor, start it early so the result is ready. Use these "when you have exhausted all other options".
- **Price the miss before you ship the hit.** A wrong prefetch wastes bandwidth and CPU and "can also displace cached data that is needed and, therefore, cause expensive cache misses"; failed speculation needs rollback; at application level wrong guesses "degrade performance by stealing resources from legitimate requests". Measure hit rate of the predictor and the resources spent on misses.
- **Never prefetch or speculate on requests with side effects.** *Why:* an email client that prefetched messages sent read receipts for mail nobody had opened. Prefetch only safe, idempotent reads.

## 2. Prefetching

- **Start dependent fetches in parallel with work the user already waits on.** Fetch the user's data while authentication runs; compute recommendations during login so they're ready on arrival.
- **Prefer simple pattern-based prefetching (sequential, spatial, stride) before semantic or ML predictors.** Semantic prefetching "can easily become complex and unpredictable"; sequential prefetching with a resident window hides I/O entirely for sequential access but hurts random access.
- **Tell the OS your access pattern.** `fadvise(FADV_SEQUENTIAL)` for aggressive readahead, `FADV_RANDOM` to turn it off; wrong readahead adds latency. Software CPU prefetch hints are "easy to get wrong" — let hardware prefetchers work by keeping access sequential.
- **Tune aggressiveness with data:** too conservative misses opportunities, too aggressive wastes resources.

## 3. Optimistic updates

- **Apply user writes locally and sync in the background when the action is cheap to undo.** Add-to-cart responds instantly from a local shadow write queue merged over the last synced state; sync must be async. Shopping carts tolerate it "as people only pay for items at checkout time".
- **Design the failure path before the happy path.** Make sync operations idempotent (operation IDs, conditional updates, CRDT transitions) so retries are transparent; allow partial application; keep snapshots or invertible commands for rollback; surface real conflicts to a human (two people triaging the same bug differently).
- **State the consistency you're giving up.** Optimistic updates are at best snapshot isolation locally and read committed globally (Enberg's framing); never use them for operations that must not be reversed (payments, irreversible side effects) without a server-confirmed step.

## 4. Speculation

- **Run alternatives in parallel only when doing all of them is cheaper than the latency you save.** Personalized and generic recommendations in parallel, return whichever is ready; "effective when... the cost of executing all the possibilities in parallel is less than that of unspeculative execution".
- **Use value prediction where the guess is safe to show and correct later.** Estimated delivery date shown, then updated; search-as-you-type fetching likely queries.
- **Prefer incremental computation to recomputation.** Maintain materialized views and derived counts incrementally via dependency tracking (update Alice's post count on her insert, not the whole view).

## 5. Resource prewarming

- **Overprovision for spikes you can't provision fast enough for, and pay for it knowingly.** VM/DB provisioning takes seconds to minutes; the reserve must exceed the spike or you still wait; overprovisioning "can be extremely costly" — and idle capacity is energy and CO2e too (`resource-efficiency-and-cost.md`).
- **Prewarm just in time from known patterns** (daily/weekly cycles, launches, campaigns, live signals) instead of permanent headroom.
- **Warm caches and JITs before taking traffic.** Cold caches after deploys and JIT compilation pauses hit the first users; warm-up runs before measurements for the same reason (`benchmarking-and-profiling.md`).

## 6. Disagreements

| Debate | Positions | Apply |
|---|---|---|
| Speculate for latency vs save energy/cost | Latency: speculation and overprovisioning hide latency; RSE: speeding up by adding servers can raise CO2e — "even if it occupies them for less time". | Speculate on the critical user path with a measured hit rate; turn it off where the miss rate makes it mostly waste. Put the extra cost in the design doc. |
