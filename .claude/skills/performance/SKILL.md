---
name: performance
description: "Make code and systems fast and efficient enough, with evidence: set latency/throughput/resource requirements (percentile + load + budget), measure distributions not averages (tail latency, fan-out, coordinated omission, histograms), benchmark and profile correctly (micro vs macro, warm-up, variance, statistical comparison, dead-code elimination, CPU/heap/off-CPU profiles, flame graphs), and optimize in order: requirements, placement and round trips, algorithms and data structures, eliminating work (serialization, syscalls, copies), caching, memory and allocation (GC, pooling, leaks, locality), concurrency costs (contention, lock-free), async/batching/backpressure, prediction (prefetch, hedging, speculation), cost and energy. Use for slow endpoints, high p99, memory growth, CPU or cost spikes, perf PRs, benchmark claims, is-this-premature-optimization questions. Not for correctness of replication/caching under failure (distributed-systems), race safety (code-quality), SLO/alerting/autoscaling (devops-sre)."
---

# Performance

The standard in one sentence: **state the target (operation, load, percentile, resource budget), measure the distribution before and after with a method you'd defend in review, find the bottleneck with profiles rather than guesses, fix it at the highest level that works (requirement → placement → algorithm → code), keep every optimization that earns its complexity and revert the rest, and stop when the target is met.** [CCo ch. 25; EG ch. 3; Lat ch. 2]

Bar: a strict senior reviewer at a top company. Numbers come with percentiles, load, variance and environment; benchmarks are open-loop, warmed up, correct and compared statistically; cost per request and memory are reported with latency. No dogma either way: *premature optimization is the root of all evil* doesn't excuse N+1 queries or a database on the wrong continent, and *make it fast* doesn't excuse unmeasured, unreadable tuning.

## When this applies

- A slow endpoint, page, job or query; high p99 or timeouts; throughput or capacity limits; CPU, memory or cloud-cost growth; OOMs.
- A PR or design that claims a speedup, adds a cache, a pool, concurrency or a lock-free structure, or touches a hot path.
- Setting latency/resource requirements or budgets; capacity estimates; benchmark or load-test design; reading profiles.
- *Is this premature optimization?* debates.

Not for: whether replication/caching stays correct under failure, cache-loss capacity, retries/timeouts as resilience (**distributed-systems**); race safety, lock ordering, memory-ordering correctness (**code-quality**); SLOs, alerting, autoscaling and production load-test operations (**devops-sre**); architecture trade-off process and ADRs (**design-decisions**); test design (**testing**). Language-specific tuning (Go runtime, JVM flags, C++ move semantics) appears as notes only.

## Core rules

1. **No target, no optimization.** Write the requirement as operation + dataset/load + latency at a percentile + CPU/memory/cost budget; get or propose a number; use it to decide *not* to optimize. [EG ch. 3; CCo ch. 25; SMT ch. 5] → `references/latency-budgets-and-compounding.md`
2. **Latency is a distribution.** Report p50/p95/p99/max with count and load; never a lone average; aggregate histograms, never percentiles; measure client-side. [Lat ch. 2; DDIA ch. 1; EG ch. 6] → `references/measuring-and-percentiles.md`
3. **Fan-out multiplies tails.** P(slow) = 1 − (1 − p)^N: 1% slow legs × 100 legs ≈ 63% slow requests; cut legs, hedge idempotent reads, bound with timeouts. [Lat ch. 2, 10; DDIA ch. 1] → `measuring-and-percentiles.md` §3
4. **Do the napkin math first.** Latency constants, round trips × RTT, Little's law (in-flight = rate × latency), Amdahl's ceiling; a big gap between estimate and measurement means waste or a bug. [Lat ch. 1–2; EG ch. 3, 7, app. A] → `latency-budgets-and-compounding.md`
5. **Measure honestly.** Open-loop load (no coordinated omission), isolated generator, timeouts counted, production-like hardware and data, warm-up, repeated runs with ≤ ~5% variance, statistical comparison against a baseline re-run in the same session. [Lat ch. 2; EG ch. 7–8; CCo ch. 25; OC ch. 3] → `references/benchmarking-and-profiling.md`
6. **Profile before you hypothesize.** CPU *and* off-CPU/wall-clock, heap allocated vs in-use; read flame graphs by width; most time sits in a few percent of the code. [EG ch. 9; CCo ch. 25; RSE ch. 6] → `benchmarking-and-profiling.md` §6
7. **Fix at the highest level that works.** Requirement → placement/round trips → algorithm/data structure → code → OS/hardware; one level and one change per iteration; keep it only if measured, else revert. [CCo ch. 25; EG ch. 3; OC ch. 1, 5; Fowler ch. 2] → `references/when-not-to-optimize.md` §3
8. **Distance beats code.** Put compute next to its data and users; count round trips; kill N+1s; pool connections; `TCP_NODELAY` for request/response. [Lat ch. 3; DWA ch. 10; BM ch. 4] → `references/colocation-and-data-placement.md`
9. **The fastest work is no work.** Remove hidden work (debug logs, syscalls, copies, serialization, re-validation), fix complexity, then constants; precompute what can be stale. [Lat ch. 7; EG ch. 10–11; OC ch. 7–11; CCo ch. 25–26] → `references/eliminating-work.md`
10. **Cache with evidence, and fix the miss path.** Size to the working set, coordinate concurrent misses, bound and evict, test invalidation; the miss path still sets p99. [Lat ch. 6; CCC ch. 16; SMT ch. 5] → `references/caching.md`
11. **Allocate less before tuning the runtime.** Pre-allocate, avoid copies, stream with fixed buffers, contiguous data; pools only when profiles show allocation rate; GC tuning last; know how every background task stops. [EG ch. 5, 10–11; OC ch. 1, 6, 13; Lat ch. 7] → `references/memory-and-allocation.md`
12. **Remove sharing before optimizing locks.** Partition, shorten critical sections, add bounded concurrency last with enough work per task; lock-free only for proven hot spots, from a proven library. [Lat ch. 5, 8; EG ch. 4, 10; OC ch. 12; SMT ch. 1] → `references/concurrency-and-wait-free.md`
13. **Hide what you can't remove, with bounds.** Async for overlapping I/O, batching to the latency budget, never block an event loop, bounded queues and backpressure; prefetch/speculate/hedge only idempotent, side-effect-free work with a measured hit rate. [Lat ch. 10–11] → `references/async-and-backpressure.md`, `references/predictive-techniques.md`
14. **Efficiency is cost.** Rank work by rate × cost per request; report CPU, memory and cost per request with latency; faster via more servers isn't more efficient; buy hardware when it's cheaper and the software is in-house. [SMT ch. 5; RSE ch. 6; EG ch. 1; CCo ch. 25] → `references/resource-efficiency-and-cost.md`
15. **Neither *never optimize* nor *always fast*.** Equally simple and more efficient is the default, not premature; design-level choices (placement, data model, algorithm class) are made early; micro-tuning waits for a profile and stays isolated, tested and commented. [EG ch. 1, 3; PoSD ch. 20; ACC ch. 5; CCo ch. 25] → `when-not-to-optimize.md`

## Workflow

1. **Frame.** What's slow or expensive, for whom, at what load? Write the requirement (`templates/performance-investigation.md` §2). Within budget or unsupported setup → stop.
2. **Estimate.** Napkin math from latency constants, round trips, complexity, Little/Amdahl (`latency-budgets-and-compounding.md`).
3. **Baseline.** Measure the distribution end to end, open-loop, in a production-like environment; CPU time, memory, cost (`measuring-and-percentiles.md`).
4. **Locate.** Metrics → traces → profiles; CPU vs waiting; heap allocated vs in-use (`benchmarking-and-profiling.md`).
5. **Choose the level.** Requirement, placement/round trips, algorithm/data structure, caching, memory, concurrency, async/prediction, code, OS/hardware — highest first (reference files below).
6. **Change one thing, measure, keep or revert.** Microbenchmark the hot spot, compare statistically; confirm at macro level against the requirement.
7. **Stop at the target**; add a regression guard; write it up (`templates/benchmark-report.md`).
8. **Review** with `checklists/performance-change.md` and `references/common-mistakes.md`.

Reviewing a perf PR or design: blockers are no target, single-run or averaged numbers, closed-loop load tests, benchmarks that can't fail or can be optimized away, unbounded queues/caches/concurrency, and unmeasured complexity on hot paths. Design-level inefficiencies (N+1, chatty APIs, wrong region, O(n²) on unbounded input) are flagged even without a profile.

## Disagreements map (each has an Apply line)

| Debate | Where |
|---|---|
| Knuth's quote as policy; upfront vs later; readable-but-slower | `when-not-to-optimize.md` §7 |
| Design for performance upfront vs tune later; latency vs throughput | `latency-budgets-and-compounding.md` §7 |
| Which percentile to target; what "latency" means | `measuring-and-percentiles.md` §7 |
| Value of microbenchmarks; mean vs percentiles in benchmarks | `benchmarking-and-profiling.md` §8 |
| Cache early vs with evidence; default eviction policy | `caching.md` §7 |
| Is micro-tuning still relevant; readability vs speed | `eliminating-work.md` §7 |
| Add RAM or fix; pools | `memory-and-allocation.md` §8 |
| Wait-free vs locks; more threads = faster? | `concurrency-and-wait-free.md` §6 |
| Thread pool vs thread-per-core; hedging | `async-and-backpressure.md` §8 |
| Speculation vs energy/cost | `predictive-techniques.md` §6 |
| Hardware is cheap vs efficiency; latency vs energy | `resource-efficiency-and-cost.md` §6 |
| Scale up vs out; embedded vs client–server DB | `colocation-and-data-placement.md` §7 |

## References (load on demand)

| Topic | File |
|---|---|
| Requirements (RAER), Little's and Amdahl's laws, compounding, budgets, napkin numbers, perception thresholds | `references/latency-budgets-and-compounding.md` |
| What to measure, percentiles, tail amplification, variance sources, coordinated omission, histograms/eCDF | `references/measuring-and-percentiles.md` |
| Micro/macro benchmarks, noise and statistics, benchmark bugs, profilers, flame graphs, continuous profiling | `references/benchmarking-and-profiling.md` |
| Placement, network distance, round trips, replication/partitioning latency, NUMA, kernel bypass | `references/colocation-and-data-placement.md` |
| Hidden work, algorithms and data structures, serialization, syscalls, precomputation, code-tuning catalog | `references/eliminating-work.md` |
| Cache value, hit ratio and miss tail, strategies, eviction/TTL, memoization, testing caches | `references/caching.md` |
| Allocation, copies, pools, layout/locality, GC, paging, leaks | `references/memory-and-allocation.md` |
| Lock costs, convoys, progress guarantees, lock-free, Amdahl in practice, isolation-level latency | `references/concurrency-and-wait-free.md` |
| Async I/O, batching, hedging, pools, thread-per-core, deferral, backpressure, async metrics | `references/async-and-backpressure.md` |
| Prefetching, optimistic updates, speculation, prewarming | `references/predictive-techniques.md` |
| Cost per request, capacity management, energy/carbon, hardware vs engineering | `references/resource-efficiency-and-cost.md` |
| Premature vs naturally efficient, the optimization loop, readability cost, when to stop | `references/when-not-to-optimize.md` |
| Catalog of failures with fixes | `references/common-mistakes.md` |
| Perf PR / change checklist | `checklists/performance-change.md` |
| Investigation write-up; benchmark report | `templates/performance-investigation.md`, `templates/benchmark-report.md` |
| Worked examples | `examples/worked-examples.md` |
| Book tags, chapters read, skipped items with owners, source issues | `sources.md` |

## Related skills

- **distributed-systems**: correctness of replication, partitioning and caches under failure; retries, timeouts, bulkheads, load shedding; cache-loss capacity (`resilience-patterns.md`, `replication.md`, `partitioning.md`).
- **code-quality**: race safety and synchronization correctness (`concurrency.md`); *be naturally efficient* everyday rules (`pragmatic-principles.md`).
- **refactoring**: keep refactoring and optimization separate; refactoring makes code tunable (`safe-process.md`).
- **design-decisions**: performance as an architecture characteristic, trade-off tables, ADRs for performance-driven designs.
- **devops-sre**: SLOs (`references/slos-and-error-budgets.md`), alerting (`references/alerting-and-on-call.md`), dashboards (`references/observability.md` §8), autoscaling and production load testing (`references/capacity-and-load-testing.md` §4, §6), canaries (`references/deployment-strategies-and-release-safety.md` §4).
- **testing**: test design for benchmarks' correctness checks and performance regression tests.
