---
name: distributed-systems
description: "Design, implement and review systems spanning processes, machines or services (incl. microservices) for correctness under concurrency and partial failure: timeouts, retries with backoff, clocks, leases and fencing; replication, stale reads and failover; partitioning and hot keys; isolation levels, consistency models, consensus, CAP; messaging (delivery guarantees, idempotent consumers, ordering, outbox, CDC, event design, event sourcing); sagas, 2PC, compensation; decomposition mechanics and strangler migration; sync vs async, API composition, CQRS; circuit breakers, bulkheads, degradation; batch/stream pipelines; system-design estimates. Use for any design or diff with a network call, queue, cache, second store or replica, and for duplicates, lost writes, stale reads or cascading failures. Not for whether to adopt microservices or API versioning policy (design-decisions), tuning (performance), service auth (security-audit), deploy/SLO mechanics (devops-sre)."
---

# Distributed Systems

The standard in one sentence: **write down what can fail and what each operation guarantees (safety and liveness, the consistency model, the delivery semantics), assume every remote call can time out with an unknown outcome and every message can arrive twice or out of order, and make the design correct anyway, with numbers for latency, availability and capacity.** [TDS ch. 1–4; DDIA ch. 8–9, 12]

Bar: a strict senior reviewer at a top company. Correctness under concurrency and partial failure, observability (correlation IDs, lag, error and no-traffic alerts), backward compatibility of messages and stored data, rollout/rollback and cost are first-class. No dogma: *always microservices*, *never 2PC*, *exactly-once is impossible* and *CAP says pick two* are all wrong without nuance; each rule here carries its "when not" or a stated disagreement.

## When this applies

- Any design or diff that adds a network call, a queue or topic, a cache, a second datastore, a replica, a background job or a cross-service workflow.
- Bugs that smell distributed: duplicates, lost or overwritten updates, stale reads, out-of-order events, split brain, retry storms, cascading timeouts, backlogs that never drain.
- Splitting a monolith or a database; choosing sync vs async; designing events, sagas, read models or pipelines.
- System-design work: requirements, estimates, high-level design, deep dives.

Not for: *should we split at all*, trade-off method, API contract and versioning policy, ADRs, Conway (**design-decisions**); tuning and profiling (**performance**); service-to-service authN/Z, mTLS, secrets, privacy (**security-audit**); deployments, Kubernetes, SLOs, alerting, chaos and incident mechanics (**devops-sre**); classes inside a service (**object-design**); test design (**testing**).

## Core rules

1. **Write the system model first.** Partially synchronous, crash-recovery, unreliable network (drop, delay, duplicate, reorder), untrusted clients. Algorithms correct under one model break under another. [TDS ch. 2; DDIA ch. 8] → `references/time-clocks-and-failures.md`
2. **Every remote call can end in *unknown*.** On timeout you don't know if it ran. Decide per operation: move on (at-most-once) or retry (at-least-once, so it must be idempotent). Never hide the network behind a local-call abstraction. [TDS ch. 4; DDIA ch. 4, 8; BM ch. 4] → `time-clocks-and-failures.md`
3. **Timeouts everywhere, from measured latency and a propagated deadline; retries only for retriable errors, with capped exponential backoff and jitter, at one layer.** A slow dependency is worse than a dead one. [BM ch. 12; MP ch. 3; ADP ch. 29; DDS ch. 16] → `service-communication.md` §4, `resilience-patterns.md`
4. **Contain failure: a bulkhead per dependency, circuit breakers on sync calls, load shedding, and a written answer to *what happens if this is down?* for each dependency.** [BM ch. 12; MP ch. 3; DDS ch. 6–8] → `resilience-patterns.md`
5. **Name the guarantee.** Say which consistency model (linearizable, causal, read-your-writes, eventual) and which isolation level each operation needs; *consistent* and *ACID* alone mean nothing. Check what your database really implements. [TDS ch. 9; DDIA ch. 7, 9] → `transactions-and-consistency.md`
6. **Integrity over timeliness.** Stale reads heal by waiting; lost or duplicated money doesn't. Spend coordination on invariants whose violation can't be apologized for; use compensation and apology elsewhere. [DDIA ch. 12; BM ch. 12] → `transactions-and-consistency.md`
7. **At-least-once + idempotent effects, end to end.** Generate the operation ID at the origin, carry it to the side effect, and record it atomically with the effect (unique constraint or same transaction). Never check-then-act. Don't promise exactly-once delivery. [TDS ch. 4; DDIA ch. 12; MP ch. 3; SMT ch. 10–11] → `messaging-and-events.md` §2–3
8. **One system of record; no dual writes.** Publish with a transactional outbox or CDC; derive caches, indexes and read models from the log in order. [MP ch. 3; DDIA ch. 11–12] → `messaging-and-events.md` §5
9. **Order per key, never globally.** Partition by entity ID; never order across machines by wall-clock time; carry causal references across services. [MP ch. 3; DDIA ch. 8–9, 11; SMT ch. 10] → `messaging-and-events.md` §4
10. **Locks and leaders need TTLs and fencing tokens checked by the resource.** Assume two nodes can believe they lead; use etcd/ZooKeeper/Consul, never your own consensus. [DDIA ch. 8–9; TDS ch. 10; DDS ch. 10; BM ch. 12] → `time-clocks-and-failures.md` §6
11. **Keep atomic state in one service.** Across services use sagas with explicit compensatable → pivot → retriable steps, persisted state, an outbox per step, idempotent compensations and isolation countermeasures. Avoid XA across services, brokers or vendors. [MP ch. 4; BM ch. 6; DDIA ch. 9; TDS ch. 6, 11] → `sagas-and-distributed-transactions.md`
12. **Replication lag is minutes, not milliseconds.** Route reads by the guarantee they need (read-your-writes, monotonic, consistent prefix); fence old leaders on failover; no LWW on data you can't lose. [DDIA ch. 5; TDS ch. 8] → `replication.md`
13. **Partition by the access pattern, check skew on real data, never `hash mod N` over changing nodes.** Plan for hot keys and rebalancing while serving traffic. [DDIA ch. 6; TDS ch. 7; BM ch. 13; DDS ch. 7] → `partitioning.md`
14. **Each service owns its data and deploys independently.** No shared databases or shared domain libraries; evolve messages and contracts expand → migrate → contract with CI compatibility checks; strangle monoliths incrementally. [BM ch. 1–5; MP ch. 13; DDIA ch. 4] → `service-decomposition.md`, `service-communication.md` §5
15. **Do the numbers.** Availability multiplies across sync hops (99.5%³ = 98.5%); fan-out amplifies tails (p99 → p95 at 5 leaves); capacity must survive cache loss; queues need processing/parallelism < interarrival. Estimate before you design, measure after you ship. [MP ch. 3, 7; DDS ch. 7–8, 11; DDIA ch. 1] → `system-design-method.md`

## Workflow

1. **Frame.** Requirements, load parameters (QPS, read/write ratio, fan-out, data size, growth), latency and availability targets per operation, what may be stale, what must never be lost or duplicated. Rough numbers first (`system-design-method.md`).
2. **System model and failure list.** For every dependency fill `templates/failure-mode-analysis.md`: what fails, how you detect it, timeout and retry policy, fallback, blast radius.
3. **Data.** System of record per entity, model and store, replication and partitioning scheme, consistency model per read and write (`data-models-and-storage.md`, `replication.md`, `partitioning.md`, `transactions-and-consistency.md`).
4. **Interactions.** Sync vs async per edge, idempotency keys, ordering keys, delivery semantics, outbox/CDC, event schemas (`service-communication.md`, `messaging-and-events.md`).
5. **Multi-step operations.** Saga steps classified, compensations, isolation countermeasures, or a single-service transaction instead (`sagas-and-distributed-transactions.md`).
6. **Resilience and capacity.** Bulkheads, breakers, shedding, degradation, redundancy, the availability and tail math, the cache-loss capacity check (`resilience-patterns.md`).
7. **Evolution and rollout.** Message/storage compatibility during mixed versions, migration steps, rollback path, data backfills (`service-decomposition.md`, `data-models-and-storage.md` §3; mechanics → **devops-sre** `references/deployment-strategies-and-release-safety.md` §6–7).
8. **Observability.** Correlation IDs, tracing, consumer lag, DLQ depth, too-few-requests alerts, per-customer anomalies.
9. **Review** with `checklists/distributed-design-review.md` and `references/common-mistakes.md`; write it up with `templates/system-design-writeup.md`.

Reviewing someone else's design or diff: run steps 2–8 as questions; blockers are unknown-outcome handling, missing idempotency, dual writes, missing timeouts/bulkheads, unfenced locks, and *consistent*/*exactly-once* claims without a named guarantee.

## Disagreements map (each has an Apply line)

| Debate | Where |
|---|---|
| 2PC / distributed transactions: never, DB-internal OK, or by risk | `sagas-and-distributed-transactions.md` §9 |
| Orchestration vs choreography vs durable execution | `sagas-and-distributed-transactions.md` §9 |
| Compensation vs eventual consistency with state management | `sagas-and-distributed-transactions.md` §9 |
| Exactly-once: impossible, semantics, or broker feature | `messaging-and-events.md` §9 |
| Full-detail vs lightweight events | `messaging-and-events.md` §9 |
| Event sourcing as foundation vs last resort | `messaging-and-events.md` §9 |
| CAP: "pick two"/AP-CP labels vs precise models | `transactions-and-consistency.md` §8 |
| Serializable constraints vs loosely interpreted constraints + apology | `transactions-and-consistency.md` §8 |
| Consistent hashing vs fixed partitions; partition early vs late | `partitioning.md` §7 |
| Sync vs async by default; API composition vs CQRS | `service-communication.md` §10 |
| Services decoupled vs "decoupling fallacy"; monolith first | `service-decomposition.md` §7 |

## References (load on demand)

| Topic | File |
|---|---|
| System models, unknown outcomes, timeouts, failure detection and classes, clocks, pauses, leases, fencing, safety/liveness | `references/time-clocks-and-failures.md` |
| Data models, system of record vs derived stores, evolving stored data, engines | `references/data-models-and-storage.md` |
| Leader/multi-leader/leaderless, sync vs async, read-your-writes, failover, quorums, conflicts, replication logs | `references/replication.md` |
| Keys, hot keys, rebalancing, secondary indexes, routing | `references/partitioning.md` |
| ACID in practice, anomalies and isolation, concurrency recipes, consistency models, linearizability, consensus, CAP | `references/transactions-and-consistency.md` |
| Queues vs logs, delivery semantics, idempotent consumers, ordering, outbox/CDC, event design, DLQs and backpressure, event sourcing | `references/messaging-and-events.md` |
| 2PC, sagas, compensation, orchestration vs choreography, isolation countermeasures, durable execution, sagas with a monolith | `references/sagas-and-distributed-transactions.md` |
| Splitting gate, independent deployability, coupling types, aggregates and data ownership, DB split steps, strangler migration | `references/service-decomposition.md` |
| Sync vs async, availability math, finish-after-response, retries, protocols and schemas, API composition vs CQRS, gateways/BFF/mesh, discovery, shared code | `references/service-communication.md` |
| Slow-vs-down, bulkheads, breakers, degradation, redundancy, scaling axes, caches for robustness, sizing resilience | `references/resilience-patterns.md` |
| Batch and stream pipelines, event time, windows, joins, pipeline fault tolerance, reprocessing | `references/data-pipelines.md` |
| Requirements, estimates, design steps, deep dives, interview vs real design | `references/system-design-method.md` |
| Catalog of failures with stories and fixes | `references/common-mistakes.md` |
| System design write-up template | `templates/system-design-writeup.md` |
| Failure-mode analysis per dependency | `templates/failure-mode-analysis.md` |
| Distributed design / diff review checklist | `checklists/distributed-design-review.md` |
| Worked examples | `examples/worked-examples.md` |
| Book tags, chapters read (digest vs PDF), skipped items with owners | `sources.md` |

## Related skills

- **design-decisions**: whether to split, trade-off tables, API contracts and versioning policy, ADRs, Conway's law (`modularity-and-boundaries.md`, `api-design.md`).
- **performance**: percentiles and measurement (`measuring-and-percentiles.md`), cache performance (`caching.md`), latency of replication/partitioning choices (`colocation-and-data-placement.md`), benchmarking (`benchmarking-and-profiling.md`).
- **security-audit**: authN/Z between services, mTLS, token propagation (`references/service-to-service-security.md`), secrets (`secrets-and-cryptography.md`), data privacy and erasure (`data-privacy-and-logging.md`).
- **devops-sre**: deployments, canaries, feature-flag rollout mechanics (`references/deployment-strategies-and-release-safety.md`), Kubernetes probes (`references/platform-and-cluster-operations.md` §3), SLOs (`references/slos-and-error-budgets.md`), alerting (`references/alerting-and-on-call.md`), chaos engineering (`references/capacity-and-load-testing.md` §7), incidents (`references/incident-response-and-postmortems.md`).
- **testing**: contract tests, test doubles for remote dependencies, flaky multi-service tests.
- **code-quality**: thread-level concurrency and race safety inside one process.
- **object-design**: aggregates and domain models inside a service.
