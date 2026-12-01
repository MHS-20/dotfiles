# Service communication

How services talk: sync vs async, request/response vs events, protocol choice, retries, deadlines, discovery, composition of reads, gateways and BFFs. Failure containment (breakers, bulkheads, degradation) → `resilience-patterns.md`. Message semantics → `messaging-and-events.md`. API contract design and versioning policy → **design-decisions** `api-design.md`.

Format: **Rule** → *Why* (the failure it prevents) → [source]. DDIA quotes are from the Notion digest *(digest)*.

Contents: 1. Choose the style · 2. Sync calls: cost and when they're fine · 3. Going async without lying to the client · 4. Retries · 5. Protocols and schemas · 6. Querying across services · 7. Gateways, BFFs and meshes · 8. Discovery and load balancing · 9. Shared code and client libraries · 10. Disagreements

## 1. Choose the style

- **Decide request-response vs event-driven first, then sync vs async, then the technology.** Mixing is normal: an Order service exposes a request API and emits events. [BM ch. 4; MP ch. 3]
- **Use request-response when the caller needs the result to continue or must know about failure to compensate.** Use events to broadcast a fact and invert intent (Notifications decides to email, not Warehouse). [BM ch. 4]
- **Remember that a request may be rejected.** Call it a request, not a command that "must be obeyed". The receiving service owns its invariants. [BM ch. 4, 2]
- **Use shared data (file drop, data lake, reporting DB) for bulk or legacy interop, never as a read-write integration point.** Multi-GB files or millions of rows are fine; two services writing the same Order row is common/content coupling. [BM ch. 2, 3, 4]

## 2. Sync calls: cost and when they're fine

- **Count the availability cost of synchronous fan-out.** Availability multiplies: three 99.5% services → 98.5%; a composer over four providers → 97.5%. This holds for request/response over a broker too. [MP ch. 3, 7]
- **Count the latency cost too.** Every hop adds milliseconds, serialization and tail-latency amplification: one end-user request that waits on N backends is as slow as the slowest. Sequential calls cost the sum; parallel calls cost the max (3 × 1 s → ~1 s). [BM ch. 4; DDIA ch. 1; MP ch. 7]
- **Shorten sync chains on critical paths.** *Why:* Order → Payment → Fraud → Customer means a failure anywhere fails the purchase, and the open connections pile up. BM moved fraud detection off the purchase path into a background check. [BM ch. 4]
- **Remember that sync coupling binds instances, not just services.** If the calling instance dies, the response is lost. [BM ch. 4]
- **Sync is fine for simple systems and for answers you must have now** (the result gates the next step). [BM ch. 4; HP ch. 10]

## 3. Going async without lying to the client

- **Replicate the data you need instead of calling for it on every request**, kept fresh by subscribing to the owner's events. Restaurant menus replicate well; millions of consumers don't. Replicas don't help you *update* others' data. [MP ch. 3; DDIA ch. 12]
- **"The fastest and most reliable network request is no network request at all"** *(digest)*: subscribe to exchange-rate updates and keep a local table, instead of calling the rates service per purchase. Keep history if you'll reprocess (the rate at the time of purchase). [DDIA ch. 12]
- **Finish processing after responding:** validate locally, write state + outbox, return `PENDING` and the ID; complete via messages; let the client poll or get notified. *Why:* orders keep being created while Consumer Service is down. Cost: clients handle intermediate states. [MP ch. 3; DWA ch. 11]
- **Model operations that take minutes as async APIs** (accept, return an operation ID, poll). Long synchronous calls collide with HTTP and network timeouts. Take slow side effects (SMS for 2FA, welcome email) off the request path. [DDS ch. 2, 9]
- **For long-running work, return 202 with a status resource**, or call back later (async request-response with a reply channel). Correlate replies by storing request state in the DB, since any instance may receive the reply. [BM ch. 4; MP ch. 3; DWA ch. 11]
- **`await` on a promise is still a blocking interaction from the caller's point of view.** Don't count it as decoupling. [BM ch. 4]

## 4. Retries

- **Retry only what can succeed and only what is safe to repeat.** Retry: 408, 429, 503, connection failures before the request was sent. Retry 500/502/504 only with an idempotency key (the work may have happened). Never retry 4xx validation or auth errors ("is there any point retrying a 404"). [ADP ch. 29; BM ch. 4, 12; TDS ch. 3]
- **Use exponential backoff with a cap and jitter.** E.g. 1 s doubling, capped at 32 s and 10 attempts, plus up to 1 s random jitter (not compounded). *Why:* synchronized clients keep colliding (thundering herd), and retrying an overloaded service deepens the overload. [ADP ch. 29; BM ch. 12; DDIA ch. 7]
- **Fit retries inside the caller's deadline.** A 500 ms timeout × 3 retries with 1 s gaps can take 3.5 s; drop retries once the budget is spent. Background jobs can wait longer. [BM ch. 12]
- **Ramp traffic back gradually after an outage.** Dumping 100% back at once recreates the thundering herd; "Humans are sufficiently random that they add their own jitter, but unfortunately, machines are not". [DDS ch. 16]
- **Retry at one layer only.** *Why:* retries at every hop multiply: 3 layers × 3 attempts = 27 calls to the bottom service (reviewer judgment: implied by BM ch. 12 and DDIA ch. 7; no book gives the number).
- **Honor `Retry-After` given as seconds, not a date** (clock skew). [ADP ch. 29]
- **Retry policy follows the failure class:** transient → immediate retry; intermittent → backoff; permanent → stop, repair, resume, escalate (`time-clocks-and-failures.md` §4). [TDS ch. 3]

## 5. Protocols and schemas

- **REST over HTTP is a sensible default between services and the obvious choice at the perimeter** (caching, tooling, any client). gRPC is excellent internally when latency matters and both sides can share the schema. GraphQL belongs at the perimeter for UI aggregation, not between services. [BM ch. 5; DWA ch. 11; DDIA ch. 4]
- **Use explicit schemas and fail CI on incompatible changes** (Protolock, openapi-diff, json-schema-diff-validator, a schema registry). Schemas catch structural breaks; consumer-driven contract tests (Pact) catch semantic ones (`add` becoming `multiply`). [BM ch. 5, 9; MP ch. 10]
- **Assume old and new versions run side by side.** Servers upgrade first: requests need backward compatibility, responses need forward compatibility. Never break a field tag; new fields are optional with defaults; tolerant readers ignore unknown fields. [DDIA ch. 4; BM ch. 5]
- **Avoid RPC stacks that force lockstep client/server releases** (binary stubs with "expand-only" types, Java RMI). [BM ch. 5]
- **Don't use language-native serialization across services** (Java Serializable, pickle): it locks the language, is an RCE vector, and doesn't version. JSON loses integers above 2^53 in JavaScript (send IDs as strings too). [DDIA ch. 4]
- **Breaking changes:** emulate the old endpoint inside the new version (expand → migrate → contract), track who still calls it, and agree the timeline. Coexisting service versions only briefly (canary). Policy depth → **design-decisions** `api-design.md`. [BM ch. 5]

## 6. Querying across services

- **Use API composition for simple joins by ID; call providers in parallel.** Choose the composer: the client (same LAN), the API gateway (external queries), or a standalone service (internal or complex). [MP ch. 7]
- **Design composed reads to degrade:** essential parts (the Order) return an error or cached data; optional parts (delivery status) are omitted or cached. Composed reads aren't transactionally consistent (Order CANCELLED, Ticket not yet). [MP ch. 3, 7]
- **CQRS caveat:** a write model that updates its DB and then queues an event is a dual write; CAAP's CQRS description doesn't address it, so add an outbox or CDC. "Querying clients must be designed to expect eventual consistency." [CAAP ch. 7; MP ch. 3]
- **Switch to a CQRS view when composition needs large in-memory joins, filters on fields not every service has, or a store the owner doesn't have** (geo search). Use one when the owning team shouldn't carry a high-volume critical query. Pay for lag handling and extra stores. "use the API composition whenever possible and use CQRS only when you must" (MP). [MP ch. 7; BM ch. 13]
- **Budget fan-out for stragglers.** A 2 s p99 per leaf becomes the p95 with 5 leaves (0.99^5 = 0.95) and nearly every request at 100 leaves; one failure in 100 leaves fails almost every request. Replicate each leaf shard, cap leaf count (per-leaf overhead makes gains asymptotic). [DDS ch. 8]
- **Watch for call cycles in event/function chains.** A → B → C → A runs until a timeout "or when you run out of money". [DDS ch. 9]
- **Batch remote lookups.** A per-item loop turns a monthly report join into N network calls; add bulk endpoints or cache reference data locally. [BM ch. 3; MP ch. 7]

## 7. Gateways, BFFs and meshes

- **Use an API gateway for north-south concerns** (routing, auth, rate limiting, API keys). Keep business aggregation and protocol rewriting out of vendor gateways. Don't route east-west traffic through it (extra hop). [BM ch. 5; MP ch. 8]
- **Use one backend-for-frontend per user experience, owned by the UI team.** A central aggregating gateway becomes a shared bottleneck that bloats with per-device logic. When the same aggregation appears in a third BFF, extract a service (e.g. Wishlist). [BM ch. 14; MP ch. 8]
- **Gateways and composers need timeouts, bulkheads and circuit breakers.** *Why:* one hung service exhausts the gateway's threads and takes "The entire API" down. Compose concurrently with futures or reactive types rather than callback chains. [MP ch. 3, 8]
- **Use a service mesh for generic cross-cutting behavior** (mTLS, timeouts, retries, discovery, correlation IDs) only once you have enough services to justify it (five don't). Mesh behavior must stay generic; brokers bypass it. Ops → **devops-sre** `references/platform-and-cluster-operations.md` §7. [BM ch. 5]

## 8. Discovery and load balancing

- **Point DNS at load balancers, not at instances; avoid DNS round-robin.** *Why:* TTLs and cached entries (including the JVM's) keep sending traffic to dead hosts, and clients can't drop a sick one. Prefer the platform's discovery (Kubernetes Services, Consul). Don't roll your own. [BM ch. 5; MP ch. 3]
- **Avoid sticky sessions.** They constrain load balancing and make instance loss user-visible. Keep session state in a store. [BM ch. 13]

## 9. Shared code and client libraries

- **Don't share domain-model libraries across services.** *Why:* one change to a shared domain-object library forced every service to update and the message queues "had to be drained of their now invalid contents". Share only internal plumbing (logging); copy service templates. [BM ch. 5; MP ch. 2]
- **If you ship client libraries, let clients choose when to upgrade, and keep server logic out of them.** Separate transport concerns (discovery, retries) from service-specific code. Code that must change everywhere at once belongs in a service. [BM ch. 5]

## 10. Disagreements

| Debate | Positions | Apply |
|---|---|---|
| Sync vs async by default | "design your services to use asynchronous messaging whenever possible" (MP); events "almost as a default" but start with one (BM); REST default between services (BM ch. 5); sync fine unless chains/availability bite (BM ch. 4) | Default to async for state changes that cross services and for long work. Allow sync reads with timeouts, breakers and fallbacks. Measure chain length and availability math in review. |
| API composition vs CQRS | composition first, CQRS "only when you must" (MP) vs derived views as the integration principle (DDIA ch. 12) | Start with composition. Move a query to a view when composition needs big joins, foreign filters, special stores, or the availability math fails. |
