# System design write-up

Use for a design doc section, an RFC, or a system-design exercise. Keep the numbers; reviewers check the math. Decision framing, options table and ADR → **design-decisions** templates (link them; this template covers the distributed mechanics). Method → `references/system-design-method.md`.

```markdown
# <System / feature> — distributed design

## 1. Requirements
- Functional: <the 3–5 operations that matter, as verbs: post tweet, read timeline, …>
- Non-functional per operation: latency target (p50/p99), availability, durability (what may never be lost), freshness (what may be stale and how stale), ordering needs.
- Out of scope: <explicitly>

## 2. Load and estimates
- Users / DAU, requests per user per day → average QPS = DAU × req/day ÷ 86,400; peak = average × <2–10>.
- Read/write ratio; fan-out (e.g. followers per post, mean and max).
- Storage = items/day × size × retention × replication factor.
- Bandwidth = QPS × payload.
- Which of these drives the design (the load parameter that hurts)?

## 3. High-level design
- Components and data flow (diagram); sync vs async per edge and why.
- System of record per entity; derived stores (caches, indexes, read models) and how they're fed (outbox / CDC).

## 4. Data
- Model and store per entity; partition key and skew check; replication mode; consistency model per read and write.
- Schema/message evolution rules during mixed-version rollout.

## 5. Critical flows
For each write path: steps, transactions, idempotency key, ordering key, what happens on timeout at each hop, saga steps (compensatable / pivot / retriable) and compensations.

## 6. Failure modes
Link the filled `failure-mode-analysis.md`. Availability math for sync paths; tail math for fan-out; degraded behavior per dependency.

## 7. Scaling and capacity
Which axis for which bottleneck (vertical, replicas, partitions, decomposition); hot keys; capacity without caches; backlog drain after an outage; where this breaks at 10×.

## 8. Rollout, migration and rollback
Incremental steps (strangler / expand-migrate-contract / parallel run), data backfills, rollback including data. (Deployment mechanics → devops-sre `references/deployment-strategies-and-release-safety.md` §7.)

## 9. Observability
Correlation IDs and tracing; key metrics (latency per hop, consumer lag, DLQ depth, error and too-little-traffic alerts, per-customer anomalies).

## 10. Cost
Instances, storage, brokers, cross-region traffic; what scales linearly with load.

## 11. Open questions and risks
```

## Checks before sending

- [ ] Every "consistent", "reliable", "exactly-once" names its guarantee.
- [ ] Every number has its derivation (no unexplained "10k QPS").
- [ ] At least one alternative considered for the riskiest choice (e.g. fan-out on write vs read), with why not.
- [ ] `checklists/distributed-design-review.md` blockers all answered.
