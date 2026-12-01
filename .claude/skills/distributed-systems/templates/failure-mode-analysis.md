# Failure-mode analysis (one row per dependency)

Fill this for every network dependency, datastore, broker and cache an operation touches, before review. Each column maps to a rule: detection and timeouts (`time-clocks-and-failures.md` §3), retries (`service-communication.md` §4), containment and fallback (`resilience-patterns.md`), duplicates (`messaging-and-events.md` §3).

## Operation: `<name>` — target p99 `<ms>`, availability `<%>`, deadline `<ms>`

| Dependency | Call style (sync/async) | Failure modes (down / slow / wrong / duplicate / reordered) | Detection (timeout value, health signal) | Retry policy (which errors, backoff, cap, layer) | Idempotency key / dedup | Containment (pool size, breaker, shed) | Fallback / degraded behavior | Blast radius if it fails | Owner / runbook |
|---|---|---|---|---|---|---|---|---|---|
| e.g. Payments API | sync | 5xx, timeout with unknown outcome, slow p99 4 s | 800 ms timeout (healthy p99 300 ms), breaker at 50% errors / 20 calls | 503/timeout: 2 retries, 100 ms × 2^n + jitter, only here | `paymentAttemptId` from client, stored with charge | own pool of 20; breaker; reject > 200 in flight | order stays `PAYMENT_PENDING`; async retry job; user sees "processing" | checkout only | payments on-call |
| e.g. Order events topic | async | broker down, consumer lag, duplicates, out-of-order | lag alert > 5 min, DLQ depth > 0 | consumer: 5 deliveries then DLQ | `eventId` in `processed_events` (same txn) | partition by `orderId` | outbox buffers while broker down | delayed emails, delayed search index | platform team |

## Checks after filling

- [ ] Availability math: product of sync dependencies on the path ≥ target? If not, which edge goes async, gets a fallback, or is cached?
- [ ] Tail math: if the operation fans out to N calls, what does each call's p99 become end to end?
- [ ] Every retried call is idempotent, and its key originates at the caller.
- [ ] Every timeout fits inside the deadline, including retries.
- [ ] A slow dependency (not just a dead one) can't exhaust shared threads or connections.
- [ ] The *unknown outcome* case has a resolution path (status query, reconciliation job, human).
- [ ] Losing the cache doesn't overload the origin (capacity rated without it).
- [ ] What the user sees in each degraded state is written down and agreed with product.
