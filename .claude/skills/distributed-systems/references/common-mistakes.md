# Common mistakes

Concrete distributed-systems mistakes from the sources: how each one fails, and the fix. Use this list in design reviews and code reviews (`checklists/distributed-design-review.md` links here).

Format: **Mistake** → what happened → fix → [source].

Contents: 1. Data and consistency · 2. Messaging · 3. Communication and resilience · 4. Time, locks and leaders · 5. Decomposition and migration · 6. Operations and observability

## 1. Data and consistency

- **Dual writes (DB, then index/cache/broker).** A crash between writes, or two concurrent writers interleaving, leaves the stores permanently disagreeing with no error logged. → One system of record; outbox or CDC for everything else. [DDIA ch. 11; MP ch. 3]
- **Trusting the isolation level's name.** MySQL's repeatable read doesn't detect lost updates; nothing below serializable stops write skew (two doctors off call, a double-booked room, double spend). → Atomic updates, `FOR UPDATE` on the rows the decision reads, unique constraints, or serializable. [DDIA ch. 7]
- **Check-then-insert for uniqueness or dedup.** Both racers see "absent". → Unique constraint / atomic insert-if-absent. [DDIA ch. 7, 12; SMT ch. 10]
- **Last-write-wins on data that matters.** Concurrent writes vanish silently, and with clock skew even sequential ones do (42.004 beats 42.003). → Version vectors + merge, CRDTs, or write-once keys. [DDIA ch. 5, 8]
- **Reading from followers as if they were the leader.** A user saves a profile, refreshes, and it's gone; refreshes go "back in time"; the answer appears before its question. → Read-your-writes / monotonic / consistent-prefix techniques in `replication.md` §3. [DDIA ch. 5]
- **Promoting a lagging follower that reissues IDs.** GitHub: reused primary keys mapped to other users' rows in Redis, exposing private data. → Never let failover reuse identifiers others have seen; fence the old leader. [DDIA ch. 5]
- **Mapping *dependency unavailable* to *not found*.** A user lookup returned 404 while the DB was down, so the photo garbage collector treated every user as deleted and deleted all photos (100× the normal ~1%/day delete rate). → Distinct errors; throttle destructive jobs and add a breaker that stops deletes until a human resets it. [DDS ch. 16]
- **Money in floats, or two shards updated without atomicity.** The wallet service crashed after debiting A and before crediting B: an incomplete transfer. → Decimals, a ledger, TC/C or saga with persisted phase state. [SDI2 ch. 11–12]
- **Hand-rolled secondary indexes in a key-value store.** Partial failures desync index and data. → Derive the index from the change log. [DDIA ch. 6]
- **Coupling external API, in-memory model and storage format into one version.** Every client must upgrade in lockstep, and storage can't change or roll back. → Three versions with translation layers. [DDS ch. 16; DDIA ch. 4]

## 2. Messaging

- **Promising exactly-once delivery.** Duplicates arrive anyway (lost acks, redelivery, replay), and the airline showed 4–5 pending charges. → At-least-once + idempotent consumers keyed by an end-to-end operation ID. [TDS ch. 4; MP ch. 3; DDS ch. 2]
- **Dedup marker and side effect in separate transactions.** A crash between them loses or repeats the work. → Same local transaction (or marker stored in the record). [TDS ch. 4; MP ch. 3]
- **Polling an outbox/event table by `id > last_seen`.** Transactions commit out of ID order, so the relay skips events forever. → Published flag or log tailing. [MP ch. 6]
- **No retry cap, no dead-letter queue.** One poison message crashes every worker in turn ("catastrophic failover"; "until all of your workers are crashing"). → Max deliveries with backoff, then DLQ with tools to inspect and replay. [BM ch. 4; DDS ch. 12]
- **Competing consumers on events whose order matters.** Cancelled is applied before Created. → Partition by entity key; one consumer per partition. [MP ch. 3; DDIA ch. 11]
- **Shared domain-model library across services.** One change forces every service to redeploy and queues must be drained of now-invalid messages. → Each service owns its model; share schemas, not classes. [BM ch. 5]
- **ID-only events.** Every consumer calls the emitter back, producing request storms and coupling. → Events carry what you'd share over the API. [BM ch. 4]
- **Retries mixed with fresh work in one queue.** After a stall, new work waits behind a mountain of retries "like a traffic jam long after an accident". → Separate retry queue; newest-first when the backlog is stale. [DDS ch. 12, 16]

## 3. Communication and resilience

- **Default or missing timeouts.** A 30 s timeout plus a disabled pool-wait timeout: 40 → 800 connections in 5 minutes, site down over a feature < 5% of users touch. → Timeouts from healthy latency and page budget, pool-wait timeouts, bulkheads per dependency, circuit breakers. [BM ch. 12]
- **Retry storms.** X RPS of overload becomes 2X with retries; "What was already a bad situation has become irrecoverable"; machines retry in lockstep. → Exponential backoff + jitter, retry at one layer, breakers, ramp traffic back gradually. [DDS ch. 16; ADP ch. 29; BM ch. 12]
- **Long synchronous chains on the critical path.** Availability multiplies (99.5%³ = 98.5%), and one slow hop holds connections everywhere. → Async, replicated data, or moving checks off the path (fraud detection in background). [MP ch. 3; BM ch. 4]
- **Fan-out without tail budgeting.** A 2 s p99 per leaf becomes the p95 with 5 leaves, and nearly every request with 100. → Replicated leaves, hedging, fewer leaves, deadlines. [DDS ch. 8; DDIA ch. 1]
- ***Optional* caches that became load-bearing.** Losing the cache fails half the traffic (1,000 RPS backend behind a 50% hit rate rated at 2,000). → Rate capacity assuming cache loss (1,500 RPS here), load-test with and without caches; a new sharding function equals a full cache flush. [DDS ch. 7, 16]
- **Cache poisoning across layers you don't control.** `Expires: Never` pages stuck in browsers and ISPs. → Know every cache on the path; set headers deliberately; change URLs to escape. [BM ch. 13]
- **Business logic in the gateway or ESB.** Aggregation turns into an untested business process inside a vendor DSL owned by another team. → BFF or an explicit service/saga; dumb pipes. [BM ch. 5, 14]
- **DNS round-robin to instances.** Clients keep hitting dead hosts for the TTL. → DNS to load balancers; platform discovery. [BM ch. 5]
- **IP-based session affinity behind a proxy or NAT.** All traffic appears to come from a few IPs and replicas sit idle. → Cookie/header affinity, or none. [DDS ch. 6]

## 4. Time, locks and leaders

- **Ordering events by wall clock across machines.** → Logical clocks, sequence numbers per partition. [DDIA ch. 8; TDS ch. 2]
- **Lock without fencing, or a lease checked then acted on.** A paused holder writes after expiry and corrupts data (HBase). → Fencing tokens checked by the resource. [DDIA ch. 8]
- **Releasing a lock you no longer hold.** Slow process 1 outlives its TTL, process 2 takes the lock, process 1's plain unlock frees 2's lock, process 3 grabs it: two owners. → Unlock/renew with compare-and-swap on the version you acquired; a watchdog that exits when the TTL passes; renew at TTL/2. [DDS ch. 10]
- **Locks without TTL.** A dead holder wedges the system forever. → Always a TTL plus renewal. [DDS ch. 10]
- **Writing your own consensus or consistent store.** → etcd, ZooKeeper, Consul. [BM ch. 12; DDS ch. 10; DDIA ch. 9]
- **Building leader election where a singleton restarted by the orchestrator meets the SLA.** ~2 s/day of restarts ≈ 99.99% for crash-restarts; fine for background work. → Elect only when the singleton's availability math fails. [DDS ch. 10]
- **Automatic failover/rebalancing on aggressive timeouts.** Load spike → false death → load moves → cascade. → Tuned or adaptive detection, human-in-the-loop rebalancing. [DDIA ch. 5–6, 8]

## 5. Decomposition and migration

- **Splitting before the domain is understood.** Snap CI had to merge back. → Monolith first; extract later along proven seams. [BM ch. 3]
- **Distributed monolith.** Shared DB, lockstep deploys, one system version number. → Own data per service, expand/contract contracts, independent pipelines. [BM ch. 1, 5, 9]
- **Cross-service transactions everywhere.** → Fix granularity; keep atomic state together. [FoSA ch. 17; BM ch. 6]
- **Big-bang rewrite / second system.** It never catches up with the old one (6 months of build = 6 more months of features to copy) and gets switched off at the first bug. → Strangler fig, parallel run, toggles. [MP ch. 13; BM ch. 3; DDS ch. 16]
- **Making the monolith a compensatable saga step.** Requires new states touching every use of the entity in untested code. → Extract in an order that keeps the monolith at pivot/retriable steps. [MP ch. 13]
- **Building the whole platform before the second service.** → Pipeline with tests first; everything else on need. [MP ch. 13; BM ch. 1]
- **Partitioning by a skewed key** (surname ranges, timestamps, celebrities). → Check distribution on real data, split hot keys, use IDs. [BM ch. 13; DDIA ch. 6]
- **Deleting inputs before the whole pipeline succeeded.** You can't rerun after a later failure. → Join/complete before destructive steps; keep raw inputs. [DDS ch. 13; DDIA ch. 10]

- **Trusting broker exactly-once to absorb user retries.** A user restarting an upload produces a new message; ASDI claims "Kafka's exactly once guarantee ensures that this will not be a problem", which is wrong. → End-to-end idempotency keys. [ASDI ch. 12]
- **Merging per-host top-K lists as if they were exact.** An item ranked just below the cutoff on every host can be first globally. → Aggregate counts by key before taking top-K. [ASDI ch. 17]
- **Deleting the old copy before the new copy and its metadata are confirmed.** → Write new copy, update metadata on success, then delete. [ASDI ch. 13]
- **Expanding a live, changing recipient group without a snapshot.** Fan-out never terminates. → Snapshot membership at send time. [ASDI ch. 9]
- **Enforcing unsubscribe or blocking only on the client.** → Server-side checks. [ASDI ch. 9, 14]

## 6. Operations and observability

- **Uptime monitoring on the same infrastructure it monitors.** It goes down with the system. → External or independent checker. [ASDI ch. 9]
- **Failover that dumps a dead host's load on its neighbors**, which then die in turn (death spiral). → Headroom, shedding, capped autoscaling. [ASDI ch. 8; DDIA ch. 6]

- **No correlation ID until it's needed.** Retrofitting is painful, and cross-service logs can't be stitched together. → Generate at the edge, pass on every call and event, log in a fixed position; add tracing (OpenTelemetry) later. [BM ch. 10; DDS ch. 14]
- **Alerting only on too many errors.** A broken uploader produces 0 errors and 0 work; a 100% outage for 1% of users hides under a "1% 5xx" threshold; 4xx buckets hide an auth outage. → Alert on too little traffic or work, per-customer anomalies, zero-error-budget synthetic checks. [DDS ch. 2, 16]
- **A backlog that never drains after a short outage.** A system run near capacity turns a < 10 min outage into multi-hour latency. → Abort obsolete work with timeouts, autoscale on latency, prioritize newest. [DDS ch. 16]
- **Health checks that lie or kill.** A replica loading its cache is alive but not ready; a dependency check in liveness restarts the whole fleet when the DB blips (reviewer judgment). → Separate liveness from readiness. [DDS ch. 2, 6; MP ch. 11]
- **Clock offsets not monitored where correctness depends on clocks.** Silent data loss. → Monitor offsets, eject drifting nodes. [DDIA ch. 8]
