# Distributed design / diff review checklist

Run on any design doc or PR that adds or changes a network call, queue, cache, datastore, replica, background job or cross-service workflow. **Blockers** must be fixed before approval; the rest are questions. Details and sources live in the reference named on each line; failure stories in `references/common-mistakes.md`.

## Blockers

- [ ] **Unknown outcome handled.** For each remote write: what happens on timeout? Retried operations are idempotent with an operation ID from the origin, recorded atomically with the effect. (`messaging-and-events.md` §3)
- [ ] **No dual writes.** State + event/index/cache updated through one local transaction (outbox) or CDC. (`messaging-and-events.md` §5)
- [ ] **Timeouts on every remote call and pool wait**, derived from measured latency and the caller's deadline; retries limited to retriable errors, with backoff + jitter, at one layer. (`service-communication.md` §4)
- [ ] **No unbounded shared resource**: a bulkhead (pool) per dependency, breaker on sync calls. (`resilience-patterns.md` §1–3)
- [ ] **Locks/leases have TTL + fencing token checked by the resource**; release/renew by CAS on version. (`time-clocks-and-failures.md` §6)
- [ ] **Guarantees named**: consistency model and isolation level per operation; no bare "consistent", "ACID" or "exactly-once". (`transactions-and-consistency.md` §4)
- [ ] **Invariants protected at the right level**: uniqueness by constraint, check-then-write by serializable or row locks, cross-service invariants by one owner or a saga with countermeasures. (`transactions-and-consistency.md` §3)
- [ ] **No shared database between services; no write to another service's tables.** (`service-decomposition.md` §2–3)

## Data

- [ ] System of record per entity identified; every other copy derived from its log, in order.
- [ ] Reads that follow a user's write are routed for read-your-writes; lag of minutes is tolerated or handled. (`replication.md` §3)
- [ ] No LWW on data that can't be lost; conflicts detected and merged. (`replication.md` §6)
- [ ] Partition key checked for skew on real data; hot keys planned; no `hash mod N` over a changing node count. (`partitioning.md`)
- [ ] Stored-data and message changes are backward- and forward-compatible during mixed versions; CI checks schema compatibility; unknown fields preserved. (`data-models-and-storage.md` §3; `messaging-and-events.md` §6)

## Messaging and workflows

- [ ] Ordering key chosen; no assumption of global order or wall-clock order. (`messaging-and-events.md` §4)
- [ ] Consumers idempotent; offsets committed after processing; DLQ with max deliveries; retry queue separate from fresh work.
- [ ] Consumer lag, DLQ depth and too-little-traffic alerts exist.
- [ ] Sagas: steps classified compensatable/pivot/retriable; compensations idempotent; state persisted and queryable; correlation ID on every message. (`sagas-and-distributed-transactions.md`)
- [ ] Durable-execution code deterministic outside recorded steps.

## Communication and capacity

- [ ] Availability of the sync path computed (product of hops) and acceptable. (`service-communication.md` §2)
- [ ] Fan-out tail latency budgeted. (`service-communication.md` §6)
- [ ] Degraded behavior per dependency agreed with product ("what happens if this is down?"). (`resilience-patterns.md` §4)
- [ ] Capacity holds with the cache empty; backlog drain after an outage considered. (`resilience-patterns.md` §7)
- [ ] Queue stability: processing time / parallelism < interarrival with headroom. (`messaging-and-events.md` §7)

## Evolution, rollout, observability

- [ ] Migration is incremental (strangler, expand → migrate → contract) with a rollback path, including data. (`service-decomposition.md` §6)
- [ ] Correlation ID generated at the edge and propagated through calls and events; tracing on cross-service paths.
- [ ] Cost stated: extra infra, brokers, replicas, cross-region traffic.
- [ ] Rollout, canary and alert mechanics → **devops-sre** `checklists/release-change-review.md`, `checklists/alert-review.md`; auth between services → **security-audit**.
