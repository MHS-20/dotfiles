# Resilience patterns

Containing failures so one bad dependency can't take the system down: timeouts (§ in `time-clocks-and-failures.md`), bulkheads, circuit breakers, load shedding, graceful degradation, redundancy, caching for robustness, scaling axes. Retry policy → `service-communication.md` §4. SLOs, chaos experiments and incident process → **devops-sre** (`references/slos-and-error-budgets.md`, `capacity-and-load-testing.md` §7, `incident-response-and-postmortems.md`).

Format: **Rule** → *Why* (the failure it prevents) → [source].

Contents: 1. Slow is worse than down · 2. Bulkheads and load shedding · 3. Circuit breakers · 4. Graceful degradation · 5. Redundancy and isolation · 6. Scaling axes · 7. Caching for robustness and its traps · 8. How much resilience

## 1. Slow is worse than down

- **Design for slow dependencies, not just dead ones.** "systems that just act slow are much harder to deal with than systems that just fail fast. In a distributed system, latency kills." *Why:* AdvertCorp (6,000–7,000 req/s peak): a slow turnip-ads service used by < 5% of customers exhausted a shared HTTP pool, 40 → 800 connections in 5 minutes, and the whole site went down. [BM ch. 12]
- **Guard every synchronous call with a timeout, a cap on outstanding requests to that dependency, and a circuit breaker.** At the cap, fail immediately; more calls to a saturated service are pointless. [MP ch. 3; BM ch. 12]

## 2. Bulkheads and load shedding

- **Give each downstream its own connection/thread pool "at the very least".** *Why:* with one shared pool, one slow downstream starves calls to healthy ones. "bulkheads are the most important of the patterns": breakers and timeouts free resources, bulkheads stop them being exhausted in the first place. [BM ch. 12]
- **Shed load before saturating.** Rejecting some requests early keeps an important service from becoming the bottleneck for everything upstream. [BM ch. 12]
- **Watch for isolation you lost by co-location:** services on one host, logically separate databases on shared DB infrastructure, VMs on one SAN. [BM ch. 12]

## 3. Circuit breakers

- **Put circuit breakers on synchronous downstream calls** (BM: "mandating circuit breakers for all your synchronous downstream calls"). Count timeouts and selected 5xx as failures; trip on an error-rate threshold; fail fast while open; probe (half-open) and close after healthy responses. Use library defaults everywhere, then tune per dependency. [BM ch. 12; MP ch. 3, 8]
- **Decide what an open breaker means per call:** queue for later (async jobs), fail fast with an error, or degrade (hide the feature). AdvertCorp automatically showed *can't show turnip ads now* and kept the rest of the site up. [BM ch. 12]
- **Scope breakers per dependency and align them with bulkheads** (one per downstream legacy system). [BM ch. 12]
- **Use breakers as operational switches too:** open them manually for planned maintenance, and check breaker state before starting a multi-step operation that needs that dependency. [BM ch. 12]

## 4. Graceful degradation

- **For every page or operation that depends on several services, write down "What happens if this is down?"** It's a business decision. Stock service down → still sell and sort it out later. Cart down → show the listing and hide the cart ("Be Back Soon!"). A page that fails when any of N services fails is less available than a monolith. [BM ch. 12]
- **Serve fallbacks: cached or static data, partial responses, defaults.** The recommendation service falls back to a backup group that serves static recommendations from a local file when the DB is down; the API composer omits non-essential parts. [TDS ch. 12; MP ch. 3, 7]
- **Decide the business fallback for each dependency consciously** (retry, defer, degrade, refuse). Deferring payment validation "must be a conscious business decision". [SMT ch. 2]
- **Keep a static snapshot for total outages** (the Guardian crawled its live site into a static version it could serve). [BM ch. 13]

- **Rate-limit server-side or at the gateway, never only in the client.** Pick the algorithm by burst behavior: token bucket allows short bursts (Amazon, Stripe); leaky bucket gives a steady outflow; fixed window lets twice the limit through at window edges; sliding-window log is exact but memory-hungry; sliding-window counter approximates well (Cloudflare: 0.003% wrong decisions over 400M requests). Keep counters in Redis with TTL, make check-and-increment atomic (Lua or sorted sets; a read-check-write loses updates), and share them across limiter instances rather than using sticky sessions. Return 429 with remaining-quota and retry-after headers. [SDI1 ch. 4]
- **Set broker quotas** so one chatty producer or a replaying consumer can't saturate the cluster (e.g. ≤ 20% CPU per client), but size them for producers fed by external input, which drop data when throttled. [BEDM ch. 14]
- **Scale consumers on lag with hysteresis**, at most every few minutes; twitchy scaling of short-lived consumers causes rebalance storms that stall the group. [BEDM ch. 9, 14]

## 5. Redundancy and isolation

- **Make the application more reliable than its infrastructure through redundancy, and keep replicas stateless and equivalent** so any replica can serve any request and any can be killed on scale-in. Remove singletons, local volumes, fixed IPs and per-replica locks first: "The number one enemy of replication is the Singleton pattern and variations thereof". [CAAP ch. 1, 3]
- **Cap aggregate connections to a fragile downstream centrally, not per replica.** A system of record allowing 10 connections, with each replica pooling 10, crashes at N replicas × 10. Route through one integration service or a queue. [CAAP ch. 3]
- **Use a queue as a load leveler in front of a fixed-rate writer.** Black Friday: an order-management library shared the app-server thread pool; the OMS database could only write orders at a fixed rate, the pool filled with waiting writes, and "the entire system" crashed. Extracting OMS behind a queue isolated it. [CAAP ch. 10]

- **Two replicas is the floor for any availability SLA.** 99.9% allows 1.4 min/day; one instance with hourly deploys would need 3.6-second rollouts. [DDS ch. 6]
- **Separate liveness from readiness.** A replica loading its cache or connecting to the DB is alive (don't kill it) but not ready (don't route to it). [DDS ch. 2, 6]
- **Rate-limit at the edge: low anonymous limits, higher authenticated ones, 429 with remaining quota.** Much overload is self-inflicted: "a developer misconfiguring a client or a site-reliability engineer accidentally running a load test against a production installation". [DDS ch. 6]
- **Shard to contain poison requests, not only for capacity.** Poison traffic takes down every replica of a replicated service, but only one shard of a sharded one. Shard work queues and roll out workers shard by shard. [DDS ch. 7, 12]
- **Run at least two instances of everything stateful or user-facing, in different availability zones;** add regions only if the business needs it and you've done the replication design (`replication.md`). Match provider SLAs to yours: you can't promise ≤ 4 h downtime a quarter on a provider promising 8 h. Consider a DR plan with another supplier. [BM ch. 12]
- **Isolation costs infrastructure, tooling and new failure modes** (a broker to run). Buy it where the dependency's failure would otherwise propagate. [BM ch. 12]
- **A replicated majority-voter is what makes redundancy work.** Three gates plus a replicated majority gate; a single coordinator would just move the single point of failure. [TDS ch. 8]
- **Cloud-native means scalable and reliable by construction, not by hosting.** Lift-and-shift onto a platform with autoscalers and load balancers doesn't make an app reliable unless the app detects and handles failure itself. [TDS ch. 12]

## 6. Scaling axes (cheapest first)

| Axis | Do | Watch for |
|---|---|---|
| Vertical | bigger box (quick on cloud) | more cores ≠ faster for single-threaded code; no robustness gain; cost |
| Horizontal duplication | LB + copies, competing consumers, read replicas | blunt (copies everything); sticky sessions |
| Data partitioning | shard by key | robustness unchanged per shard; key skew; cross-shard queries; hard to change |
| Functional decomposition | extract the constrained function into a service | biggest code impact, more moving parts |

- **Try the cheap axes first; exhaust them before functional decomposition** unless org scaling also needs it. Confirm the bottleneck with a load test before and after. [BM ch. 13; DDIA ch. 1]
- **Rearchitecting at each order of magnitude is normal, not failure.** Building for massive scale up front "can be disastrous" (Gilt's Rails monolith served it for two years). [BM ch. 13; DDIA ch. 1]
- **Autoscale for failure first (keep ≥ N instances), then for load; scale down slowly.** Know the scale-up lag vs warning time (2 min of warning with 10 min to scale means keeping headroom). Mechanics → **devops-sre** `references/capacity-and-load-testing.md` §4. [BM ch. 13]

## 7. Caching for robustness and its traps

- **A cache can keep you up when the origin is down, if you don't evict stale data** (availability over consistency). Decide that per data type. [BM ch. 13]
- **Cache in as few places as possible.** Nested caches compound staleness (1 min server + 1 min client = 2 min), and every extra layer is another place to invalidate. "The ideal number of places to cache is zero." [BM ch. 13]
- **Make invalidation observable.** With notification-based invalidation, send heartbeat events so consumers can tell *nothing changed* from *the channel is dead*. [BM ch. 13]
- **Know the full path cached data takes, including CDNs, ISPs and browsers.** *Why:* BM's AdvertCorp bug stopped overriding a legacy `Expires: Never` header; pages stuck in users' browsers until the URLs were changed. [BM ch. 13]
- **Rate capacity as if the cache were gone, and load-test with and without it.** A 1,000 RPS backend behind a 50%-hit cache *does* 2,000 RPS until the cache dies; rate it at 1,500 RPS to survive losing half the cache. Expect cold caches after deploys, and expect a new sharding function to act like "a complete cache failure". Treat any cache that load depends on as required infrastructure. [DDS ch. 7, 16]
- **Shorter TTLs multiply origin load** (5 min → 1 min = 5× calls). When a cache fails, it can be safer to disable features than to let the full load hit the origin. Cache performance tuning → **performance** `references/caching.md`. [BM ch. 13]
- **Write-behind caches risk losing data and blur the source of truth;** prefer write-through on the server side. [BM ch. 13]

## 8. How much resilience

- **Size resilience to the requirement:** a twice-a-month report can be down for a day; an intranet doesn't need zero-downtime deploys. State the requirement first: percentile latency at a given load ("90th-percentile response time of 2 seconds when handling 200 concurrent connections per second"), availability, data durability. [BM ch. 12]
- **Plan backlog recovery.** A system run near optimal load turns "a short outage, say less than 10 minutes" into multi-hour latency; abort obsolete work with timeouts, autoscale on latency, serve newest first. [DDS ch. 16]
- **Optimize recovery, not just prevention.** Fast rollback plus good monitoring often beats more pre-production tests (MTTR over MTBF). [BM ch. 9, 12]
