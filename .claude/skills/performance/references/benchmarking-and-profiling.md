# Benchmarking and profiling

How to get numbers you can trust: microbenchmarks, macrobenchmarks and production measurement; noise, variance and statistical comparison; the classic benchmark bugs; profilers (CPU, heap, off-CPU/wall-clock, goroutine/thread), flame graphs and continuous profiling. Latency-distribution methodology (percentiles, coordinated omission) is in `measuring-and-percentiles.md`; production load-testing operations are owned by **devops-sre** (`references/capacity-and-load-testing.md` §6); test design by **testing**.

Format: **Rule** → *Why* (with numbers) → [source]. Go/Rust/Java tool names are examples; the rules are general.

Contents: 1. Which level of benchmark · 2. Writing a microbenchmark · 3. Noise, variance and comparison · 4. Benchmark bugs · 5. Macrobenchmarks · 6. Profiling · 7. Keeping results honest · 8. Disagreements

## 1. Which level of benchmark

- **Use microbenchmarks for relative questions, macrobenchmarks for requirements.** Micro: one function, one process, short (< 5–10 s/op) — answers *A vs B* and *how it scales with input*; it can't check *p95 under one minute* (900 ms on one laptop, 500 ms on another, though A < B holds on both). Macro: the real process, dependencies, load tester and observability — the RAER acceptance test. Production measurement is the most reliable and slowest feedback. [EG ch. 7, 8]
- **Add benchmarks where analysis found a bottleneck, not for coverage.** Microbenchmark the hot spot a profile found; add macrobenchmarks once there's a written requirement; *never chase benchmark coverage*. [EG ch. 7]
- **Don't fall into the microbenchmark rabbit hole.** After a 200× win (400 MB → 2 MB/op), ship and re-measure the system; the bottleneck has probably moved. [EG ch. 7]
- **Estimate first, then benchmark the naive version.** Napkin math on the worst case with ~3× safety, then a quick benchmark: an 8K JPEG estimate of ≥ 1.5 s matched the measured 1.56 s, while memory was over-estimated 3×. [EG ch. 3]

## 2. Writing a microbenchmark

- **Time only the code under test.** Reset the timer after setup, exclude teardown, never use the loop counter as input. Use CPU time, not wall-clock time, for CPU-bound code: "when the system switches from your program to another program, one of your routines will be penalized". [EG ch. 8; CCo ch. 25]
- **Don't time sub-100 ns operations one by one.** A timer read costs ~50–55 ns ("The shorter latency, the more impactful this noise can be"); run many iterations and divide. [EG ch. 6]
- **Know your timer's real resolution and call cost.** A clock that displays ms may tick every 15.6 ms; timer calls cost ns–µs, so a 1 µs activity timed with a 1 µs-latency timer reads as 2 µs. Run each measured loop for ~1 s so resolution and latency errors stay well under 1%, use a monotonic clock, and report new/old ratios, which cancel systematic error. [OC ch. 3]
- **Time both variants in the same run** — day-to-day drift is 0.1–1%, within-run variation much lower. [OC ch. 3]
- **Record allocations next to time.** "There is no point in optimizing latency if our optimization allocates an extreme amount of memory"; in Płotka's experience "the memory allocations cause more problems than CPU usage". [EG ch. 8]
- **Use typical, production-like data in a set separate from correctness tests,** plus known pathological inputs; pick the smallest size that still shows the bottleneck and extrapolate (1M ints 30.5 ms, 2M 78.4 ms → ~29 ns/int → 2 billion ints ≈ 58 s, over a 30 s budget). Table-benchmark several sizes to learn the complexity. [EG ch. 7, 8]
- **Warm up before measuring.** JITs, CPU caches and page caches distort the first runs; harnesses (JMH, Criterion) do warm-up and statistics for you. [EG ch. 7, 8; Lat ch. 7; SGS ch. 3]
- **Pin CPU count and environment to production-like values for concurrent code.** [EG ch. 8]
- **Assert correctness inside the benchmark.** *Why:* a typo'd input file made `Sum` fail fast with "file does not exist"; errors were ignored and the benchmark looked great — "One of the most common mistakes we make in benchmarking is assessing the efficiency of the function that does not provide correct results." Failure paths may be fast or allocate heavily. [EG ch. 8]
- **Wait for all work a benchmark launches.** Not waiting for spawned workers measured only scheduling: 1,860 ns/op vs a real ~2 s/op. [EG ch. 11]

## 3. Noise, variance and comparison

- **Check repeatability first; aim for ≤ 2–5% variance.** "Rule of thumb is a variation of up to 5% is generally acceptable." Runs spread 3.01–6.5 s around 4.05 s aren't accurate; a 19% variance result went in the bin until closing the browser and raising run time 5 s → 15 s brought it to 2%. [EG ch. 7, 8]
- **Stabilize the machine before reaching for statistics** ("Don't Overuse the Statistics"): idle machine (typing in the IDE shifted results 10%), on power, cool, no parallel benchmarks, spare cores and RAM, dedicated non-burstable VMs, not shared free-tier CI runners. [EG ch. 7]
- **Compare runs with a statistical tool over repeated samples, never two numbers by eye.** Run baseline and candidate the same way in the same session, ≥ several repetitions each, and compare with benchstat/Criterion/JMH-style confidence intervals; "Again, don't assume anything. Let the data speak for itself!" [EG ch. 3, 8; Lat ch. 7]
- **Never compare against old results.** A UK heat wave made all code ~10% slower a week later; "Put an expiration date on all benchmark results." Re-run the baseline every time. [EG ch. 7]
- **Expect latency to vary far more than memory or disk use.** A single `a += 4` can take 0.3 ns or 50 ns or ms depending on caches and load; compressible resources are noisy, noncompressible ones stable. [EG ch. 7]
- **Distrust results you can't explain.** "If you can't explain why your code is suddenly quicker or uses fewer resources, you most certainly did something wrong while benchmarking." [EG ch. 7]

## 4. Benchmark bugs

- **Guard against dead-code elimination and constant folding.** A popcount benchmark on a constant reported 0.2344 ns/op — the work was optimized away (real ~1.6 ns). "Every time you see your benchmark making a billion iterations ... you know your benchmark is wrong." Feed unpredictable inputs and sink results — but only where needed ("Don't Put Sinks Everywhere!"). [EG ch. 8]
- **Mix hits and misses, and use real keys.** Linear search looks good on hit-only tests; hashing `char*` by pointer value gave "an excellent test run time and a false sense of accomplishment" because test keys were the table's own pointers. [OC ch. 9]
- **Never benchmark under a debugger or debug heap.** Deque operations looked "a thousand times slower" than vector until rerun outside the debugger. Profile optimized builds — inlining changes what's hot. [OC ch. 7, 10]
- **Remember a hot-cache harness flatters code.** A function run 10,000 times in a loop may run slower inside the whole program, where other work flushes the cache. [OC ch. 2, 4]
- **Make sure the benchmark measures the steady state you care about.** *Example of a bug:* the Latency book's SPSC queue benchmark pushes 128 items once while the consumer pops 128 per iteration, so after the first iteration it mostly times empty-queue pops (reviewer judgment). [Lat ch. 8]
- **Use an open-loop load generator** and don't drop timeouts (`measuring-and-percentiles.md` §5). [Lat ch. 2; DDIA ch. 1]
- **Don't let the load tester be the bottleneck.** An inefficient load client caps throughput; a wall-clock profile once showed the service idle while the load tester was the limit. [EG ch. 8, 9]
- **Don't infer GC cost or peak memory from microbenchmark allocation numbers.** GC runs on its own schedule; 60 MB/op may need 10 MB peak or 120 MB. A pool that cut microbenchmark allocations 3.10 MB → 62 kB/op lost at the macro level, where no buffering had the lowest max heap. [EG ch. 8, 11]
- **Test caches and data structures with realistic key distributions and sizes.** Six test words flattered a cache; 100 random words exposed cold misses. "No, iterating your code 100,000 times might not be a real use case." [SMT ch. 5; CCC ch. 16]
- **Reproduce vendor benchmarks before trusting them.** "The benchmark results themselves don't lie; we might have just measured the wrong thing!"; LSM vs B-tree benchmarks are "often inconclusive" *(digest)* — test your workload. [EG ch. 7; DDIA ch. 3]

## 5. Macrobenchmarks

- **Run the real binary with realistic dependencies (real > faithful fake > simplest fake), a load tester, and the same observability as production; check response correctness.** Pin image versions, set CPU limits, one process per container. [EG ch. 8]
- **Run for minutes, not seconds** (Płotka: 5 min) to see GC, peak memory and several scrape intervals. [EG ch. 8]
- **Read results in order: success rate, latency percentiles, iterations, run-to-run variance;** then CPU time vs limit (saturation vs I/O-bound) and heap/RSS over time (peak, GC lag, leaks). Gauges sampled slower than spikes miss them — use max-over-time. Histogram percentiles are only as precise as the buckets (p90 of 136–160 ms reported as "< 300 ms"). [EG ch. 8]
- **Extend macrobenchmarks into capacity tests:** resources needed for a target RPS at a given p90, with remote dependencies and realistic client locations. [EG ch. 8; SMT ch. 5]
- **Benchmark on production-like hardware and configuration** (drivers, virtualization, firmware differ). [Lat ch. 2]

## 6. Profiling

- **Profile before forming hypotheses.** "Ask questions like what is causing the slowdown or high resource usage in your code only after you have already captured the profiles from your program." Programmers are "notoriously bad at guessing which parts of the code are the primary consumers of the resources". [EG ch. 9; CCo ch. 25]
- **Narrow down top-down:** metrics → logs → traces to find the slow operation and process, then a profiler for the line. Separate symptoms (OOM) from causes (slow dependency). [EG ch. 9]
- **Check whether the work is CPU-, I/O- or wait-bound before optimizing CPU.** A CPU profile misses off-CPU time: a 20 s request waiting 19 s on the database needs a database fix. Use wall-clock/off-CPU, block and mutex profiles or tracing; file reads were 10% of CPU but ~50% of wall time. [EG ch. 9, 10]
- **Know what each profile measures and how it samples.** CPU profiles sample (~100 Hz); heap profiles sample (e.g. every 512 KB); the top consumer stays on top at any rate, but absolute numbers are approximate. [EG ch. 9]
- **Use the right heap view for the question:** total allocated bytes (GC pressure, historical allocators), allocation count (latency from frequent small allocations), in-use bytes (peak, leaks), in-use objects (GC mark work). A heap profile shows who allocated, not who retains. [EG ch. 9]
- **Read flame graphs by width only.** Width = share of samples, height = stack depth, colour and order mean nothing; many narrow towers together can be the real cost; cumulative values show expensive flows, flat values show the line to fix. [EG ch. 9; Lat ch. 7]
- **Keep profiling cheap enough to leave on.** Expose profiling endpoints in long-running services; run continuous profiling (e.g. 1-min intervals, one replica of many, ≤ 5% CPU overhead) so you can inspect the spike or the OOM after the restart. Diff profiles before/after a change. [EG ch. 9]
- **Use a profiler routinely, not only in emergencies.** A profiler found a leftover debug `Log.Write` in a loop (90% of time, 10× slowdown) in minutes; "profilers are one of the least appreciated tools for software engineers". [RSE ch. 6]
- **Share profiles as files or links, not screenshots.** [EG ch. 9]

## 7. Keeping results honest

- **Commit the benchmark with the code, the exact command, input generator and notes;** a PR saying "30% faster" without them can't be reviewed and the next regression slips in. Use the template in `templates/benchmark-report.md`. [EG ch. 8]
- **One optimization per iteration, one commit per attempt, version the benchmark too, script the runs.** Płotka once discarded a good optimization after benchmarking the wrong code. [EG ch. 7]
- **Add timing tests to the suite** "to ensure that changes do not rob performance". [OC ch. 8]
- **Guard optimizations against regressions** with benchmarks in CI or periodic macro runs; efficiency decays as code, OS and hardware change. [EG ch. 3, 7]
- **Re-run after toolchain upgrades.** Tuned code can become slower than straightforward code under a new compiler. [CCo ch. 25]

## 8. Disagreements

| Debate | Positions | Apply |
|---|---|---|
| Value of microbenchmarks | OC: deliberately unstatistical — "Accepting only large changes in performance frees the developer from worrying about methodology", averages only; EG: essential for fast A/B and complexity, misleading about GC/peak memory and system effects; CCo: micro-differences needing 100M runs may not matter; Latency: Criterion + flame graph loop is "the keys to success". | Microbenchmark the hot spot a profile found, compare statistically, then confirm at macro level against the requirement before claiming a win. OC's *only big changes* shortcut is fine for 2× wins, not for the 5–15% claims most PRs make. |
| Mean vs percentiles in benchmarks | EG: mean is OK for microbenchmarks (harness default), "too naive" for systems. | Microbenchmarks: mean ± CI over repeated runs is fine. Load tests and production: percentiles from histograms. |
