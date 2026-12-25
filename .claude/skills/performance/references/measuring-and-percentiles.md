# Measuring latency and percentiles

What to measure, how to report it (distributions and percentiles, never a lone average), how fan-out turns rare slowness into common slowness, the observer effect and coordinated omission, and how to aggregate and visualize latency. Microbenchmark and profiler methodology is in `benchmarking-and-profiling.md`; dashboards, SLO and alerting mechanics are owned by **devops-sre** (`references/observability.md`, `slos-and-error-budgets.md`, `alerting-and-on-call.md`).

Format: **Rule** → *Why* (with numbers) →. DDIA quotes come from the Notion digest *(digest)*.

Contents: 1. Define what you measure · 2. Distributions, not averages · 3. Tail amplification · 4. Sources of variance · 5. Measuring without lying · 6. Aggregating and visualizing · 7. Disagreements

## 1. Define what you measure

- **Never say "performance" without the dimension, the amount and the workload.** "improved performance" in a changelog is unactionable; say which resource, how much, under what load. Prefer efficiency (resources used) as the primary target — speed is "more fragile" and "less portable" (throttling, noisy neighbours), while the number of DB calls is the same everywhere.
- **Measure latency from the cause the user (or calling system) sees to the effect they observe.** "Latency is the time delay between a cause and its observed effect"; for a page that includes DNS, server, downstream stores and client rendering. "The key to measuring latency is clearly defining what to measure based on what you need to optimize for and controlling the environment accordingly."
- **Say which time you report: service, queueing, or response.** Response time = service time + network + queueing delays; DDIA calls *latency* the time a request waits to be handled *(digest)*, Enberg uses latency for all of it. Mixing them hides queueing: queueing delays "often account for a large part of the response time at high percentiles".
- **Measure on the client side, not only on the server.** Head-of-line blocking makes fast server work look slow to clients waiting behind slow requests — "it is important to measure response times on the client side".
- **Pair latency with throughput and resource use.** Throughput is the actual rate of successful work (bandwidth is only its ceiling); a latency number without the load it was measured at is meaningless (Little's law, `latency-budgets-and-compounding.md` §2).

## 2. Distributions, not averages

- **Judge optimizations by percentiles, not the average.** An optimization made 500 operations faster (5 s) but 50 hit 40 s; the 8.1 s average looked like success while 9% of operations were extremely slow. Never trust a single measurement — take hundreds or thousands.
- **Report p50, p95/p99/p99.9 and max with the sample count — never a lone mean.** The mean "doesn't tell you how many users actually experienced that delay"; average latency is just a throughput figure in disguise; "Minimum and maximum latency also mislead you".
- **Set targets at the percentile your users feel.** Amazon specifies internal services at p99.9 because the slowest requests come from customers with the most data, "the most valuable customers"; it judged p99.99 too expensive — very high percentiles are "easily affected by random events outside of your control".
- **Don't dismiss outliers as noise.** Users hit tail latency "much more often than you'd intuitively think"; a page making several requests has much more than a 50% chance that one exceeds the median.
- **Track tails before going distributed.** An average of 60 ms can hide a p95 of 400 ms; 10 chained 100 ms calls = 1 s.

## 3. Tail amplification

- **Expect fan-out to turn rare slowness into common slowness.** Subrequests that are 10 ms but 1 s one time in 100: with fan-out 100, ~63% of user requests take > 1 s; one in 10,000 slow with fan-out 2,000 still hits ~18% (P(slow) = 1 − (1 − p)^N).
- **When you parallelize, watch component variance:** parallel latency = the slowest task; quorum latency = the k-th fastest (majority).
- **Mitigate tails structurally:** fewer fan-out legs, hedged idempotent requests (`async-and-backpressure.md` §3), timeouts with partial results (distributed-systems `resilience-patterns.md`).

## 4. Sources of variance

- **Know the usual tail suspects and look for them in profiles and traces:** GC pauses and JIT compilation, context switches and scheduling delay, interrupts, page faults and swapping, cache misses (1 / 10 / 100 ns depending on where data is), branch mispredicts, CPU frequency scaling and power saving, SMT siblings, noisy neighbours under virtualization, driver batching, SSD firmware GC, TCP retransmits, queueing.
- **Test with production-like hardware and configuration.** Drivers, firmware and virtualization change latency; "it's often worth testing with the hardware configuration you plan to use in a production environment".
- **Remember latency can *drop* under short load bursts** (CPU boost) and rise in idle periods (frequency scaling, cold caches) — compare runs at the same load.

## 5. Measuring without lying

- **Place timers tightly and record failures too:** start just before the call, stop just after, capture latency before checking errors, label by a bounded error type. Document which latency it is (client total, HTTP server, handler, function) — streamed responses make server-side latency depend on the client. Use base units (seconds) everywhere.
- **Measure CPU time as well as wall time.** CPU time excludes I/O waits and sums across cores; a flat CPU rate pinned at the limit means saturation; low CPU with many CPU-bound workers means they're blocked. Use cycles/instructions to compare algorithms with less noise.
- **Use an open-loop load generator to avoid coordinated omission.** A closed loop (send, wait, send) "coordinates with the system": during a GC pause it records one slow request where real users would see many. Send at a fixed rate and record completions asynchronously, or correct with HdrHistogram given the expected interval. "the load-generating client needs to keep sending requests independently of the response time".
- **Don't drop timeouts from the sample.** A tool that skips timed-out requests removes exactly the tail you're measuring; record them at the timeout value and count them.
- **Isolate the load generator from the system under test.** Same-machine load generators steal CPU, memory and I/O (observer effect); write results to disk after the run, not during it.
- **Fix the environment for reproducibility:** client placement, other processes, configuration, warm-up state.
- **Baseline the network before blaming code** (measure RTT distribution with a fixed-interval probe).

## 6. Aggregating and visualizing

- **Record latency as histograms with exponential buckets up to the timeout** (`0.001 … 100` s); percentiles are only as precise as the buckets. Keep label cardinality low and put per-event detail in logs or traces; tracing has its own cost and sampling bias.
- **Aggregate histograms, never percentiles.** "averaging percentiles, e.g., to reduce the time resolution or to combine data from several machines, is mathematically meaningless—the right way of aggregating response time data is to add the histograms." Use HdrHistogram, t-digest or forward decay for streaming percentiles.
- **Plot distributions:** histograms show the shape and the sparse tail; HdrHistogram percentile plots (25/50/90/99/99.9/99.99 on a logit axis) show the tail; eCDFs answer "What percentage of requests are complete within 100 ms?" and compare two versions on one chart.
- **Compare before/after as distributions** (overlaid eCDFs or percentile tables at equal load), not as two averages.

## 7. Disagreements

| Debate | Positions | Apply |
|---|---|---|
| Which percentile to target | Amazon via DDIA: p99.9, not p99.99; Latency: tails matter at every scale. | Choose the percentile from fan-out and user value: with fan-out N, the backend percentile that matters is roughly 1 − (1 − target)/N. Don't chase p99.99 of single requests unless fan-out or money demands it. |
| What "latency" means | DDIA: waiting time only; Latency: cause-to-effect. | Write the definition next to every number you report (client-observed end-to-end vs server handler time). |
