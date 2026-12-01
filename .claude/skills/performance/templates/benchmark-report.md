# Benchmark report: <what was compared>

Paste into the PR description or commit next to the benchmark code.

**Question:** e.g. *Does streaming parse cut allocations without raising p99 at 2,000 req/s?*
**Level:** microbenchmark | macrobenchmark | production canary

## Setup
- Code: baseline `<commit>` vs candidate `<commit>`; benchmark source: `<path>` (committed)
- Command (exact, copy-pasteable): `…`
- Inputs: generator/script `<path>`, sizes …, distribution (realistic keys, pathological cases) …
- Machine: CPU model/cores (pinned?), RAM, OS/kernel, runtime/compiler versions, power/turbo, VM type (dedicated?), other load
- Harness: warm-up …, iterations/duration …, repetitions … (≥ 5–10), open-loop rate for load tests …
- Correctness: benchmark asserts results / errors: yes

## Results
| Metric | Baseline | Candidate | Δ | Significance |
|---|---|---|---|---|
| time/op or p50 | | | | p = … (benchstat/CI) |
| p99 / max (load tests) | | | | |
| allocations/op, bytes/op | | | | |
| CPU time, peak RSS/heap (macro) | | | | |
| throughput / error rate | | | | |

- Variance across runs: baseline …%, candidate …% (≤ ~5% to be trusted)
- Plots: eCDF or percentile plot of both versions (attach)

## Interpretation
- Why it's faster (link the profile diff); does the result match napkin math?
- Does the micro result hold at macro level / against the requirement?
- Costs: readability, memory, CPU, dependencies, maintenance (reprofile on toolchain changes)

## Validity checklist
- [ ] Same session, same machine, baseline re-run (no old numbers)
- [ ] Work can't be optimized away; iteration counts sane
- [ ] Realistic data; cold and warm cases where relevant
- [ ] Load generator isolated and not the bottleneck
- [ ] Results expire: re-run before quoting them in future PRs
