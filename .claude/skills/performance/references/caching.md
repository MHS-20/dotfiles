# Caching (performance side)

When a cache pays off, how to size it, which policy to pick, how to keep the miss path from owning your tail. Robustness side (serving stale data when the origin is down, nested caches, capacity rated as if the cache were gone, invalidation heartbeats, write-behind data loss) is owned by **distributed-systems** `references/resilience-patterns.md` §7 — read both before adding a cache in front of a service.

Format: **Rule** → *Why* (the failure it prevents, with numbers) → [source]. My own illustrative phrases are in italics, not quotes.

Contents: 1. Before you add a cache · 2. Hit ratio and the miss tail · 3. Choosing a strategy · 4. Replacement and TTL · 5. Memoization, precomputation, materialized views · 6. Testing and operating a cache · 7. Disagreements

## 1. Before you add a cache

- **Add a cache only with evidence that the same work repeats and the miss path is too slow.** *Why:* a cache adds coupling, invalidation bugs and memory; with a high miss ratio "your application runs slower than it would without caching because caching itself incurs some overhead". "Remove the cache until you have concrete evidence". [Lat ch. 6; CCC ch. 16; ACC ch. 5]
- **Check whether the data already fits in the database's working set.** *Why:* queries that "are not I/O bound ... should run almost as fast as an in-memory cache"; a read replica may be enough, and caching needs "careful benchmarking and cost analysis". [SDI2 ch. 1]
- **Prefer caching when the system can't change, needs no transactions or complex queries, or can't afford a full replica.** Key–value access (profiles, sessions) fits; recommendations and ad delivery outgrow it. When you need fresh data at every read, look at colocation or replication instead (`colocation-and-data-placement.md`). [Lat ch. 6]
- **Count the value of a cache from three numbers: miss cost, hit cost, repetition.** "The more it costs to generate a new element and the more times the same information is requested, the more valuable a cache is." Code Complete's one-entry hypotenuse cache was 2–4× faster only because each entry was hit twice per set. [CCo ch. 26]
- **Keep caches out of domain objects; put them behind the same interface as the real source.** *Why:* an intrusive cache inside `Book` couples persistence to the model and hides invalidation; a `HotSpotLibrarian` implementing `BookRetriever` can be removed or tested alone. [CCC ch. 16]

## 2. Hit ratio and the miss tail

- **Size the cache to the working set, not to the dataset.** *Why:* a 10 MB working set in a 1 MB cache keeps missing; at working-set size you "make your application run at cache speed". The working set is usually small and moving (front-page products, viral posts). [Lat ch. 6]
- **Compute average and tail separately.** Average = h·hit + (1−h)·miss: 80% hits, 1 s misses gives 0.6 s with 0.5 s hits and 0.3 s with 0.1 s hits. But at 80% hits *one request in five* pays the full miss: "It is sometimes hard to ensure caching is a low-latency solution unless you can also drive down the cost of cache misses." [Lat ch. 6]
- **The miss path still sets your p99.** *Why:* cache-aside misses run at database speed, so "the geographic latency to your database can still matter a great deal even if you are caching"; the book's Postgres + in-process cache still showed "a heavy tail latency because, even with caching, you sometimes query the database". Fix the miss path (colocation, indexes) or hide it (refresh-ahead, §3). [Lat ch. 6]
- **Shape access patterns to the cache.** Multiple passes over 100 GB with a 100 MB cache: do all passes per 100 MB chunk, or every pass misses. Same rule for CPU caches (`memory-and-allocation.md` §4). [Lat ch. 6, 7]
- **Cache negative results when "not found" is expensive.** [Lat ch. 6]

## 3. Choosing a strategy

| Strategy | Read latency | Write latency | Consistency | Use when |
|---|---|---|---|---|
| Cache-aside | hit: cache RTT; miss: DB RTT | DB write + invalidate | none; concurrent misses race | default, simple Redis/in-process cache [Lat ch. 6] |
| Read-through | same, miss fetched by cache | — | can serialize concurrent misses | you want miss handling and transactions in one place [Lat ch. 6] |
| Refresh-ahead | hides misses on expiry | — | stale until refresh | hot keys with predictable expiry [Lat ch. 6] |
| Write-through | — | ≈ DB commit latency | in sync if transactional | reads must see writes [Lat ch. 6] |
| Write-behind | — | cache latency | loses data if cache dies before flush | durability not required (see distributed-systems §7) [Lat ch. 6] |
| Client-side | no network at all | — | stale per client | last-mile latency dominates (mobile, browser) [Lat ch. 6; DWA ch. 10] |

- **Coordinate concurrent misses on the same key.** *Why:* with cache-aside, N concurrent misses do N database reads and N cache writes "which may result in subsequent cache lookups returning different values"; at expiry of a hot key this is a stampede on the origin. Use single-flight/lock per key or a read-through cache. [Lat ch. 6]
- **Use client-side caching to kill last-mile latency.** *Why:* "the last-mile latency can still be a significant factor in the user experience on a device"; HTTP caching of a banking dashboard cut calls by 46% and bytes by 50%. Support `Cache-Control` and `ETag`/`If-None-Match` (304). [Lat ch. 6; DWA ch. 10]
- **Partition a distributed cache, replicate only hot or critical partitions.** It inherits "the benefits and problems of caching, partitioning, and replication". [Lat ch. 6; DDS ch. 7]
- **Accept incoherence knowingly.** Keeping caches coherent costs coordination on every write; most ad hoc application caches are incoherent "because implementing cache coherence is hard". Document which reads may be stale and by how long. [Lat ch. 6]

## 4. Replacement and TTL

- **Pick the eviction policy from the access pattern, and measure the hit ratio after.** LRU for temporal locality, but "if your workload has a low degree of locality, LRU can perform worse than not caching at all"; LFU for stable popularity (CDN assets) but it hoards stale favourites when the working set shifts; FIFO with lazy promotion/quick demotion (SIEVE) "can outperform LRU" in recent research. ACC suggests FIFO as "a good first bet". [Lat ch. 6; ACC ch. 5]
- **Set TTL from how often the source really changes and how stale a reader may be.** Long TTL = hit ratio, short = freshness; TTL expires unchanged entries "increasing access latency for no reason". DNS: 24 h for static records, 30 s for load-balanced ones. "TTL is great for caching data that only changes some of the time, but it is often tricky for more dynamic data." [Lat ch. 6; DWA ch. 10]
- **Derive TTL/eviction from request inter-arrival percentiles and watch hit/miss.** [SMT ch. 5]
- **Keep expiry checks off the lookup path** (periodic sweep). [Lat ch. 6]

## 5. Memoization, precomputation, materialized views

- **Consider a cache before a week of micro-optimization when inputs repeat.** Memoizing `Sum` per file (keyed by checksum if names vary) answered a 100M-line file in 228 ns with 0 allocations. But a cache is "a memory leak you don't know about yet" without a bound and eviction. [EG ch. 10, 11]
- **Memoize pure, expensive functions called repeatedly with the same inputs.** fib(40) memoized ≈ 2,000× faster (ACC); but the Latency benchmark showed a per-call memo vector spent its time in `calloc`/`free`, and the iterative version was another 9× faster at the same O(n). Memoization trades memory and allocations for time; measure both. [ACC ch. 5; Lat ch. 7]
- **Precompute when you can't make the computation fast and slight staleness is fine.** Storage-usage stats that take seconds: recompute on an interval "frequent enough for the user not to notice a lag"; offline precompute for map shortest paths. Prefer incremental updates over full recomputation. [Lat ch. 7, 11; ACC ch. 5]
- **Choose eager precompute vs lazy cache by startup time and memory.** [SMT ch. 5]
- **Use materialized views (incrementally maintained where possible) for complex queries under a tight budget.** Costs: storage, you must know the queries in advance, refresh is eventual. [Lat ch. 6, 7, 11]

## 6. Testing and operating a cache

- **Load-test caches with realistic key distributions and cold starts.** *Why:* 6 test words flattered the cache; with 100 random words about 10% of 1,200 requests hit a cold cache and latency rose. [SMT ch. 5]
- **Unit-test every invalidation scenario.** "Cache invalidation is a very difficult problem"; you'll discover the scenarios one at a time. [CCC ch. 16]
- **Export hit ratio, miss latency, evictions and memory as metrics.** A falling hit ratio is an early warning that the working set outgrew the cache. [Lat ch. 6, 10; SMT ch. 5]
- **Rate the origin for cache loss** → distributed-systems `resilience-patterns.md` §7.

## 7. Disagreements

| Debate | Positions | Apply |
|---|---|---|
| Cache early or only with evidence? | Latency treats caching as a core latency technique; CCC: "Remove the cache until you have concrete evidence"; ACC: "All hail the cache" — after algorithms. | Cache only when you've measured a repeated expensive read and know the miss path is the bottleneck; fix the algorithm or index first. A cache added to hide a missing index (CCo: indexing a table gave 30×) is a bug, not an optimization. |
| Default eviction policy | Latency: LRU traditional, SIEVE/FIFO-with-reinsertion competitive; ACC: FIFO "good first bet". | Use the library's default (often LRU/TinyLFU-like), then measure hit ratio on production traces before tuning; never pick by name. |
