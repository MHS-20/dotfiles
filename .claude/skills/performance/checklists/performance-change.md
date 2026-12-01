# Performance change checklist

Use before opening (author) or approving (reviewer) a PR that claims a performance win or touches a hot path. Each item is a yes/no. A "no" on items marked **(block)** blocks the merge.

## Before the change
- [ ] **(block)** There's a written target: operation, dataset/load, percentile + latency, resource budget (RAER), or a cost goal. → `references/latency-budgets-and-compounding.md` §1
- [ ] The target is actually missed today (measured), or this is waste removal that's equally simple and no less readable. → `references/when-not-to-optimize.md` §1–2
- [ ] The hot spot was found with a profile or trace, not a guess; CPU vs off-CPU/wait was checked. → `references/benchmarking-and-profiling.md` §6
- [ ] Higher levels were considered first: requirement, placement/round trips, algorithm/data structure, then code. → `references/when-not-to-optimize.md` §3

## The measurement
- [ ] **(block)** Before and after numbers from the same harness, same machine/session, repeated runs, compared statistically (variance ≤ ~5%). → `benchmarking-and-profiling.md` §3
- [ ] **(block)** Latency reported as a distribution (p50/p95/p99/max + count) at a stated load, not an average. → `references/measuring-and-percentiles.md` §2
- [ ] Load test is open-loop, timeouts counted, generator isolated. → `measuring-and-percentiles.md` §5
- [ ] Benchmark asserts correctness, can't be optimized away, uses realistic data and sizes (incl. pathological). → `benchmarking-and-profiling.md` §2, §4
- [ ] Allocations/memory and CPU time reported alongside latency; no resource got worse unnoticed. → `references/memory-and-allocation.md`, `references/resource-efficiency-and-cost.md`
- [ ] A micro win was confirmed at macro level (or the PR says why that's not needed). → `benchmarking-and-profiling.md` §1
- [ ] Benchmark code, command, inputs and results are committed or linked (`templates/benchmark-report.md`).

## The code
- [ ] Optimization is isolated behind a clear interface, commented with *why* and the measurement, and covered by tests.
- [ ] Refactoring and optimization are separate commits. → `when-not-to-optimize.md` §6
- [ ] No new unbounded queue, cache, concurrency or retained memory; caches have bounds, eviction, invalidation tests and metrics. → `references/caching.md`, `references/async-and-backpressure.md` §6
- [ ] Concurrency changes reviewed for correctness against code-quality `references/concurrency.md`; lock-free code uses a proven library or is isolated and tested under contention.
- [ ] Hedging/speculation/prefetch only on idempotent, side-effect-free operations, with bounded extra load. → `references/predictive-techniques.md`
- [ ] Distributed effects checked (replica lag, partition key in the hot query, cache-loss capacity) with distributed-systems.

## After merge
- [ ] Production metrics (percentiles, CPU, memory, cost per request) watched against the target; regression benchmark or alert in place.
- [ ] The bottleneck was re-measured; stop if the target is met.
