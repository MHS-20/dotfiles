# Memory and allocation

Allocation, copies, garbage collection, memory footprint, leaks and data layout for caches and NUMA. Language-specific knobs (Go `GOGC`/`GOMEMLIMIT`, `sync.Pool`, JVM GC flags, C++ allocators and move semantics) are notes only; the rules are general.

Format: **Rule** → *Why* (with numbers) → [source].

Contents: 1. When memory work is due · 2. Allocate less · 3. Reuse and pools · 4. Layout and locality · 5. GC and runtime pauses · 6. Paging and the OS · 7. Leaks · 8. Disagreements

## 1. When memory work is due

- **Start on symptoms, not habit:** OOMs or running near the limit, slowdowns with high memory (swap/thrashing), CPU spikes from many short-lived allocations, GC time in profiles. "we should refrain from optimizing memory until we know there is a problem" — but small habits (pre-allocation) are always fine. [EG ch. 1, 5]
- **In GC'd languages expect memory to be the first bottleneck.** Płotka: memory inefficiency is "Usually the Most Common Problem" and allocations "cause more problems than CPU usage". [EG ch. 5, 8]
- **Compare measured memory with expected complexity.** `Sum` was 872 + 30.4·N bytes (30.4 MB per 1M ints) where ~3.5·N was expected: a 10× gap is a cheap optimization or a leak. Three signs of waste: theory vs measured gap, memory growing with input you don't control, memory that only grows. [EG ch. 7]
- **Look at heap metrics first; don't chase every KB of RSS.** Allocators and the OS keep pages speculatively; only patterns of hundreds of MB mean something. Use the metric your orchestrator evicts on (WSS in Kubernetes) for OOM risk. [EG ch. 5, 6]

## 2. Allocate less

- **After the algorithm, cut calls into the allocator — usually the biggest single win.** "the cost of each call into the memory manager is measured in thousands of instructions"; std::string caused half of Chromium's allocator calls. A string-cleanup function went from 24.8 µs to 0.15 µs by appending in place, reserving, passing by reference and reusing the caller's buffer; reusing one log buffer per thread let a telephony server handle 10× the calls where per-line temporaries had made allocator contention collapse performance. [OC ch. 1, 4, 6]
- **Change the algorithm first.** "In most cases, the algorithm must change first so we can have big improvements in the space complexity before we move to the code level": streaming `Sum` in fixed 8 KB chunks made memory constant (100M lines in ~8 KB, 693 ms) instead of 30.4 MB per million lines. [EG ch. 7, 10, 11]
- **Pre-allocate when the size is known.** 1M-element slice: 8× faster, 16 MB vs 88 MB; map 87 vs 179 ms, 57 vs 123 MB; read-all with a known length: over 8× faster, 5× less memory (29 → 3 allocations). [EG ch. 1, 11]
- **Fill containers in bulk when the size is known.** 100,000 items: assign 0.445 ms, push_back one by one ~2 ms, with reserve 0.674 ms; inserting at the front of a vector took 8,065 ms. Growable buffers keep their capacity after clear. [OC ch. 10]
- **Design copy-free APIs:** let callers pass the buffer to fill (as `read()` does) instead of returning new values up several layers; make expensive entities non-copyable so accidental copies fail to compile; pass large objects by reference (a 1,000-element by-value argument = 1,000 allocations per call, invisible with small test data). [OC ch. 6, 8]
- **Avoid copies on hot paths.** In-place splitting and zero-copy byte→string conversion took `Sum` from 101 ms / 60.8 MB / 1.6M allocations to 25 ms / 7.2 MB / ~0 allocations; changing the API to accept bytes beats an unsafe conversion. Pass references to large immutable data; deep-copy only when measured necessary (code-quality keeps *deep copies until measured*). [EG ch. 10; Lat ch. 7]
- **Don't store what you don't use** (a set as a map with empty values: 22% faster, 5× less memory on 1M elements). [EG ch. 11]
- **Find hidden allocations:** autoboxing (Java/C#), closures, interface conversions, string building, futures per task, logging arguments. *implicit allocations hide cost*; measure with allocation profiles and benchmark allocation counts. [Lat ch. 7, 9; EG ch. 5]
- **Keep allocation off latency-critical and wait-free paths.** Allocators are not deterministic (freelist walks, coalescing on free, lock contention on shared heaps); "A blocking memory allocation can undermine the guarantees of wait-free algorithms". [Lat ch. 7, 8]
- **Weigh immutability's safety against allocation/GC cost; measure, use structural sharing.** [SMT ch. 13]

## 3. Reuse and pools

- **Reuse a simple buffer before building a pool.** Reusing one 1 MB buffer: ~2× faster, 0 B/op. "The more clever the optimization is, the more vigilant we should be and the more benchmarking effort we should make." [EG ch. 11]
- **Use object pools for frequent, short-lived, interchangeable objects across many workers — they cut allocation rate, not peak memory.** Pools are not caches; a GC-cleared pool can be emptied every two GCs; a deferred put of a grown buffer made a pool 2× slower than plain allocation; at macro level, no buffering had the lowest max heap. "in my experience, the sync.Pool is overused." [EG ch. 11]
- **Reset reused objects completely** — incomplete resets leak data between requests and cause races. [EG ch. 11]
- **Use a fixed-block or arena allocator only for a measured hot pattern.** Fixed-block free lists for same-size objects (1M allocations 4 ms vs 64 ms) and arenas reset in one go for build-use-discard data (still run destructors). Be skeptical of drop-in malloc claims: allocator code "3 to 10 times faster" gives whole-program gains "from negligible improvement to 30%". [OC ch. 13]
- **Size pools from measurement;** separate pools can strand memory (one exhausted, one idle). [Lat ch. 10]
- **Pool or statically allocate in low-latency code instead of tuning the GC** ("combine GC tuning with minimizing memory allocation in latency-sensitive code paths or using application-level object pooling"). [Lat ch. 7]

## 4. Layout and locality

- **Assume memory access, not instructions, dominates.** A CPU "can execute hundreds of instructions in the length of time it takes to fetch a single data word from main memory"; when access spills into virtual memory, "performance drops a thousandfold". Default to contiguous arrays (vector "is the fastest container" for insert, delete, iterate, sort in OC's tests); "even when similar operations have the same big-O performance, flat data structures ... have a significant advantage". [OC ch. 2, 6, 10]
- **Prefer contiguous data for traversal.** Pointer chasing defeats CPU prefetching; arrays of structs inline beat arrays of pointers and linked lists in most cases. [EG ch. 4; PoSD ch. 20; SGS ch. 4]
- **Fit the hot working set into L1/LLC and iterate in cache-sized batches.** DRAM is up to 100× slower than L1; multiple passes over a large dataset thrash the cache — do all passes per batch. Column-major initialization of 4 KB rows faulted on every access; row-major was up to 1000× faster on a low-memory machine. [Lat ch. 7; CCo ch. 25]
- **Keep data on the NUMA node of the thread that uses it** (partition per node, `mbind`, hwloc). [Lat ch. 3, 7]
- **Fewer pointers make GC and caches cheaper** (offsets into a byte buffer instead of slices of strings), at some copy cost. [EG ch. 11]
- **Shrink representations only when data volume demands it.** Squeezing water containers to ~4 B each (4% of the reference) broke the API and made operations O(n²); doubles→floats, sets→lists and integer IDs belong in "niche applications that are either severely memory-constrained ... or need to keep a huge amount of data in main memory". High-level collections cost memory but buy speed and readability. [SGS ch. 4]
- **Trade space for time (precompute, cache, index) when memory has headroom and latency misses; time for space (compress, recompute, drop fields) when memory-bound.** Compression can *lower* latency over slow networks. [EG ch. 11]

## 5. GC and runtime pauses

- **Allocate less before tuning the collector.** GC costs CPU, adds pauses and cache eviction, and lets memory grow before release; "Produce less garbage!" Tuning knobs aren't sympathy with the collector — the win is "getting more work done between each collection" by "reducing the amount or the number of allocations". [EG ch. 5, 11]
- **Treat GC tuning as a fragile last resort.** It needs heavy benchmarking, doesn't hold across application states, and must be redone after hot-path changes; set a soft limit at ~90–95% of the container limit; a limit below real usage makes GC run nearly continuously (≈ 25% CPU). Manual GC calls are "usually a strong anti-pattern, especially in libraries". [EG ch. 5, 11]
- **Know your collector and pick a low-pause one for latency SLOs;** understand its algorithm, keep allocation off fast paths, "verify you have tuned its parameters correctly". Pauses run from ms to seconds and show up as p99 spikes. [Lat ch. 2, 7]
- **Warm up JITs (or compile ahead of time)** so compilation pauses don't hit live traffic. [Lat ch. 2]

## 6. Paging and the OS

- **Avoid swap and page faults on latency-critical memory.** Under memory pressure pages go to disk and accesses run "at either memory or disk speed"; low-latency apps preallocate and `mlock` memory. [Lat ch. 7]
- **Use huge pages to cut TLB misses when touching many pages,** accepting higher page-fault cost. [Lat ch. 7]
- **Don't mmap blindly** (`async-and-backpressure.md` §2). [Lat ch. 10]

## 7. Leaks

- **Define a leak precisely:** unbounded growth for the same load; temporary spikes are waste, not leaks. Memory that "constantly grows and never goes down" is the signal. [EG ch. 7, 11]
- **Know how and when every background task stops, and wait for it.** A handler that returned on cancel while its worker blocked forever on a send leaked one goroutine per request until OOM, hidden by periodic restarts. "If you don't know the answer, that's a potential memory leak." [EG ch. 11]
- **Close everything you open, on error paths too** (bodies, files, timers, cancel functions), and drain response bodies so connections are reused: draining made requests 29% faster (265 → 188 ms) despite reading more bytes. [EG ch. 4, 11]
- **Watch for retained backing arrays.** A sub-slice or pooled slab keeps the whole array alive (one remaining node held 15,831 KB vs 190 KB); copy or compact when most elements are gone. Microbenchmarks won't show it. [EG ch. 11]
- **Hunt leaks with goroutine/thread counts and in-use heap over time, then diff heap profiles.** [EG ch. 9]

## 8. Disagreements

| Debate | Positions | Apply |
|---|---|---|
| Add RAM or fix the program? | EG: adding RAM is valid if it's not a leak and the cost is accepted, but investigate if you keep expanding; CCo: hardware for in-house software. | Buy memory for a one-off or bounded workload; fix allocation patterns when memory grows with load or traffic is large. Never buy your way out of a leak. |
| Pools | Latency: pooling is a core latency tool; EG: pools are overused and lost at macro level. | Pool only after a profile shows allocation rate on the hot path, and keep the pool only if a macro benchmark improves p99 or peak memory. |
