# When (not) to optimize

The decision layer: when an optimization is premature, when it isn't, how to keep readability, how to run the optimization loop, and when to stop. This is where the "premature optimization" debate lives — both failure modes are real: *never think about efficiency* (death by a thousand cuts, wrong architecture) and *optimize everything* (unreadable code tuned in the wrong place).

Format: **Rule** → *Why* (with numbers) → [source].

Contents: 1. Premature, and what it isn't · 2. Naturally efficient by default · 3. The optimization loop · 4. Readability and maintenance cost · 5. When to stop · 6. Refactoring vs optimizing · 7. Disagreements

## 1. Premature, and what it isn't

- **Don't spend complexity on speed without evidence that the code is a bottleneck and that users need it faster.** Optimize "only if you have clear evidence—such as measurements from performance optimization tools—that the code part or function to be optimized is indeed one of the bottlenecks and that users of the application will appreciate or even demand a better performance". [ACC ch. 5; CCC ch. 16; EG ch. 3]
- **Know why guessing fails.** Programmers can't predict the hot 4% of code (Knuth: < 4% of a program → > 50% of run time), so optimizing as you go spends "96 percent of their time optimizing code that doesn't need to be optimized"; Bentley's team made an OS loop 10× faster — it was the idle loop. Constant attention to performance wastes "90 percent of the optimizations" (Fowler). [CCo ch. 25; Fowler ch. 2]
- **Read Knuth's full sentence.** "We should forget about small efficiencies, say about 97% of the time: premature optimization is the root of all evil" — it's about *small* efficiencies in *noncritical* code; "many mistakenly take it to be an argument against all optimization". [CCo ch. 25; ACC ch. 5; CCC ch. 16]
- **Optimization is not premature when you have the data.** With an SLA, expected traffic and benchmarks, pre-production optimization is legitimate; Windows boot time benefits millions; "Sometimes, you must optimize in order to create a valuable product in the first place". [SMT ch. 5; ACC ch. 5]
- **Set expectations by level.** Tuning code gives 30–100% on good code and 3–10× on rushed code; an order of magnitude needs a better algorithm or data structure — "Replacing an inefficient algorithm with a better-performing one is the only sure ticket to an order-of-magnitude improvement". A song-log sort took ~27 h; micro-hacks got it to 17 h; a real merge sort did it in 45 minutes. [OC ch. 1, 5]
- **Check the optimizer is on before anything else** — "The compiler alone may make your program several times faster". [OC ch. 1]
- **Recognize premature optimization beyond code:** features nobody uses, endless planning, scaling to millions before the first user ("Don't try to scale to millions of users before you've served your first one"; distribution "may reduce an application's scalability"), 100% coverage, deep class hierarchies. [ACC ch. 5]
- **Don't build for hypothetical load in an unproven product.** "it's usually more important to be able to iterate quickly on product features than it is to scale to some hypothetical future load" *(DDIA digest)*. [DDIA ch. 1]

## 2. Naturally efficient by default

- **Choose the efficient option when it's equally simple — that isn't premature.** Hash table over ordered map unless you need order, inline structs over pointer arrays, no needless copies; ignoring performance everywhere leads to "death by a thousand cuts", systems "5–10x slower". [PoSD ch. 20]
- **Decide high-impact performance at design time:** placement, data model, round trips, algorithmic class, budgets (`latency-budgets-and-compounding.md`). These are hard to change later; "if you have clear evidence that performance will be important ... implement the faster approach immediately" *(PoSD, as extracted)*. [PoSD ch. 20; CCo ch. 25; Lat ch. 3]
- **Don't reject an equally simple, more efficient change as premature — that's premature pessimization.** Calling `reports.Get()` once instead of three times is more efficient, safer (no race between calls) and more readable; the callee may become I/O or a remote call later. "If you refuse to think about efficiency now, it might be too late to optimize the code later without impacting readability." [EG ch. 1]
- **Separate reasonable optimizations (removing waste: leftover debug prints, re-validating what the caller checked, writing data twice, linear search on sorted data) from deliberate ones (trading one resource for another: caches, compression).** Do obvious waste removal as hygiene without a benchmark; "If you are guessing, it means the optimization is not obvious" *(as extracted)* — then it needs data. [EG ch. 3]
- **Don't scale out before the code is efficient.** Thanos compaction needed hundreds of GB per operation; instead of a scheduler and gossip network, a few days of redesign made it 2× faster with minimal peak memory — "Premature Scalability Is Worse than Premature Efficiency Optimizations!" [EG ch. 1]
- **Design libraries and shared APIs for speed from the start.** Callers' hot paths can't be predicted and fixing an allocating, by-value interface later breaks signatures: "When in Doubt, Code Libraries for Speed" — accept caller-provided buffers, offer whole-collection calls, keep layers shallow. [OC ch. 8]
- **Prefer deep modules on hot paths:** "each layer crossing adds overhead". [PoSD ch. 20]
- **If efficiency adds complexity, keep it small and hidden** (no interface change) or start simple and optimize later. [PoSD ch. 20]
- **Write clean, modular code as the preparation for later tuning.** "The best way to prepare for performance work during initial coding is to write clean code that's easy to understand and modify"; a well-factored payroll system was made multithreaded in three days. [CCo ch. 25; Fowler ch. 2]

## 3. The optimization loop

1. **Set the target** (percentile, load, data) — `latency-budgets-and-compounding.md` §1. [CCo ch. 25; SMT ch. 5]
   Triage the report first: within the agreed budget or on an unsupported setup → close it; "Note that the optimization step is not on the list yet!" Beware the XY problem (a *slow metrics system* that needed logging instead). [EG ch. 3]
2. **Save a known-good version and baseline it.** The naive, readable version is the first benchmark; "Document your measurements in a spreadsheet". [CCo ch. 25; ACC ch. 5]
3. **Measure the whole system black-box, then find the hot spot** (load test per endpoint → instrumentation/profiler → microbenchmark of candidate fixes). SMT's word-exists endpoint was 99.7% of the workload at p99 ~5 s; a cache took it from 55,440 to 557 ms/op and end-to-end p99 to 65 ms. [SMT ch. 5; CCo ch. 25]
4. **Decide whether the cause is design, data structure or algorithm before code tuning.** [CCo ch. 25]
   Pick one level per iteration (system, algorithm/data structure, code, OS, hardware): "it is often possible to achieve speedups with factors of 10 to 20 at any of the mentioned levels", and a higher-level change can void lower-level work. EG names the whole loop TFBO — "test, fix, benchmark, and optimize": tests pass first, optimization only after a benchmark shows the requirement is missed. [EG ch. 3]
5. **Change one thing, measure, keep or revert.** "If you haven't improved performance, you back out the change"; "If the changes didn't make a measurable difference ... back them out (unless they made the system simpler)" *(PoSD, as extracted)*; more than half of attempted tunings give nothing or make it worse. [Fowler ch. 2; PoSD ch. 20; CCo ch. 25]
6. **Re-measure the whole system:** the bottleneck moves, and extra resources for one endpoint can hurt others. [SMT ch. 5; ACC ch. 5]
7. **Iterate; combine small wins.** DES: 21:40 → 0:22 through a dozen changes, "At least two-thirds of the optimizations I tried didn't work". [CCo ch. 25]

## 4. Readability and maintenance cost

- **Treat every optimization as a cost you must justify with a measurement.** "the only result of optimization you can usually be sure of without measuring performance is that you've made your code harder to read. If it's not worth measuring to know that it's more efficient, it's not worth sacrificing clarity for a performance gamble." [CCo ch. 25, 26]
- **Count the follow-on cost of each optimization.** Alice's cached `max_transaction` cut comparisons 1,000× but each extra tracked statistic added an update point and a chance to corrupt balances; at a few hundred transactions the naive version ran in a split second. [ACC ch. 5]
- **Keep hacks justified in review.** Bitwise tricks like `~~x` belong only in real-time or mission-critical code; "if you find this code in a pull request or code review, you need to understand the reasoning. If it is not justified, you should do a rollback". [CCC ch. 16]
- **Isolate tuned code behind a clean interface, cover it with tests, comment why** (reviewer judgment; consistent with PoSD ch. 20 "hidden" complexity and CCC 16.5 tests for structural optimizations). [PoSD ch. 20; CCC ch. 16]
- **Skip folklore micro-tweaks (`++i` vs `i++`, manual unrolling, removing virtual calls) unless an experiment shows a gain;** "the compiler is better at it than most programmers", and "The wisest optimizing developers know better than to weaken the design without good reason". [OC ch. 7]
- **Remember tuning may need redoing on every toolchain change** (`eliminating-work.md` §6). [CCo ch. 25]
- **Don't let a few hot loops dictate the design everywhere.** "Don't abandon OO design throughout the entire system just because a few time-critical inner loops must use switches". [CC2 ch. 12]

## 5. When to stop

- **Stop at the target users can perceive, or when the written goal is met.** Find out what users need and notice, then optimize "bottlenecks until you reach this threshold. Then stop." 2 ms → 1 ms on an unnoticed response is waste; "why eliminate four bottlenecks if optimizing first might be enough to match our requirements?" Beyond the cost/benefit sweet spot effort grows exponentially (non-portable tricks, assembly, special hardware). [ACC ch. 5; EG ch. 3, 10]
- **Don't polish below perception:** "improving response time from 0.1 seconds to 1 millisecond adds virtually no value, even though it is 100 times faster". [OC ch. 3]
- **Stop when the remaining cost isn't worth it.** Amazon judged p99.99 not worth it *(DDIA digest)*; code tested 100 million times to show a difference may not matter to anyone. [DDIA ch. 1; CCo ch. 26]
- **An optimization is premature "if it takes more value than it adds"** — value in developer time, user time, revenue, fleet cost. [ACC ch. 5]

## 6. Refactoring vs optimizing

- **Keep refactoring and optimizing as separate commits and labels.** Refactoring keeps structure clean and "makes the software more amenable to performance tuning"; optimization "often makes code harder to understand" and is "anti-refactoring". Don't worry about a temp-to-query refactoring running a loop three times until a profiler says so. [Fowler ch. 2; CCo ch. 26; RaS ch. 1]
- **Refactors must not regress measured hot paths** — benchmark hot-path refactors before merge (`checklists/performance-change.md`). [RaS ch. 1]

## 7. Disagreements

| Debate | Positions | Apply |
|---|---|---|
| Knuth's quote as policy | OC: the quote "has been used too often to excuse weak development habits" — learning efficient idioms and using them all the time is fine; CCo, ACC, CCC: optimize late, with evidence; ACC: often misused against *all* optimization; PoSD: ignoring performance everywhere costs 5–10×; EG: the quote is "Generally overused", and "No optimization is premature if we do this within the premise of requirements." | Never use "premature optimization" to dismiss a design-level concern (round trips, N+1 queries, O(n²) on unbounded input, wrong data placement); do require a measurement for micro-tuning. |
| Readable code even if slower? | CCC 16.2: pick the readable implementation "even if the benchmark says it performs badly in a cycle with a thousand executions"; CCC 16.5 avoid "Go, Rust, C++" as languages "designed for premature optimization". | Both are dogma a strict reviewer rejects. Readable wins when the path is cold or the gap is below the budget; on a hot path at high QPS a thousand calls happen every second. Language choice follows requirements, not slogans. |
| Upfront vs later | CCo: "minority" of projects need upfront performance design; Latency and PoSD: placement and data layout must be right early; EG: think about efficiency "from the very beginning of the software design", but do deliberate optimization in a separate TFBO phase. | Upfront: budgets, placement, data model, algorithmic class. Later: code tuning, guided by profiles. |
