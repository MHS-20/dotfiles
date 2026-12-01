# Common performance mistakes

Concrete failures with the story and the fix. Each links to the reference that owns the rule.

Format: **Mistake** → what happened (numbers) → fix → [source].

| # | Mistake | What happened | Fix | Source |
|---|---|---|---|---|
| 1 | Optimizing on a guess | An OS team made a hot loop 10× faster — it was the idle loop; a pointer rewrite of a matrix sum gained nothing (compiler already did it). | Profile first; change one thing; keep it only if measured (`when-not-to-optimize.md` §3). | CCo ch. 25 |
| 2 | Reporting the average | Average 8.1 s "improved" while 9% of operations took 40 s. | Report p50/p95/p99/max from histograms (`measuring-and-percentiles.md` §2). | EG ch. 6 |
| 3 | Averaging percentiles across hosts or windows | Combined p99s don't mean anything. | Merge histograms, then compute percentiles. | DDIA ch. 1 |
| 4 | Closed-loop load test (coordinated omission) | During a GC pause the tool waited, recording one slow request where users would see many. | Open-loop fixed-rate load, or HdrHistogram correction (`measuring-and-percentiles.md` §5). | Lat ch. 2; DDIA ch. 1 |
| 5 | Load generator on the system under test | It competed for CPU and I/O and skewed results. | Separate machines; write results after the run. | Lat ch. 2 |
| 6 | Benchmark optimized away | 0.2344 ns/op popcount — the compiler removed the work; a billion iterations is the tell. | Unpredictable inputs, sink results, sanity-check against expected complexity. | EG ch. 8 |
| 7 | Benchmarking a broken function | A typo'd file name failed fast and looked like a speedup. | Assert correctness in benchmarks. | EG ch. 8 |
| 8 | Comparing against last week's numbers | A heat wave made everything ~10% slower. | Re-run the baseline in the same session; compare statistically. | EG ch. 7 |
| 9 | Trusting a microbenchmark win | A pool cut allocations 50× in a microbenchmark; at macro level no buffering had the lowest max heap. | Confirm with a macrobenchmark against the requirement. | EG ch. 11 |
| 10 | Debug logging left in a loop | One `Log.Write` per iteration: 90% of time; removing it → 10× faster. | Profile; remove debug output on hot paths; logging off the critical path. | RSE ch. 6; CCo ch. 25; SDI2 ch. 13 |
| 11 | Hidden system calls | A base class read the system clock in each of tens of thousands of constructors — as much cost as all other fixes combined. | Know what libraries do; profile syscalls. | CCo ch. 25 |
| 12 | Missing index / N+1 queries | An unindexed table cost 30×; N sequential queries cost N round trips. | Index; batch or join; count round trips per request (`colocation-and-data-placement.md` §3). | CCo ch. 25; Lat ch. 10 |
| 13 | DB in the wrong region | Real-time system ran "on the wrong side of the Atlantic Ocean" (100 ms RTT); tested locally, failed in production. | Measure network baseline in the target environment; colocate. | Lat ch. 3 |
| 14 | Chatty API on mobile | 25 calls in 7 steps on 3G = 4.2 s. | Fewer round trips, persistent connections, compression, caching headers. | DWA ch. 10 |
| 15 | Fan-out without tail control | 1-in-100 slow subrequests with fan-out 100 → 63% of user requests slow. | Fewer legs, hedging for idempotent reads, timeouts with partial results. | Lat ch. 2 |
| 16 | Cache that hides nothing on the tail | 80% hit ratio, 1 s misses → one in five requests still pays 1 s. | Fix the miss path or refresh ahead (`caching.md` §2). | Lat ch. 6 |
| 17 | Cache tested with toy keys | Six test words flattered it; real keys hit cold misses. | Realistic key distributions and cold starts. | SMT ch. 5 |
| 18 | Unbounded concurrency | One goroutine per input line: ~40× slower and 151 MB. | Bounded, sharded workers with enough work each. | EG ch. 10 |
| 19 | Parallelizing without Amdahl | Parallel stream on 10,000 items: 0.030 vs 0.027 ms/op sequential. | Compute the parallel fraction; benchmark. | SMT ch. 5; Lat ch. 2 |
| 20 | Global or long-held lock | Mutex lock+unlock 7 ns alone, ~5 µs with 100 contending threads; convoys behind a slow holder. | Partition, shorten critical sections, then lock-free for proven hot spots. | Lat ch. 8 |
| 21 | Blocking call on an event loop | One sync call stalls every connection on that loop. | Offload blocking work; non-blocking I/O only on the loop. | Lat ch. 9, 10 |
| 22 | Unbounded queues | Queue grows when arrival > service; latency grows with it. | Bound queues, backpressure, shed. | Lat ch. 2, 10 |
| 23 | Goroutine/thread leak | Worker blocked forever on a send after the handler returned; OOM masked by restarts. | Know how every background task stops; wait for it. | EG ch. 11 |
| 24 | Undrained HTTP bodies | Closing without draining blocked connection reuse: 265 ms vs 188 ms drained. | Drain and close bodies; pool connections. | EG ch. 11 |
| 25 | Retained backing arrays | One remaining node kept a 15.8 MB slab alive. | Copy/compact when most elements are gone. | EG ch. 11 |
| 26 | GC tuning instead of allocating less | Soft limit below real usage → GC running nearly continuously (~25% CPU). | Reduce allocations; tune last; soft limit ~90–95% of container. | EG ch. 5, 11 |
| 27 | Column-wise loops over row-major data | Every access page-faulted; row-major ~1000× faster on a small-memory box. | Access memory in layout order; batch for caches. | CCo ch. 25; Lat ch. 7 |
| 28 | Nagle on request/response sockets | Small writes delayed for batching. | `TCP_NODELAY`. | Lat ch. 3 |
| 29 | Scaling out before fixing the code | Thanos compaction: a scheduler/gossip plan vs a few days' redesign that halved time and peak memory. | Make the single-node code efficient first. | EG ch. 1 |
| 30 | Solving the wrong requirement | TRW's subsecond requirement → $100M design; 4 s at 90% was enough (~$70M saved). | Get the real requirement (RAER) before designing. | CCo ch. 25; EG ch. 3 |
| 31 | Hedging a capacity-bound service | Duplicates raise load and everyone's latency. | Hedge only idempotent calls to variance-bound dependencies, delayed and capped. | Lat ch. 10 |
| 32 | Prefetch with side effects | Prefetching emails sent read receipts. | Prefetch only safe reads. | Lat ch. 11 |
| 33 | "Faster" by adding servers, called an efficiency win | Latency dropped, CPU-hours and CO2e rose. | Report cost per request alongside latency. | RSE ch. 6 |
| 34 | Tuned code never re-measured | A new compiler or library version can optimize straightforward code better than the hand-tuned version, or the tuning can block its optimizations. | Re-run benchmarks on toolchain changes; delete tunings that stopped paying. | CCo ch. 25; CCC ch. 16 |
| 35 | Instrumentation that costs more than the code | High-cardinality metrics and full tracing at 100 QPS (> 1,000 spans/s) can cost more than the system. | Bounded labels, sampling, cheap timers. | EG ch. 6; Lat ch. 10 |
| 36 | Optimizer turned off | Code ran "much faster when compiled with optimization turned on". | Check build flags before any tuning. | OC ch. 1 |
| 37 | Benchmarking under a debugger/debug heap | Deque looked 1000× slower than vector. | Benchmark optimized builds outside the debugger. | OC ch. 10 |
| 38 | Flushing output per line | `endl` per line ~5× slower than newline without flush. | Flush once; write in large chunks. | OC ch. 11 |
| 39 | Logging inside a lock | 35–45 updates/s vs 1.25 million without. | Nothing slow inside critical sections. | OC ch. 12 |
| 40 | Thread per tiny task | ~135 µs to start and join a thread. | Thread pool / task queue. | OC ch. 12 |
