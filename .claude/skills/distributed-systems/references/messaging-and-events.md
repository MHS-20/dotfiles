# Messaging and events

Queues, logs, delivery guarantees, idempotent consumers, ordering, publishing reliably (outbox, CDC), event design and evolution, event sourcing. Saga coordination over messages → `sagas-and-distributed-transactions.md`. Stream processing (windows, joins) → `data-pipelines.md`.

Format: **Rule** → *Why* (the failure it prevents) → [source]. DDIA quotes are from the Notion digest *(digest)*.

Contents: 1. Pick the channel and the semantics · 2. Delivery guarantees, stated honestly · 3. Idempotent consumers · 4. Ordering · 5. Publishing atomically with the state change · 6. Event design and evolution · 7. Poison messages, backlog and backpressure · 8. Event sourcing · 9. Disagreements

## 1. Pick the channel and the semantics

- **Choose the interaction style first (request/response, async request/response, one-way notification, pub/sub), then the technology.** *Why:* "trying to use Kafka for request-response really isn't a good idea"; and blocking on a reply over a broker is still temporal coupling, just with more moving parts. [BM ch. 4; MP ch. 3]
- **Commands go to point-to-point queues, events go to publish-subscribe topics.** A queue sender knows who the message is for; a topic hides who listens. Consumer groups give competing consumers within a group and fan-out across groups. [MP ch. 3; BM ch. 5; DDIA ch. 11]
- **Use a log-based broker (Kafka, Kinesis) for high-throughput ordered streams, replay and multiple independent readers. Use a classic queue (RabbitMQ/JMS) for per-message parallel work where order doesn't matter.** Logs: parallelism ≤ partition count, and one slow message blocks its partition (head-of-line). Queues: delete on ack, assume short queues, and slow down when spilling to disk. [DDIA ch. 11; BM ch. 5]
- **To share state, use an event log, not a queue.** Queue consumers each see a subset and messages vanish on ack, so nobody gets a full, replayable copy: "a message broker cannot fulfill all the functions of an event broker". A durable log can be the single source of truth that consumers materialize themselves; "Events are the data; they are not merely signals indicating data is ready elsewhere." [BEDM ch. 1–2]
- **One writer per stream** ("Each event stream has one and only one producing microservice"). Enforce with ACLs; never consume another service's internal or changelog streams. [BEDM ch. 2, 14]
- **Pick a broker for what it buys: buffering while consumers are down, redelivery after crashes, no address knowledge, fan-out.** Pay for it with a highly available component to run ("essential that the message broker is highly available" — MP) and extra ops. *Why:* an online store keeps taking orders while fulfillment is down. [MP ch. 3; DDIA ch. 4]
- **Keep the middleware dumb and the endpoints smart.** No business routing, transformation or aggregation in brokers, ESBs or gateways. *Why:* logic in centrally owned middleware means tickets, handoffs and slow delivery. [BM ch. 4–5]
- **Direct messaging (webhooks, UDP multicast, brokerless libraries) assumes both sides are online.** If the producer crashes, its retry buffer is lost; consumers must tolerate loss. [DDIA ch. 11; DWA ch. 11]

## 2. Delivery guarantees, stated honestly

- **Say *at-least-once delivery + idempotent processing*, not *exactly-once*.** Exactly-once *processing* is impossible under failures; exactly-once *processing semantics* (the outcome is equivalent to processing once) is achievable end to end. Broker claims of "exactly once delivery" deserve "really careful attention". [TDS ch. 4; BM ch. 5; MP ch. 3; SMT ch. 11]
- **Exactly-once semantics = at-least-once delivery + at-least-once processing + idempotent effect, end to end.** "The sender must not stop submitting requests until it receives a response, and the receiver must not skip processing." [TDS ch. 4; DDIA ch. 11–12]
- **"Effectively once" inside a broker is real:** commit output events, changelog updates and consumer offsets in one Kafka transaction, or store offsets in the same DB transaction as state. External side effects (third-party calls, emails) stay at-least-once. "Effectively once processing is also sometimes described as exactly once processing, though this is not quite accurate." [BEDM ch. 7]
- **Prefer idempotent producer writes to consumer-side dedup** ("scales well to all consumer applications"). If consumers must dedupe, key on a producer-generated ID, dedupe within a partition, and bound the store by TTL or size. [BEDM ch. 7]
- **Framework exactly-once stops at the framework boundary.** Microbatching or checkpoints (Spark, Flink) discard partial output internally, but emails sent, external DB writes and messages to other brokers happen again on restart. A Kafka transactional producer still emits logical duplicates if its upstream is at-least-once. [DDIA ch. 11; SMT ch. 11]
- **Choose the semantics from the domain.** Latency-sensitive alerting can resume from the latest offset (at-most-once). Payments must process everything (at-least-once + dedup). Periodic metrics tolerate occasional loss, but mass drops go unnoticed; counters don't tolerate loss. [SMT ch. 11; DDIA ch. 11]
- **Exactly-once as composition:** "executed at-least-once" (retries) plus "executed at-most-once" (idempotency keys) at the same time. SDI2 recommends exactly-once for ad billing ("discrepancies of millions of dollars") via an atomic commit of output and offsets. [SDI2 ch. 6, 11]
- **Commit consumer offsets after processing (at-least-once), not before (at-most-once).** Auto-commit every 5 s at 100 events/s can replay up to 500 events after a crash. [SMT ch. 11; DDIA ch. 11]
- **Commit only what the in-sync replicas have.** `acks=all` is durable only if ISR ≥ `min.insync.replicas`; never co-locate a partition's replicas on one node. [SDI2 ch. 4]
- **Know what "guaranteed delivery" means for your broker and configuration.** It needs durable, clustered storage. RabbitMQ clusters on high-latency networks can lose data. Producer `acks=all` trades availability for durability; `acks=0` has "limited production use cases". [BM ch. 5; SMT ch. 11]

## 3. Idempotent consumers

- **Make every consumer and every retried endpoint safe to run twice.** Duplicates come from producer retries, broker redelivery after a lost ack, offset replays, and failover. Even with tracking there are "small windows in which two workers can see the same message". [BM ch. 12; MP ch. 3; DDIA ch. 11]
- **Prefer naturally idempotent operations.** Set absolute state, not deltas: send the full cart, not *+1*. Cancelling a cancelled order is a no-op; create with a client-supplied ID. *Why:* a duplicated *+1 item* event turned quantity 2 into 3. [SMT ch. 10; MP ch. 3; TDS ch. 4]
- **Otherwise dedupe on a stable operation ID, recorded atomically with the side effect.** Use a `PROCESSED_MESSAGES` (or `requests`) table with a unique constraint, inserted in the same local transaction as the business write; the duplicate insert fails and the message is dropped. *Why:* record-then-process loses work on a crash (at-most-once); process-then-record repeats it (at-least-once). [TDS ch. 4; MP ch. 3; DDIA ch. 12; SMT ch. 10]
- **Never dedupe with check-then-act across two operations.** *Why:* two instances both see "not processed" and both charge. Use one atomic insert-if-absent / unique constraint / conditional write. [SMT ch. 10; DDIA ch. 7]
- **Notifications: assume at-least-once, dedupe by event ID, and never lose them.** Exactly-once? "The short answer is no"; "Notifications can usually be delayed or re-ordered, but never lost". Use one queue per provider or channel so one provider's outage doesn't block the others. [SDI1 ch. 10]
- **Generate the operation ID at the origin and pass it end to end** (hidden form field or hash of the form → API → DB). *Why:* a user retrying a POST over a weak mobile connection creates a new request, and TCP dedup, DB transactions and stream exactly-once don't see it as a duplicate. [DDIA ch. 12; TDS ch. 4]
- **Make the business operation idempotent, not the whole system state.** A loyalty credit of 100 points becomes idempotent by carrying `forPurchase=4567` (one credit per order). Logs and audit rows may legitimately repeat; "equivalence is in the eye of the beholder". [BM ch. 12; TDS ch. 4]
- **Look at duplicates from the user's side too.** Four or five pending card authorizations that later collapse into one may count as "exactly once" to the system, but they alarm the customer. [TDS ch. 4]
- **Store dedup markers where they can commit atomically.** RDBMS: a table in the same transaction. NoSQL: inside the aggregate/record itself (message ID in emitted events). With monotonically increasing IDs, store the max(eventId) per source aggregate; a DynamoDB conditional update does this. [MP ch. 6–7; DDIA ch. 11]
- **When processing emits nothing, still record the message ID** (a pseudo event). *Why:* otherwise message A is reapplied after B on redelivery. [MP ch. 6]
- **Stores that keep the response per key make replays safe for clients.** Stripe saves the status code and body of the first request per idempotency key "regardless of whether it succeeded or failed". [TDS ch. 4]

## 4. Ordering

- **Order per key, not globally.** Use the entity ID (orderId, userId) as partition/shard key so all its events go to one partition consumed by one consumer. *Why:* Order Created/Updated/Cancelled spread across three competing consumers can be applied Cancelled-before-Created. [MP ch. 3; SMT ch. 10; DDIA ch. 11]
- **Know that load balancing plus redelivery reorders even in "ordered" queues.** Consumer 2 crashes on m3 while consumer 1 takes m4, so m3 is redelivered after m4. If causal order matters, use one queue per consumer or a partitioned log. [DDIA ch. 11; MP ch. 3]
- **Replicate topics 3× or 5×; the partition count caps parallel consumers** (10 partitions → at most 10 consumers in a group). [DDS ch. 12]
- **Prefer pull consumers (with long polling)** ("In general, pull is better than push", ASDI ch. 4): consumers set their own pace, batch, catch up and scale out; push overwhelms slow consumers. Adding partitions needs no migration (but remaps keys), while removing them must wait out retention. Add consumers off-peak: rebalancing hundreds of consumers can take minutes. [SDI2 ch. 4, 6]
- **Partition counts are a one-way door: size them from load tests up front.** Raising them means a new topic and a migration, and the partition count caps consumer parallelism. [SMT ch. 11; DDIA ch. 11]
- **Offsets and sequence numbers don't compare across partitions.** Kafka offsets and etcd per-key revisions are logical clocks only within their partition or key. [TDS ch. 2; DDIA ch. 11]
- **If order across sources matters, carry the causal reference.** *Unfriend, then post*: the notification service may see the post first. Include the ID/version of the state the user saw, or route causally related writes through one partition. [DDIA ch. 5, 12]
- **When the broker can't guarantee order, make the consumer cope.** Buffer until gaps fill (sequence numbers without gaps), or use the version-file technique (record "cancel authorization" seen before "authorize" and skip the authorize). [BM ch. 5; TDS ch. 2; MP ch. 4]

## 5. Publishing atomically with the state change

- **Never *write the DB, then publish* (dual write).** *Why:* crash between the two leaves state and events disagreeing; concurrent writers interleave so DB and search index end up "permanently inconsistent with each other, even though no error occurred" *(digest)*. [DDIA ch. 11; MP ch. 3]
- **Use a transactional outbox: insert the message into an OUTBOX table in the same local transaction; a relay publishes it.** Polling relay: simple, "works reasonably well at low scale", costs DB load. Log-tailing relay (Debezium, DynamoDB streams): scalable, no polling. The relay is at-least-once (publish then delete or mark), so consumers dedupe. [MP ch. 3, 5]
- **Validate/serialize against the public schema before committing the outbox row.** Serializing after the fact leaves "a large number of unserializable events" stuck in the outbox; the cost is a rolled-back business write on schema failure. Never expose the internal table model as the event contract. [BEDM ch. 4]
- **Don't poll by `id > last_seen`; ids are assigned before commit.** *Why:* transactions commit out of order, so the relay skips an event committed later with a lower ID. Use a PUBLISHED flag or the transaction log. [MP ch. 6]
- **Use change data capture to make other stores followers of one system of record.** Capture the DB's log in commit order and apply it to the index, cache or warehouse. Start from a consistent snapshot tied to a log position, or replay a log-compacted topic. Triggers are "fragile" with "significant performance overheads" *(digest)*. CDC is async, so replication-lag rules apply (`replication.md` §3). [DDIA ch. 5, 11, 12]
- **Treat CDC connectors as a bootstrap, not the destination.** They expose internal models, break on the source team's DDL, and keep teams from going event-native; prefer team-owned outboxes. Query-based liberation misses hard deletes and coalesces changes; overlapping polls let "older data overwrites newer data". [BEDM ch. 4]
- **Distributed transactions with the broker are rarely available or worth it.** Kafka and most brokers don't support XA. The outbox gives the same atomicity with a local transaction. [MP ch. 3–4; DDIA ch. 9]

## 6. Event design and evolution

- **An event is a past-tense fact about the emitter's own domain; the emitter doesn't know or care who reacts.** Commands can be rejected; events can't. Validate before the fact is recorded, or split into a tentative event plus a confirmation. [BM ch. 4; MP ch. 5; DDIA ch. 11]
- **Don't block a thread waiting for a reply over a queue** ("pseudosynchronous"): it "consumes threads, complicates crash recovery, and still has to correlate responses with requests". Receive replies on a listener and correlate by ID. [CAAP ch. 6]
- **Prefer fully detailed events (what you'd share over the API) over ID-only events.** *Why:* ID-only events make every consumer call back to the emitter (domain coupling, request storms as consumers grow). Trade-offs: size (use hybrid references for large data), event stability (enrichment ties events to consumer needs), and sensitive data. Splitting PII into a second event type raises "What happens when a microservice sends the first type of event but dies before the second event can be sent?". [BM ch. 4; MP ch. 5; DWA ch. 11]
- **One event type per stream; no `type` field multiplexing schemas.** A `ProductEngagement` with nullable `watchedPreview`/`pageId` became `MovieClick`, `BookClick`, `BookBookmark`; "Event stream overhead is cheap". Needing a generic typed event is a sign the bounded context is unclear. [BEDM ch. 3]
- **Don't use events as signals (*done, go read over there*)**: "Once there are two sources of truth for a piece of data, consistency problems arise." Keep payload pointers rare for the same reason. [BEDM ch. 3]
- **Prefer entity events (keyed by entity ID, full current state) for shared state.** They compact by key, delete with tombstones, and rebuild state from the latest event per key. [BEDM ch. 2]
- **Default to full (forward + backward) schema compatibility and loosen later if needed**: "it is often far more difficult to tighten them". Use a registry (send schema IDs, not schemas). Use Avro/Protobuf/Thrift over JSON ("I do not recommend JSON"). [BEDM ch. 3]
- **For a breaking change, the producer writes a new stream** (re-creating entities in the new schema), keeps the old one for a migration window, and coordinates consumers: "the consumer will never be in a better position than the producer for resolving divergent schema definitions". Dual-write windows that never close are the risk. [BEDM ch. 3, 16]
- **Document why an event fires (triggering logic), not just its fields;** changing the trigger "often breaks the meaning of the original event definition". [BEDM ch. 3]
- **Event fields are a public contract: add optional fields, never remove or repurpose.** Run schema compatibility checks in CI (Confluent Schema Registry, protobuf rules: never change or reuse field tags; new fields optional with defaults). [BM ch. 5; DDIA ch. 4]
- **Consumers that republish must preserve unknown fields.** *Why:* decoding into a model object and re-encoding silently drops fields added by a newer producer. [DDIA ch. 4]
- **Include metadata: event ID, timestamp, aggregate type/ID, causing user, correlation ID.** These support dedup, ordering, audit and tracing. [MP ch. 5; BM ch. 6, 10]
- **Upcast old events on read instead of branching on versions everywhere** (event-sourced stores keep old shapes forever). [MP ch. 6]

## 7. Poison messages, backlog and backpressure

- **Route failures by kind:** retryable → retry queue with backoff, non-retryable → error store, retries exhausted → DLQ. "Overly aggressive retry strategies waste computing resources and can cause service overload". [SDI2 ch. 11]
- **Cap redeliveries and route failures to a dead-letter queue you can inspect and replay.** *Why:* BM's bank pricing system: one bad message crashed each worker in turn, the transacted queue returned it every time ("catastrophic failover"), and there was no maximum retry limit. [BM ch. 4]
- **Assume two workers can hold the same work item.** Visibility timeouts redeliver items whose (slow, not dead) worker hasn't finished: "you must assume that multiple workers could be operating on the same work item". Make items idempotent or lock them. [DDS ch. 12]
- **Keep retries out of the fresh-work queue.** After a stall, new work waits behind the retry backlog "like a traffic jam long after an accident"; use a separate retry queue and count deliveries per item. [DDS ch. 12]
- **Keep a queue stable: per-item processing time ÷ parallelism < interarrival time, with headroom.** One item per minute with 30 s of work drains; 1 min of work leaves no slack for bursts; 2 min grows without bound. Scale workers to ~90% of the interarrival time. [DDS ch. 11]
- **Decide what happens when producers outrun consumers: drop, buffer, or apply backpressure.** If buffering, know what happens when the buffer leaves memory. [DDIA ch. 11]
- **Close the completeness gap with reconciliation.** "While events may naturally lead to 99% completeness, for 100%, the application must periodically run auditing to find incomplete or duplicate work and remediate it." [CAAP ch. 6]
- **Monitor consumer lag and alert well before retention deletes unread messages.** A log on 6 TB at 150 MB/s fills in ~11 h at full rate; typical retention is days to weeks. A lagging consumer only hurts itself, so you can replay production logs for testing. [DDIA ch. 11]
- **Buffering covers outages only if consumer capacity exceeds producer rate.** Producer 50 rps, consumer 100 rps, 5 s outage → 250 queued events, 2.5 s to catch up; with little headroom, recovery takes forever. [SMT ch. 11]
- **Delete queues whose consumers are gone** (classic brokers keep accumulating for them). [DDIA ch. 11]
- **Queued user-facing requests go stale.** Queued "latest turnip price" requests may be useless by the time they're processed; a broker isn't a fix for a slow synchronous dependency in a user path. [BM ch. 12]

## 8. Event sourcing

- **Use event sourcing when history, audit or temporal queries pay for the cost; it's not a default.** Benefits: reliable event publishing, accurate audit log, state at any past time, retroactive features (market to past add/remove-from-cart users). Costs: learning curve, event schema evolution forever, queries need CQRS, deletion is hard. "Event sourcing isn't a silver bullet" (MP); "a host of headaches" (BM). [MP ch. 6; BM ch. 13; DDIA ch. 11]
- **Events must carry everything needed to rebuild state; every change, including creation, is an event.** [MP ch. 6]
- **One writer per event log; replay from gap-free sequence numbers.** "It is bad practice to have multiple sequencers"; determinism lets a warm standby consume the same stream and take over immediately. Make events, not commands, the durable truth (commands may be nondeterministic). [SDI2 ch. 12–13]
- **Use optimistic concurrency on the aggregate version when appending.** [MP ch. 6]
- **Snapshot long-lived aggregates; snapshots are an optimization, the log is the truth.** [MP ch. 6; DDIA ch. 11]
- **Plan erasure up front.** Crypto-shredding (per-user key, deleted on request) and pseudonymous IDs instead of emails as aggregate IDs. deletion is more about "making it harder to retrieve the data" than making it impossible *(digest)*. Depth → **security-audit**. [MP ch. 6; DDIA ch. 11]
- **Commands are validated synchronously; events are never rejected by consumers.** [DDIA ch. 11; MP ch. 6]
- **CDC vs event sourcing:** CDC extracts low-level row changes in commit order without changing the app; event sourcing records domain intent. CDC logs compact by key; event-sourced logs can't be compacted the same way. [DDIA ch. 11]

## 9. Disagreements

| Debate | Positions | Apply |
|---|---|---|
| Exactly-once | effectively-once via broker transactions (BEDM); *impossible* (common) vs semantics achievable end to end (TDS, DDIA) vs "pay really careful attention" to broker claims (BM) vs "too costly" (MP) | Never promise exactly-once *delivery*. Design at-least-once + idempotent effects with an end-to-end operation ID, and state the equivalence you guarantee. |
| Event content | full detail (BM, MP enrichment, BEDM "events are the data") vs small events with a key/claim check (CAAP) and lightweight webhook events (DWA) | Internal events between trusted services: full detail, minus sensitive fields. Public webhooks: lightweight events with a link, so forged or misrouted events leak little. |
| Event sourcing | powerful foundation (MP, DDIA) vs hard scaling option of last resort (BM) | Use for domains needing audit/history or as the basis of event-driven sagas. Otherwise publish domain events via an outbox and keep state tables. |
