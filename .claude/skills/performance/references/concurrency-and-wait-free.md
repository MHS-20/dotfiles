# Concurrency costs and wait-free synchronization

What synchronization and parallelism *cost*: contention, convoys, context switches, progress guarantees and tail latency, when parallelism pays and when it doesn't. Correctness — races, lock ordering, memory-ordering bugs, choosing a thread-safety policy — is owned by **code-quality** `references/concurrency.md`; read it before changing any synchronization. Database isolation mechanics are owned by **distributed-systems** `transactions-and-consistency.md`.

Format: **Rule** → *Why* (with numbers) → [source].

Contents: 1. Order of preference · 2. What locks cost · 3. Lock-free and wait-free · 4. Parallelism that pays · 5. Isolation levels as a latency knob · 6. Disagreements

## 1. Order of preference

- **First remove sharing, then shorten it, then make it lock-free.** Partition data per thread/core so no lock is needed; if data must be shared, keep critical sections short; go lock-free/wait-free only "When you find yourself needing to share data between multiple threads of execution, and traditional locking mechanisms prove too costly". [Lat ch. 5, 8]
- **Keep any lock-free code inside one small, well-tested component** (a request or job queue), "to keep the complexity isolated". [Lat ch. 8]
- **Measure before picking a synchronization scheme, then pick the simplest that meets the target.** JMH, 100 threads, 50,000 gets: `synchronized` singleton 316.6 ms/op, double-checked locking 2.6 ms/op, ThreadLocal 5.6 ms/op. [SMT ch. 1]

## 2. What locks cost

- **Expect contended locks to cost microseconds, not nanoseconds.** Rust `Mutex` lock+unlock: 7.4 ns with 1 thread, ~603 ns with 10, ~5.3 µs with 100; `RwLock` read: 7.9 ns → ~166 ns → ~3.7 µs. Waiting threads add context switches and wake-ups; atomics and barriers inside locks disrupt out-of-order execution; on NUMA, contention adds cross-node traffic. [Lat ch. 8]
- **The cost of a mutex is the wait, not the call.** "The important cost of a mutex is the cost of waiting for another thread to release it, not the cost of calling lock()." Keep contenders few (ideally two) so locks stay on the fast spin path; once waiters are suspended they may wait "many milliseconds". [OC ch. 12]
- **Never do I/O or logging inside a critical section.** A producer/consumer printing inside its monitor did 35–45 updates/s; without the output, 1.25 million. [OC ch. 12]
- **Watch for convoys.** A lock holder that gets descheduled or does I/O makes everyone queue behind it; worse with high contention, long critical sections and poor scheduling, and CPUs can sit idle meanwhile. Mitigate with finer-grained locks and shorter sections; "it is fundamentally tough to eliminate convoying". [Lat ch. 8]
- **Never do I/O, allocation or logging inside a hot critical section** (reviewer judgment from the convoy mechanics). [Lat ch. 8]
- **Don't put a global lock in front of everything.** A class-level lock "voids any performance gain" of threads and "may actually slow down even a single-threaded program". [SGS ch. 8]
- **Count atomics too.** A fenced atomic store was ~14× slower than a plain store; lock-free still serializes on atomics, with a critical section ~10× shorter than the best mutex. x86's strong ordering can hide bugs that show on ARM — correctness → code-quality. [OC ch. 12]
- **Watch hidden shared resources:** the allocator, disk and network serialize threads; many threads allocating strings at once can give performance that "falls off a cliff suddenly". Reduce contention by per-thread copies, partitioning, finer locks or scheduling access. [OC ch. 12]
- **Expect reader–writer locks to disappoint:** Guntheroth found they starve writers unless reads are infrequent, when the gain is negligible — measure. [OC ch. 12]
- **Use spinlocks only for very short critical sections** that never block; long holds burn CPU and raise others' latency. [Lat ch. 8]
- **Know priority inversion.** A low-priority holder preempted by medium-priority work blocks high-priority work; priority inheritance helps but adds complexity. [Lat ch. 8]
- **Fine-grained locking raises lock-operation frequency.** More locks = more atomic operations even uncontended; measure both throughput and tail. [Lat ch. 8; Lat ch. 9]
- **Don't start a thread per short task.** Thread start + join ≈ 135 µs on Windows — thousands of times the work of a small lambda; a pool/async was ~14× faster. Keep runnable CPU-bound threads ≈ hardware threads ("overall performance drops off and can ultimately approach zero" beyond that), use a fixed pool + task queue so the total is known. [OC ch. 12]
- **Keep thread counts near core counts on hot paths.** Each context switch costs hundreds of ns directly and over a µs with cache thrashing; the scheduler runs your thread "only when the OS decides to run it". Pin latency-critical threads, reserve cores for OS work and interrupts. [Lat ch. 7, 9]

## 3. Lock-free and wait-free

- **Choose by the tail guarantee you need.** Blocking: no progress guarantee → "high tail latency"; starvation-free (fair locks): eventual progress, unpredictable waits; obstruction-free: progress only without contention → livelock; lock-free: *some* thread progresses — "other threads may experience heavy tail latency"; wait-free bounded: every operation finishes in bounded steps, "a practical and reliable choice for low-­latency systems". [Lat ch. 8]
- **Use the primitive that matches the number of participants.** Fetch-and-add, test-and-set, plain queues and stacks have consensus number 2 (SPSC); arbitrary producers/consumers need compare-and-swap (or a queue with peek). [Lat ch. 8]
- **Prefer bounded ring buffers with acquire/release indices for SPSC hand-off** — no allocation during operations, pre-allocated, cache-line-padded (SDI2's exchange pipeline). Memory-ordering correctness → code-quality. [Lat ch. 8; SDI2 ch. 13]
- **Don't allocate inside a wait-free path.** "A blocking memory allocation can undermine the guarantees of wait-free algorithms"; linked structures also need safe reclamation (hazard pointers, epochs), and GC pauses can break wait-freedom. [Lat ch. 8]
- **Benchmark lock-free structures under realistic contention and both throughput and p99.** *Why:* the Latency book's SPSC demo (mutex queue ~1.1 µs vs wait-free ~73 ns per pop) times a consumer popping mostly from an empty queue after the first iteration — an easy benchmark mistake (`benchmarking-and-profiling.md`). Lock-free structures can lose on throughput from cache-line traffic. *(Reviewer judgment on the book's benchmark.)* [Lat ch. 8]

## 4. Parallelism that pays

- **Add concurrency last, after simpler optimizations, when the CPU profile shows only essential work.** It adds complexity, tuning knobs and environment-dependent results; after basic fixes the task may turn I/O-bound. [EG ch. 4]
- **Give each concurrent task enough work and avoid coordination.** `Sum` over 2M lines on 4 CPUs: sequential 13.3 ms; one goroutine per line ~540 ms and 151 MB ("Almost 40 times more time"); 4 workers fed by a channel 207 ms; 4 sharded workers with no coordination ~7 ms; plus concurrent file reads 4.5 ms. [EG ch. 10]
- **Bound concurrency; never spawn workers proportional to external input** ("unbounded concurrency since we will spam as many goroutines as the external file has lines"). [EG ch. 10]
- **Check wall-clock profiles before parallelizing I/O:** file reads were 10% of CPU but ~50% of real time. [EG ch. 10]
- **Run Amdahl's numbers before parallelizing.** Speedup = 1/((1−P) + P/N). Order endpoint 5 ms parse → 15 ms DB → 30 ms calc, only the DB part parallel (P = 0.3): 1.2× on 2 cores, 1.35× on 8, ceiling 1.4×. 50% parallel caps at 2×. "increasing parallelism does not automatically reduce latency". [Lat ch. 2]
- **Verify parallel speedups with a benchmark at realistic sizes.** `parallelStream` over 10,000 accounts: 0.027 ms/op sequential vs 0.030 ms/op parallel — split overhead, hidden thread-pool complexity, no gain. [SMT ch. 5]
- **Split data into independent, similarly sized, contiguous chunks** (locality-aware partitioning); splitting, combining and communication keep scaling sub-linear. Use SIMD for data parallelism (AVX-512 = 16 × 32-bit ints per instruction). [Lat ch. 9]
- **Concurrency raises utilization; it doesn't reduce work.** "Sharing memory does not scale beyond a few threads"; prefer designs that don't share (event loop, message-passing pipelines that synchronize "less frequently, on larger units of data"). [OC ch. 12]
- **Pin parallel workers and keep their data NUMA-local** to stop migrations and cache invalidation. [Lat ch. 9]

## 5. Isolation levels as a latency knob

- **Pick the weakest isolation that keeps the invariant, knowing what each level allows.** Serializable "requires extensive locking or validation that can significantly increase latency"; snapshot isolation (MVCC) lets readers and writers proceed without blocking but allows write skew (two $100 accounts each withdraw $200 → both −$100); pessimistic 2PL blocking "makes it hard to use for concurrent, low-latency systems"; optimistic schemes abort on conflict and pay version storage/GC. Correctness of the choice → distributed-systems `transactions-and-consistency.md`. [Lat ch. 9]
- **Keep durability costs in the budget:** synchronous commit to storage adds latency to every transaction; group commit and batching trade it for throughput. [Lat ch. 9]

## 6. Disagreements

| Debate | Positions | Apply |
|---|---|---|
| Wait-free vs locks | Latency: wait-free for strict tail requirements, "perform significantly better" than mutexes. | Partition first; use a well-tested library structure (not your own) when profiling shows lock contention on the critical path; keep a mutex when contention is low — an uncontended mutex costs ~7 ns. |
| More threads = faster? | Amdahl/Little: limited by the serial part and by contention; SMT ch. 5: parallel streams lost at 10k items. | Add parallelism only for measured CPU-bound work with a large parallel fraction; for I/O-bound waits use async (`async-and-backpressure.md`). |
