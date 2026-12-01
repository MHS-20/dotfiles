# Latency budgets, laws and compounding

Turning "make it fast" into a number you can check: performance requirements, per-component budgets, Little's and Amdahl's laws, how latency adds up across serial, parallel and quorum steps, and back-of-envelope estimates. Percentile methodology is in `measuring-and-percentiles.md`; SLO/SLA operations are owned by **devops-sre** (`references/slos-and-error-budgets.md`).

Format: **Rule** → *Why* (with numbers) → [source].

Contents: 1. Requirements first · 2. Little's law · 3. Amdahl's law · 4. Compounding · 5. Budgets per component · 6. Human-perception targets · 7. Disagreements

## 1. Requirements first

- **Get a real requirement before optimizing: percentile, latency, load, data size.** "Performance is stated as a requirement far more often than it actually is a requirement": TRW's subsecond requirement cost a $100M design; users were fine with 4 s for 90% of requests, saving ~$70M. [CCo ch. 25]
- **Without traffic data or an SLA, don't optimize random paths; with them, pre-production optimization is not premature.** "Optimizing random paths in code in such a situation is like shooting in the dark"; "When we have enough data that backs up our experiments and hypotheses, optimization is no longer premature." [SMT ch. 5]
- **Record a baseline and a numeric goal before optimizing;** "optimization is a process with diminishing returns", so the goal tells you when to stop. Measure startup, shutdown, response time and throughput as separate goals. [OC ch. 3]
- **Ask what latency you can reasonably expect before measuring.** "Measuring latency and attempting optimizations without understanding the theoretical bounds quickly becomes a wasted effort." Then measure to validate the model. [Lat ch. 2]
- **Describe load parameters with the target** (req/s, read/write ratio, fan-out, data size; average vs extreme cases). [DDIA ch. 1]
- **Write the requirement as a RAER: operation, dataset, latency at a percentile, resource budgets.** Example: "Dataset: "100 tenants having 1000 alerting rules each." Maximum Latency: "2s for 90th percentile"" with 2 CPU cores, 500 MB memory, 1 GB disk. Start with the most-used and most expensive operations; CPU, memory, storage first. For input-dependent work state per-unit goals ("10 * N nanoseconds" on 1 CPU), because "We can always find big enough input that violates any latency goals." [EG ch. 3, 10]
- **If nobody gives a number, propose one.** "If the stakeholder can't give the latency numbers they might expect from your software, just pick a number" — then negotiate; check competitors; the operator persona cares about cost, the user about speed. Without a written spec users come to depend on accidental speed (Hyrum's law). [EG ch. 3]
- **Use the requirement to decide *not* to optimize.** Budget 1 GB / 2 CPU-s / 2 min, measured 2 GB / 1 CPU-s / 1 min → "there is no point in optimizing latency"; fix memory, and spare CPU can buy memory (recompute, compress). If meeting the goal is too costly, estimate the cost of machines or RAM and let stakeholders decide. [EG ch. 3, 10]

## 2. Little's law

- **Use L = C / T to relate in-flight work, throughput and latency.** 1,000 req/s at 50 ms → 50 requests in flight. At 1,000 req/s, 200 in flight → 200 ms average; cap concurrency at 100 → 100 ms, or double throughput → 100 ms. [Lat ch. 2]
- **Arrival rate above service rate grows the queue without bound.** Two tasks per step into one worker: the queue "grows without bounds because work is arriving faster than system concurrency" → bound queues and shed (`async-and-backpressure.md` §6). [Lat ch. 2]
- **Size pools and load tests with it, then add margin.** 10,000 rps at 50 ms average → ~500 concurrent (4 nodes × 125 threads), plus ~1.5× for tail outliers. [SMT ch. 5]
- **Remember it's a model of averages.** Real latency rises with concurrency (context switches, lock serialization, algorithmic effects), so Little's law can underestimate concurrency needs. [Lat ch. 2]

## 3. Amdahl's law

- **Compute the parallel ceiling before parallelizing.** 50% parallel → max 2×, flat after ~8 cores; 95% → useful to ~200 cores. The order endpoint (5 + 15 + 30 ms, only the 15 ms parallel, P = 0.3) tops out at 1.4×. [Lat ch. 2]
- **Attack the serial part first.** Halving a serial 30 ms step beats any core count on the 15 ms parallel step. [Lat ch. 2]

## 4. Compounding

- **Add up serial steps and remove the ones you can.** Serial compounding: DNS before HTTP, parse before route; speed each up or parallelize inside it (SIMD parsing). [Lat ch. 1, 2]
- **Parallel steps cost the slowest one; quorum steps the k-th fastest.** Fan-out amplifies tails (`measuring-and-percentiles.md` §3). [Lat ch. 2]
- **Count every hop's propagation, transmission, processing and queueing time.** Propagation = distance / speed (≈ 1 ns per 30 cm); transmission = size / rate; queueing includes OS scheduling delay after a blocking wait. [Lat ch. 2]
- **Do the numbers for a screen or request end to end.** DWA's 3G model: one call ≈ 300 ms latency + 20 ms server + 200 ms to download 32 KB = 520 ms; a 5-call screen 1.2 s, "above 500 ms, the top end of the acceptable latency range". SDI2's exchange: ~500 µs per network hop, so a multi-hop critical path is milliseconds — the reason to collapse hops when the target is tens of µs. [DWA ch. 10; SDI2 ch. 13]

## 5. Budgets per component

- **Check a requirement's feasibility with napkin math on the worst-case input, then a quick benchmark; assume you're off by up to 3×.** Useful constants (EG app. A, ~x86 Xeon): L1 0.9 ns, L3 20 ns, random 64 B memory read 50 ns, mutex lock/unlock 17 ns, syscall 500 ns, context switch 10 µs, SSD random seek 100 µs, fsync'd SSD write 1 ms; sequential memory 10 GBps vs random 1 GBps. [EG ch. 3, app. A]
- **Use precise (constant-factor) complexity for capacity planning.** "If you know precise complexity, you don't need to measure to know expected resource requirements": 30.4·N bytes → 60.8 MB for 2M ints, confirmed by benchmark. [EG ch. 7]

- **Split the end-to-end target into per-component resource and latency goals.** "Design a performance-oriented architecture, and then set resource goals for individual subsystems, features, and classes": the system becomes predictable, laggards show up early, and explicit goals get met. [CCo ch. 25]
- **If you must optimize during development, optimize to those goals, not to taste.** "specify size and speed goals for features and then optimize to meet the goals as you go along". [CCo ch. 25]
- **Separate the latency-critical path from everything else** (market data, reporting, logging off the matching path); give each flow its own budget and accuracy. [SDI2 ch. 13]
- **Know when a budget needs a different architecture, not tuning.** When post-hoc tuning can't meet the goal, "The problem in such cases isn't inadequate code quality—it's inadequate software architecture" (13th-order polynomial → new hardware + 3rd-order design). [CCo ch. 25]

## 6. Human-perception targets

- **Use perception thresholds for interactive work:** 0.1 s feels immediate, 1 s keeps flow, 10 s feels slow (OC: > 10 s is "time for a coffee break"). Data points: +100 ms page load −7% conversion (Akamai 2017); +1 s −20% engagement (Google 2006); > 3 s loads lose about half of users. [Lat ch. 1; OC ch. 3]
- **For operations that must take long, give feedback instead of optimizing.** "Some things take time, but you need to apply tricks other than low-latency optimizations": progress bars, streaming the first LLM tokens instead of waiting 30 s. [Lat ch. 1]
- **Stop when users can't perceive the difference.** Going from 2 ms to 1 ms on a web response users can't notice is wasted effort. [ACC ch. 5]
- **Hard real-time deadlines are pass/fail; soft real-time tolerates misses** — budget accordingly. [Lat ch. 1; SGS ch. 3]

## 7. Disagreements

| Debate | Positions | Apply |
|---|---|---|
| Design for performance upfront vs tune later | CCo: performance-critical projects are "the minority", address them with upfront design, tune the rest after it works; Latency: placement and data layout decide latency and are hard to change later; EG: "Without clear goals, every optimization is potentially premature." | Decide placement, data model, round trips and algorithms at design time with budgets (cheap now, expensive later); leave code-level tuning until a profiler points at it. |
| Latency vs throughput | Latency ch. 1: pipelining raised throughput 0.6 → 1 load/h but per-item latency 90 → 120 min. | Name the objective per path: interactive paths optimize latency percentiles; batch paths optimize throughput and cost. |
