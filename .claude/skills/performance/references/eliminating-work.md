# Eliminating work

The fastest code is code that doesn't run. Choosing algorithms and data structures, removing redundant and hidden work (serialization, syscalls, debug logging, copies), precomputing, and the catalog of local code-tuning moves — each of which must be measured. Memory and allocation have their own file (`memory-and-allocation.md`); caching and memoization are in `caching.md`.

Format: **Rule** → *Why* (with numbers) → [source].

Contents: 1. Where work hides · 2. Algorithms and data structures · 3. Serialization and I/O · 4. OS and system calls · 5. Precomputation and lazy work · 6. Local code tuning (measure each) · 7. Disagreements

## 1. Where work hides

- **Look for work nobody asked for before optimizing work you need.** Common culprits: debug logging left on in a loop (removing one `Log.Write` made an e-commerce site 10× faster), a constructor that read the system clock in tens of thousands of objects (as much gain as every other fix combined), a missing index (30×), polling absent devices, leaked memory. "Defining an index on a commonly used table is not optimization; it's just good programming practice." [RSE ch. 6; CCo ch. 25]
- **Expect the bottleneck in application logic, serialization or deserialization** "When you fire up your profiler" — that is where most gains and most control are. [Lat ch. 7]
- **Know what your runtime and libraries do for you.** Compilers and libraries generate system calls "you would never dream of"; Java/C# autoboxing allocates "in unexpected places". [CCo ch. 25; Lat ch. 7]
- **Cut features and precision nobody needs.** "If the feature is used by 1 percent of your users, but 100 percent perceive the increased latency, it may be time for some minimalism"; use heuristics instead of optimal algorithms where good enough wins (search ranking). [ACC ch. 5]
- **Expect the bottleneck to move.** "performance optimization is fractal": removing one bottleneck reveals the next; stop at the target. [ACC ch. 5]

## 2. Algorithms and data structures

- **Design optimizes asymptotics, code optimizes constants — do both, in that order.** Streaming `Sum` in 4 KB chunks made space O(1) (~7,800× less for 1M ints); then a benchmark, because "Worse Is Sometimes Better!" (quicksort beats asymptotically better sorts). Two O(n) versions of `Sum` went from 50.5·N to 2.25·N ns (~22×). [EG ch. 7, 10]
- **Fix the complexity class before micro-tuning.** Architecture, class design and algorithm choice "usually produce more dramatic improvements" than code tuning; quadratic code "will likely become an issue" unless n is small and known. Recursive fib(10) 157 ns → memoized 44 ns → iterative 5 ns: exponential to linear, then no allocation. [CCo ch. 25; Lat ch. 7]
- **Watch for linear steps that compose into O(n²)** — `strlen` in a loop condition made a loop ~20× slower than caching the length; check constants behind "O(1)" claims. [OC ch. 5, 7]
- **Let small, known n stay simple.** "you could choose to use an algorithm that grows more quickly than another algorithm if your 𝑛 is small"; linear scans of small fixed arrays are normal in low-latency code. Big O ignores constants: two O(n) Fibonacci versions differed 9×. [Lat ch. 7]
- **Pick the structure for the operation mix you actually run.** For a class with several methods, structures trade one method's speed for another's; with no usage profile pick a Pareto-optimal one, otherwise profile against the real call mix (water containers: 2,300 ms → 6 ms with union-find; a contrived profile flips the ranking). [SGS ch. 3]
- **Use the naturally efficient choice when it's equally simple.** Hash tables "can easily be 5–10x faster" than ordered maps — use one "unless you need the ordering"; sets for membership, dicts instead of lists of tuples; arrays of structs inline rather than arrays of pointers. [PoSD ch. 20; ACC ch. 5]
- **Don't pick by big-O alone; measure at your sizes.** For small tables all searches touch about the same entries (8 entries: linear 4, binary 4 comparisons); hash maps beat a sorted vector by ~1.7× and a tree map by ~3×, not an order of magnitude; a sorted array + binary search beats a tree map for build-once tables; a perfect hash helps when keys are known (253 vs 771 ms). [OC ch. 5, 9, 10]
- **Look for proven algorithms before inventing one** (max-profit for ROI scans, union-find for connectivity, linear-time selection for medians). Some combinations are impossible (constant-time insert *and* median would sort in linear time). [ACC ch. 5; SGS ch. 3]
- **Design the critical path around the common case.** Fundamental fix first (cache, better algorithm); otherwise restructure so the common path does minimal work, with "a single if statement at the beginning, which detects all special cases with one test" (RAMCloud Buffer: 2× faster, 20% smaller). [PoSD ch. 20]

## 3. Serialization and I/O

- **Replace generic library routines on the hot path only when a profile shows their generality costs you.** `Sum` went 101 ms → 50 ms (in-place split) → 25 ms (zero-copy conversion) → 13.6 ms (parser for bytes, no allocation); "Being “generic” has many drawbacks, and efficiency is usually the first victim" — but "In most cases, it's good enough!" [EG ch. 10, 11]
- **Do things once:** don't re-validate or re-sort what's already guaranteed (k-way merge of sorted streams), use known sizes and math instead of buffering, drop rarely used features that tax the critical path. [EG ch. 11]
- **Read in reasonably large chunks.** An 8 KB buffered reader beat tiny reads (per-call overhead) and a generic scanner (157 ms vs 69 ms). [EG ch. 10]
- **Avoid serialization you don't need, then pick the cheapest format that fits.** JSON is readable but costly to parse and large on the wire; Protocol Buffers are smaller and faster; FlatBuffers-style zero-copy formats skip decoding entirely ("the fastest way to serialize and deserialize is not to do it"), at the cost of larger messages than varint encodings. Watch double serialization (client JSON → server → different store format). [Lat ch. 7]
- **Keep I/O out of hot loops; use in-memory structures where space allows.** In-memory random access was ~1000× faster than a local file; network file access another 10% slower. [CCo ch. 25]
- **Send less over the network:** compression (310 KB → < 2 KB), persistent connections, caching headers, cursor pagination that fetches only new items (32 KB → 220 B). [DWA ch. 10]

- **Avoid string-keyed dynamic lookups (JSON/XML/property bags) for data read repeatedly;** convert once to structs. [OC ch. 8]
- **Shorten call chains and layers on hot paths** (≈ ≤ 3 levels); each layer transition is a call on every operation. [OC ch. 8]
- **Treat library code as hot:** it sits at the bottom of nested loops, so its inefficiency is shared by every caller. [OC ch. 8]
- **Read and write in large chunks into pre-sized buffers, and don't flush per record.** Flushing every line (`endl`): ~2 s; newline without flush: ~0.35 s (5×); one write for the whole file another 1.7×. Buffers beyond 8 KB added little. "Code for 'fast' file I/O on the Internet is not necessarily fast" — measure recipes. [OC ch. 11]

## 4. OS and system calls

- **Batch or avoid system calls on hot paths.** Each crosses into the kernel with context-switch-like cost (µs) and cache disruption; buffered I/O issues fewer, larger calls. [Lat ch. 7, 10; CCo ch. 25]
- **Keep hot work away from OS noise** when targets are sub-millisecond: few threads, CPU affinity, reserved cores for daemons, interrupts and the network stack, polling instead of interrupts, minimal background tasks. [Lat ch. 7]
- **Prefer thread-per-core or kernel bypass only when the measured budget demands it** (`colocation-and-data-placement.md` §6). [Lat ch. 3, 7]

## 5. Precomputation and lazy work

- **Hoist once-per-run work out of per-item loops and cache slow-changing values.** Fetching and formatting time-of-day per log line cost ~700 ns (1,042 vs 372 ns per line); reusing one timestamp for 10 lines brought it to 376 ns. Poll expensive checks at the rate the requirement needs: a 50 ms key poll per transaction cut 1,000 tx/s to ~20; polling every ~350 ms kept 875 tx/s and still met a 1 s shutdown goal. [OC ch. 7]
- **Precompute expensive results off the request path** (build time, startup, periodic refresh, incremental maintenance); accept staleness explicitly and know queries in advance for materialized views. [Lat ch. 7; CCo ch. 26]
- **Compute lazily what's rarely used.** A 5,000-entry table used sparsely: compute entries on demand and keep them. [CCo ch. 26]
- **Move invariant work out of loops** (hoist a pointer chain into a well-named variable): it often reads better too, and gained 13–43%. [CCo ch. 26]

## 6. Local code tuning (measure each)

Code tuning is "anti-refactoring": changes that "degrade the internal structure in exchange for gains in performance", so each must earn its place with a measurement in *your* environment. [CCo ch. 26]

| Technique | Measured range in CCo ch. 26 | Hazard |
|---|---|---|
| Stop testing when you know the answer (`break`) | 14–29% | none |
| Order tests by frequency | C# **−18%**, Java 0%, VB +7% | compiler-dependent |
| Table lookup for complex logic | 33–50% | readability of the table |
| Unswitch loops | ~20%, VB <1% | two loops to maintain |
| Jam (fuse) loops | 4–32% | index drift; code-quality prefers one job per loop until measured |
| Unroll loops | Java 43%, Python **−27%** | off-by-one in remainder |
| Sentinel in search loops | 23–65% | sentinel choice/space |
| Busiest loop innermost | 4–34% | — |
| Strength reduction | 12–49% | — |
| Integer instead of float index | VB 25×, PHP 7% | — |
| Integer log2 instead of `log()` | 15–20×, PHP **−41%** | — |
| Inline a routine | C++ 8%, Java **−10%** | "as likely to degrade performance ... as to optimize it" |
| Recode a hot spot in a lower-level language | 29–41% | maintainability |

- **Use integers for integer problems:** rounded division via `double` 3,125 ms vs integer arithmetic 102–435 ms (6–30×). [OC ch. 7]
- **Write straightforward code; compilers optimize it better than clever code.** A pointer-arithmetic rewrite of a matrix sum gained nothing — the compiler already did it; optimizers gave some C++ builds 2× and some JVMs 0%. [CCo ch. 25]
- **Re-measure tuned code when the toolchain changes.** You're "implicitly signing up to reprofile each optimization every time you change your compiler brand, compiler version, library version"; a tuning can defeat newer compiler optimizations. [CCo ch. 25]
- **Remove dead "optimizations".** Code kept because it took effort ("anchor boats") still costs; delete and let tests confirm. [CCC ch. 16]

## 7. Disagreements

| Debate | Positions | Apply |
|---|---|---|
| Is micro-tuning still relevant? | CCo 2nd ed.: tests needed up to 100 million runs to show a difference — "you have to ask whether anyone will ever notice"; relevant for embedded/real-time. Latency: nanoseconds matter in low-latency systems. | Micro-tune only code a profiler shows hot *and* whose budget is in µs/ns (inner loops, codecs, hot handlers at high QPS). Elsewhere fix algorithms, I/O and round trips. |
| Readability vs speed | CCo, CCC, ACC: readability first, optimize hot spots with evidence; SGS ch. 7: "Clarity rightfully defies performance hacks, not proper engineering." | Choose the efficient algorithm and data structure by default when it's equally clear; accept unreadable tuning only behind a clear interface with a benchmark and a comment saying why. |
