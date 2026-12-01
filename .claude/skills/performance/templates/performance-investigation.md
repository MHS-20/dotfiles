# Performance investigation: <operation / symptom>

**Author / date:** … · **Status:** investigating | fixed | won't fix (within target)

## 1. Report and triage
- Symptom (who saw what, since when, which version/environment): …
- Is it within the agreed requirement? Supported setup? Duplicate? → if yes, close with reason.
- Real problem vs XY problem: what is the user actually trying to do?

## 2. Requirement (RAER)
| Operation | Dataset / load | Latency target (percentile) | CPU | Memory | Disk / network | Cost |
|---|---|---|---|---|---|---|
| … | e.g. 100 tenants × 1,000 rules; 2,000 req/s | p90 ≤ 2 s | 2 cores | 500 MB | 1 GB | … |

## 3. Baseline (measured)
- Environment (hardware, region, versions, config), load generator (open-loop rate), duration, warm-up: …
- Results: p50 / p95 / p99 / max / count; throughput; error rate; CPU time vs limit; heap/RSS peak; allocations/op.
- Run-to-run variance: …%

## 4. Napkin math
- Expected cost from latency constants and complexity (round trips × RTT, bytes / bandwidth, N × per-item cost): …
- Gap between expected and measured: … (a large gap = waste or a bug)

## 5. Where the time goes
- Metrics → traces → profiles (CPU, off-CPU/wall-clock, heap: allocated vs in-use, lock/block): link the profile files.
- CPU-bound / I/O-bound / waiting? Top contributors with % : …
- Hypotheses, ranked by expected gain × confidence ÷ cost: …

## 6. Attempts (one change each)
| # | Level (system / algorithm / code / OS / hardware) | Change | Result vs baseline (statistical) | Kept? |
|---|---|---|---|---|
| 1 | … | … | p99 −35% (p < 0.05), allocs −80% | yes |

## 7. Outcome
- Final numbers vs requirement; cost per request before/after; side effects on other endpoints and resources.
- What we stopped short of and why (target met / diminishing returns).
- Regression guard added (benchmark in CI, alert, dashboard): …
- Follow-ups and owners: …
