# Async, batching and backpressure

Hiding latency you can't remove: overlapping I/O, batching, hedging, deferring work, resource pools, thread-per-core, and the backpressure that keeps all of it from melting down. Retry policy, timeouts, deadlines, idempotency mechanics, bulkheads and load shedding as *resilience* are owned by **distributed-systems** (`service-communication.md` §4, `resilience-patterns.md`); tracing and alerting mechanics by **devops-sre** (`references/observability.md` §6, `alerting-and-on-call.md`).

Format: **Rule** → *Why* (with numbers) → [source].

Contents: 1. When async helps · 2. Overlap, parallelize, batch · 3. Hedging · 4. Pools and threading models · 5. Deferring work · 6. Backpressure and queues · 7. Measuring async systems · 8. Disagreements

## 1. When async helps

- **Reduce latency first; hide it only when you can't.** Async and prediction are for "when you've exhausted latency optimization methods or have run into constraints in your system architecture" (hardware limits, third-party systems). [Lat ch. 10]
- **Async helps only when work can overlap.** "if your I/O can't run in parallel, using asynchronous processing won't help but could instead make things run slower because managing async tasks adds extra work for the system." Concurrency "can even result in worse latency due to the various types of overhead". [Lat ch. 9, 10]
- **Never block an event loop thread.** "The handle_event function ... cannot block because that would prevent the event loop from processing other events." One blocking call (sync DB driver, file read, DNS, CPU-heavy JSON) stalls every connection on that loop. Offload blocking work to a separate pool. [Lat ch. 9, 10]
- **Count the hidden costs of futures.** Futures are often heap-allocated (many small allocations), each holds state, and many tiny tasks add "lots of synchronization overhead unless it's combined with data partitioning". [Lat ch. 9]

## 2. Overlap, parallelize, batch

- **Fan out independent calls in parallel.** A product page's specs, inventory, pricing and reviews in parallel cost the slowest call plus coordination "instead of the sum". 10 independent 10 ms waits: 129.8 ms sequential vs 12.9 ms concurrent. Mind the fan-out tail (`measuring-and-percentiles.md` §3). [Lat ch. 9]
- **Batch requests to amortize round trips; don't batch responses the caller is waiting on.** A DB RTT is "two-digit milliseconds even in fast configurations"; batching requests hides it, but batching responses makes each caller wait for the whole batch — tune batch size to the latency budget. "Small I/O is an enemy of high throughput." [Lat ch. 10; SDI2 ch. 4]
- **Know that batching and pipelining trade latency for throughput.** Laundry: serial 90 min per load at 0.6 loads/h; pipelined 120 min per load at 1 load/h. Drivers and Nagle batch for throughput "at the cost of individual request latency". Decide which you're optimizing. [Lat ch. 1, 2, 3]
- **Use buffered I/O and let readahead work for sequential access** (fewer syscalls). [Lat ch. 10, 11]
- **Treat mmap as a convenience, not a free speedup.** Page faults give "tail latency, which is very hard to eliminate", it gets worse than read() when the working set exceeds memory or readahead mismatches the access pattern, and async write-back risks consistency on crash. [Lat ch. 10]

## 3. Hedging

- **Hedge only idempotent requests to dependencies with uncontrollable latency variance.** Send a duplicate, use the first response. Costs: "the more load you put on the service, the more you potentially make latency even worse"; worth it "if latency variation comes from the network or other external factors and service capacity is not an issue"; payments are not idempotent. [Lat ch. 10]
- **Bound the extra load** (reviewer judgment): send the hedge only after the p95 of the primary has elapsed, cap hedges to a few % of traffic, and cancel the loser. Decide up front whether a fast *failure* wins or you wait for a success. [Lat ch. 10]

## 4. Pools and threading models

- **Move blocking I/O and its parsing to its own thread**, and let a woken worker drain several items before sleeping. [OC ch. 5, 12]
- **Pool expensive resources: threads, buffers, connections.** Connection setup = DNS + TCP + TLS; a fixed-size pool also caps load on the database. "the application must manage the number of concurrent queries it sends to avoid overwhelming the database." [Lat ch. 10]
- **Size thread pools from measurement, not guesses.** Too few underuse the CPU, too many add context switches and memory; Little's law gives the in-flight count (`latency-budgets-and-compounding.md` §2). Watch for all threads busy while queues grow. [Lat ch. 2, 10]
- **Prefer thread-per-core with async I/O for very low latency, thread pools for blocking I/O.** Thread-per-core (Seastar/ScyllaDB) keeps caches hot and removes context switches but "requires that all operations be nonblocking because any blocking operation would stall the entire core". [Lat ch. 7, 10]
- **Use kernel threads for parallelism and cheaper user-space concurrency for waiting.** Context switches cost hundreds of ns directly and over a µs with cache effects; fibers/coroutines switch in user space. Fibers are cooperative: "A buggy fiber can monopolize the CPU". [Lat ch. 9]
- **Pool memory for hot-path allocations** with care for sizing: one exhausted pool beside an idle one wastes memory (`memory-and-allocation.md` §3). [Lat ch. 10]

## 5. Deferring work

- **Take non-critical work off the request path.** Show the post now; update engagement metrics later; confirm the order now, reconcile inventory off-peak. Deferral "might be moving latency spikes to a different point in time", so schedule it. [Lat ch. 10]
- **Use priority queues with aging.** Without aging, low-priority work starves. [Lat ch. 10]
- **Tune work-stealing task granularity.** "too–fine-grained tasks increase stealing overhead, while too–coarse-grained tasks limit loadbalancing opportunities". [Lat ch. 10]

## 6. Backpressure and queues

- **Bound every queue and propagate backpressure to the producer.** "uncontrolled async execution can overwhelm system resources and increase latency". Unbounded queues turn overload into unbounded latency (Little's law: the queue "grows without bounds because work is arriving faster" than it is served). [Lat ch. 2, 10]
- **Bound producer queues and block the producer when full.** Unbounded queues let a fast producer steal CPU and allocator time, exhaust memory and lengthen recovery; "The queue only needs to be big enough to smooth any variation in the consumer's performance." Avoid thundering herds and convoys (waking every waiter for one item). [OC ch. 12]
- **Size buffers for the latency budget, not for the worst spike.** "Large buffers help with spikes in the load, but they increase latency—small buffers reduce latency, but they mean you may have to drop work". [Lat ch. 10]
- **Let TCP do backpressure: don't read from a socket you can't serve.** If the server keeps `recv()`-ing into an internal queue, the transmission window never tells the sender to slow down. [Lat ch. 10]
- **Keep dropping and rate limiting as the last safety valve, set from measured capacity.** Dropping "pushes a lot of complexity to the client" but prevents collapse; rate limits need known capacity and client concurrency. Shedding/limit policy design → distributed-systems `resilience-patterns.md` §2. [Lat ch. 10]

## 7. Measuring async systems

- **Split latency into queue wait, processing and dependency wait.** "track queue-waiting time, processing time, and any time spent waiting for external resources separately" — an end-to-end number alone can't tell a saturated pool from a slow dependency. [Lat ch. 10]
- **Watch concurrency signals:** active tasks, pool utilization, queue depth, work-stealing rate, retries, errors by class. [Lat ch. 10]
- **Keep instrumentation cheap.** "If you don't pay attention to making your metrics efficient and low latency, you may ruin your system latency with your instrumentation." [Lat ch. 10]
- **Propagate a trace ID across async hops** (mechanics → devops-sre `references/observability.md` §6). [Lat ch. 10]

## 8. Disagreements

| Debate | Positions | Apply |
|---|---|---|
| Thread pool vs thread-per-core | Latency: thread-per-core "whenever possible" for low latency. | Thread-per-core only when the whole stack is non-blocking and the team can keep it so; otherwise a measured thread pool. A single blocking call in thread-per-core is a latency incident. |
| Hedging | Latency: powerful for tail latency. | Only for idempotent calls, delayed (after ~p95), capped and cancelled; never when the dependency is capacity-bound — hedging a saturated service raises everyone's latency. |
