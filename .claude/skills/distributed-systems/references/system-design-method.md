# System design method

How to go from a vague requirement to a defensible distributed design: requirements, load parameters, back-of-envelope estimates, high-level design, deep dives, and how interview exercises differ from real design. The write-up template is `templates/system-design-writeup.md`; the decision record and options table → **design-decisions**.

Format: **Rule** → *Why* (the failure it prevents) → [source].

Contents: 1. Requirements and load parameters · 2. Estimates and numbers to keep · 3. Design steps · 4. Scaling choices in order · 5. Deep-dive checklist · 6. Interview vs real design

## 1. Requirements and load parameters

- **Describe load with the few parameters that drive the design before talking about scale.** it is "meaningless to say" that X is scalable *(DDIA digest)*. Twitter 2012: posting was 4.6k/s on average (12k peak) but timeline reads were 300k/s, and the fan-out (75 followers on average, 30M for celebrities) was the real parameter. [DDIA ch. 1]
- **State latency as percentiles at a stated load, plus availability and durability per operation.** E.g. "90th-percentile response time of 2 seconds when handling 200 concurrent connections per second". Averages hide the users who wait; in a multi-request user experience, the per-request p99 becomes the end-to-end p90 or even p50. Measurement method → **performance**. [BM ch. 12; DDIA ch. 1; DDS ch. 2]
- **Ask what may be stale, for how long, and what must never be lost or duplicated.** Those answers pick the consistency model and delivery semantics (`transactions-and-consistency.md`, `messaging-and-events.md`). [DDIA ch. 9, 12; DDS ch. 2]
- **Size resilience to the requirement, not to the maximum.** A twice-monthly report can be down a day; checkout can't. [BM ch. 12]
- **Make latency attributable, not just measured.** Know where time goes per hop, and measure queue time separately from processing time (scale out vs optimize). [DDS ch. 2, 14]

## 2. Estimates and numbers to keep

- **Keep the reference numbers handy:** 2^10/20/30/40/50 ≈ KB/MB/GB/TB/PB. Latency: memory reference 100 ns, 1 MB sequential from memory 250 µs (2020: ~3 µs), same-datacenter round trip 500 µs, disk seek 10 ms (2020: 2 ms), 1 MB sequential from disk 30 ms, California↔Netherlands round trip 150 ms. Availability: 99% = 14.4 min/day; 99.9% = 1.44 min/day (8.77 h/yr); 99.99% = 8.64 s/day (52.6 min/yr); 99.999% = 5.26 min/yr. "Avoid disk seeks if possible"; compress before sending over the internet. [SDI1 ch. 2]
- **Round aggressively, write the assumptions down, label units** ("Precision is not expected"). Worked example: 150M DAU × 2 posts/day ÷ 86,400 ≈ 3,500 QPS, peak ≈ 7,000; 10% with 1 MB media → 30 TB/day, ~55 PB in 5 years. URL shortener: 100M/day → ~1,160 writes/s, 11,600 reads/s at 10:1, 365 billion keys in 10 years → 7 base-62 characters. A CDN bill can dominate: 5M DAU × 5 videos × 0.3 GB × $0.02/GB = $150,000/day. [SDI1 ch. 2, 8, 14]
- **Estimate QPS, storage and bandwidth with explicit derivations.** Average QPS = DAU × requests/user/day ÷ 86,400; peak = 2–10× average; storage = items/day × size × retention × replication factor. Pick the parameter that hurts (writes, fan-out, data size, hot keys).
- **Availability across sync hops multiplies:** 99.5%³ = 98.5%; composer + 4 providers at 99.5% = 97.5%. [MP ch. 3, 7]
- **99.9% availability = 1.4 min of downtime per day; single-instance deploys can't meet it.** [DDS ch. 6]
- **Fan-out turns per-leaf tails into common latency:** p99 per leaf → p95 at 5 leaves (0.99^5), nearly always at 100. [DDS ch. 8; DDIA ch. 1]
- **Remote reads cost 30–300 ms network + 20–400 ms security + 10–50 ms data per hop**, "up to one second" for a cross-service lookup chain. [HP ch. 10]
- **Remote state caps throughput:** ~65 µs SSD reads give ~15.4k req/s per thread; a 1 ms round trip cuts that to ~939. [BEDM ch. 7]
- **Clock skew is tens of ms to seconds; NTP on a LAN drifts a few ms per 15 minutes, over the internet ±100 ms.** Never design on wall-clock ordering. [DDIA ch. 8; BEDM ch. 6]
- **Queues are stable only if processing time ÷ parallelism < interarrival time;** buffer headroom = consumer capacity − producer rate (50 rps producer vs 100 rps consumer: a 5 s outage drains in 2.5 s). [DDS ch. 11; SMT ch. 11]
- **Cache-assisted capacity isn't capacity:** rate a 1,000 RPS backend behind a 50% hit cache at 1,500, not 2,000. [DDS ch. 7]
- **Size pub/sub fan-out by CPU, not just memory** (Nearby Friends: memory needs 2 servers, CPU needs ~130). Count operations, not requests: a transfer is two DB writes. Batching client telemetry cut write QPS 15× (3M → 200K). [SDI2 ch. 2, 3, 12]
- **Same throughput can mean different systems:** 100k req/s × 1 kB ≠ 3 req/min × 2 GB. [DDIA ch. 1]

## 3. Design steps

- **Clarify requirements before drawing anything:** "Answering without a thorough understanding of the requirements is a huge red flag". Then high-level design, then deep dives on the riskiest parts, then name the bottlenecks; never present a design as finished. "Over-engineering is a real disease." [SDI1 ch. 3]

1. **Clarify scope and requirements** (functional verbs, non-functional numbers, what's out of scope).
2. **Estimate** (above) and name the dominant load parameter.
3. **Sketch the high-level design:** clients, entry (gateway/BFF), services by data ownership, stores, caches, queues; mark sync vs async per edge (`service-communication.md`).
4. **Choose data layout:** system of record per entity, model, partition key, replication, consistency per operation (`data-models-and-storage.md`, `partitioning.md`, `replication.md`).
5. **Walk each critical write path for failures:** timeouts, idempotency, ordering, saga steps (`templates/failure-mode-analysis.md`).
6. **Deep-dive the riskiest component** with alternatives and numbers (fan-out on write vs read, cache strategy, hot keys).
7. **Close with bottlenecks at 10×, observability, rollout/migration, cost.**

- **For connection-holding servers (chat, sync), plan reconnection storms and isolate the one stateful tier.** Dropbox ran over 1M connections per machine, and a crash means every client reconnects elsewhere, slowly. Keep everything else stateless. [SDI1 ch. 12, 15]
- **Choose fan-out on write vs read by the read/write ratio and the fan-out distribution, and plan a hybrid for outliers.** Push gives fast reads but wastes work on inactive users and hits the hot-key problem; pull is cheap until read time [SDI1 ch. 11]. Twitter moved from read-time merge to write-time fan-out (reads ~65× posts), then exempted celebrities from fan-out and merged their tweets at read time. Caches, indexes and materialized views all "shift the boundary between the read path and the write path" *(DDIA digest)*. [DDIA ch. 1, 12]

## 4. Scaling choices in order

- **Classic first moves:** separate web and data tiers; stateless web tier behind a load balancer ("A stateless system is simpler, more robust, and scalable"); replicas for reads; cache read-heavy data; CDN for static assets with an origin fallback; queues to decouple slow work; shard when writes or data outgrow a node; multiple datacenters with geo-routing. Default to a relational DB and pick NoSQL for a stated reason. [SDI1 ch. 1]

- **Cheapest first: vertical → replicas/duplication → partitioning → functional decomposition.** Confirm the bottleneck with a load test first. Rearchitecting at each 10× is normal; building for hypothetical scale is waste, and "In an early-stage startup or an unproven product it's usually more important to be able to iterate quickly" *(DDIA digest)*. [BM ch. 13; DDIA ch. 1]
- **Keep the database on one node until cost or availability forces distribution** (DDIA's "common wisdom", which may change as tools improve). If the data fits on one machine, "keep things on a single machine" *(DDIA digest)*. Distribute for fault tolerance and geo-latency too, not only scale. [DDIA ch. 1, 8]
- **A singleton restarted by the orchestrator may be enough** for background work (~99.99% under crash restarts); interactive paths need replicas or election. [DDS ch. 10]
- **Prefer elasticity by construction:** the app must detect and handle failure; hosting on an elastic platform alone doesn't make it reliable. [TDS ch. 12]

## 5. Deep-dive checklist

- Hot keys and skew (celebrities, today's partition, viral items) → `partitioning.md` §3.
- Duplicates and unknown outcomes on every retried write → `messaging-and-events.md` §3.
- Read-your-writes after user actions → `replication.md` §3.
- Cache: hit rate assumption, invalidation path, capacity without it, stampede on cold start → `resilience-patterns.md` §7.
- Cross-service invariants: one owner, saga, or apology → `sagas-and-distributed-transactions.md`.
- Backlog after an outage: does it drain? → `resilience-patterns.md` §8.
- Schema/message evolution during rollout → `data-models-and-storage.md` §3.

## 6. Interview vs real design

- **What real designs need that interviews skip** (ASDI): migrations with idempotent endpoints, checkpoints and log-and-continue; using the organization's existing Kafka rather than adding RabbitMQ; team boundaries that bend architecture (a CDN served WebP by User-Agent, so teams proxied images through a backend, which "negates most of all the benefits of a CDN"); constraints that must ship in v1; client-side logic that can't be CI/CD'd; autoscaling that is "tricky to use in practice", so scale to a cap and alert. [ASDI ch. 4, 7, 9, 10, 12, 13]
- **Interviews reward breadth, explicit trade-offs and estimates in 45 minutes; real designs need failure analysis, migration, rollout, ownership, cost and observability.** Don't ship an interview-shaped design. Use the write-up template's sections 6–10 for production work. (Reviewer judgment; interview coaching itself is out of scope for this skill.)
