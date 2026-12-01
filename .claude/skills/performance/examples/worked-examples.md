# Worked examples

Short scenarios showing the workflow end to end. Numbers come from the cited books; the review comments are illustrative (mine, in italics where phrased as speech).

## 1. A PR claims "30% faster" from one local run

**Diff:** replaces a `HashMap` lookup cache with a hand-rolled open-addressing table; description says *benchmarked locally, 30% faster*.

**Review (blocking):**
- No requirement: is this endpoint missing a target? (`latency-budgets-and-compounding.md` §1)
- One run on a laptop is noise until shown otherwise: need repeated runs compared statistically, variance ≤ ~5%, baseline re-run in the same session (EG ch. 7–8: a 19% variance result was discarded; a heat wave shifted numbers 10%).
- Benchmark must assert results and use realistic keys (SMT ch. 5: six test words flattered a cache).
- Custom data structure = deliberate optimization: needs a profile showing the map on the hot path, tests, and a comment with the numbers; otherwise keep the standard map (CCo ch. 26: tunings often go negative on other toolchains).
- Ask for `templates/benchmark-report.md`.

## 2. p99 of a product page is 1.8 s, p50 is 120 ms

**Investigate:** trace shows the page fans out to 40 backend calls in parallel, plus 3 sequential calls.
- Fan-out math: if each backend is slow 1% of the time, 1 − 0.99^40 ≈ 33% of pages hit a slow leg (Lat ch. 2 tail at scale). The p99 is a backend tail problem, not page code.
- Steps: cut legs (batch calls to the same service), make the 3 sequential calls parallel where independent (Lat ch. 9: slowest + coordination instead of sum), hedge idempotent reads after the leg's p95 with capped extra load (Lat ch. 10), set per-leg timeouts with partial results (distributed-systems `resilience-patterns.md`).
- Measure client-side, open-loop, report p50/p99/max before and after (DDIA ch. 1).

## 3. Global users complain; the team wants to add Redis

**Facts:** app and Postgres in us-east-1; users in Europe and Asia; p50 for Sydney users 900 ms.
- Napkin math: Sydney–Virginia RTT ~200+ ms; a page with 3 sequential round trips to the app is already ~700 ms before any work (Lat ch. 3).
- A Redis cache next to the DB doesn't remove the user–region distance. Options in order: cut client round trips (DWA ch. 10: 25 calls → fewer; persistent connections), CDN/edge for static and cacheable responses, read replicas or regional deployments for read paths that tolerate staleness (`colocation-and-data-placement.md` §4), client-side caching.
- Cache only after the miss path is fixed; rate the origin for cache loss (distributed-systems).

## 4. Memory keeps climbing in a Go/Java service

- Leak or waste? Same load, unbounded growth = leak; spikes = waste (EG ch. 11).
- Goroutine/thread count rising with requests → look for workers that never stop (EG ch. 11: blocked send after the handler returned → OOM masked by restarts).
- Diff in-use heap profiles 30 min apart; check sub-slices holding large arrays (15.8 MB slab kept alive by one node).
- Don't start with GC flags (EG ch. 5, 11: tuning is fragile; soft limit below usage → continuous GC).

## 5. *Should we make this parallel?*

**Endpoint:** parse 5 ms → DB 15 ms → compute 30 ms.
- Amdahl: only the DB step parallelizes (P = 0.3) → max 1.4×, 1.35× at 8 cores (Lat ch. 2). The 30 ms compute step is serial: profile it; algorithm change there wins more than any core count.
- If you do parallelize CPU work: sharded workers with enough work each (EG ch. 10: one goroutine per line was ~40× slower; sharded 4 workers ~2× faster than sequential).

## 6. "Premature optimization" pushback on a design comment

**Comment on a design doc:** *the listing endpoint queries each order's items separately (N+1), up to 500 orders per page.*
**Author reply:** *premature optimization, we'll profile later.*
- This is a design-level round-trip problem, not micro-tuning: 500 × ~1 ms in-DC RTT = 0.5 s floor before any work, scaling with data (Lat ch. 2 compounding; BM ch. 4).
- Fixing it now (one join or batched query) is as simple and more readable — avoiding it is "premature pessimization" (EG ch. 1). Knuth's line is about small efficiencies in noncritical code (CCo ch. 25; ACC ch. 5).
- Resolution: batch now; leave micro-tuning of the serializer until a profile says so.

## 7. Choosing between a faster box and a code change

**Internal reporting job:** 45 min nightly, 3 users, runs on an old VM.
- CCo ch. 25: for in-house software a hardware upgrade saves tuning and maintenance; it's a valid first move. Check the requirement: does anyone need it faster than overnight? If not, stop.
- Contrast: the same 30% CPU saving in a 2,000-replica service is a recurring cloud bill and CO2e (RSE ch. 6; SMT ch. 5 total-cost ranking) — worth an engineer-week.
