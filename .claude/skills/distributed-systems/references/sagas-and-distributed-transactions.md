# Sagas and distributed transactions

Keeping data consistent when one business operation spans several services or stores: 2PC, sagas, compensation, isolation countermeasures, workflow engines. Isolation levels inside one database → `transactions-and-consistency.md`. Whether to split the data at all → **design-decisions** `modularity-and-boundaries.md`.

Format: **Rule** → *Why* (the failure it prevents) → [source]. DDIA quotes are from the Notion digest *(digest)*.

Contents: 1. First, avoid needing it · 2. Two-phase commit: what it guarantees and costs · 3. Sagas: structure · 4. Compensation · 5. Orchestration vs choreography · 6. Lack of isolation: countermeasures · 7. Durable execution and workflow engines · 8. Sagas with a monolith · 9. Disagreements

## 1. First, avoid needing it

- **If state must change atomically and consistently, keep it in one database owned by one service.** "Don't do transactions in microservices—fix granularity instead!" (FoSA). Needing cross-service transactions everywhere means the services are too small. [BM ch. 6; FoSA ch. 17; MP ch. 2; HP ch. 2]
- **Size a service so a whole business transaction runs on data it owns; if two services must update together, consider merging them before reaching for compensation.** [CAAP ch. 4]
- **Remember that failure atomicity doesn't compose.** Two atomic steps in sequence aren't atomic: signup charges the card, crashes before creating the account, and the user has paid without getting access. [TDS ch. 11]
- **Prefer a design that needs no coordination when the business tolerates it:** one self-contained event appended atomically, with other state derived from it (`messaging-and-events.md` §5; DDIA's multi-partition transfer via a request log). [DDIA ch. 11–12]
- **Decide communication, consistency and coordination together.** Synchronous + atomic + orchestrated is easiest to reason about but couples everything; async + eventual + choreographed scales but is hardest to debug. Optimizing one axis alone gives the "Horror Story" saga (async + choreographed + atomic). [HP ch. 2, 12]

## 2. Two-phase commit: what it guarantees and costs

- **2PC gives atomic commit, but blocks when the coordinator fails.** A participant that voted yes is *in doubt* and holds its locks until the coordinator recovers. "Even a timeout does not help here" *(digest)*, and a timeout abort after voting "may lead to a safety violation" (TDS). [TDS ch. 6; DDIA ch. 9]
- **Count the operational cost before using XA.** The coordinator is often a library inside the app server, which makes that server stateful. A 20-minute coordinator restart means 20 minutes of row locks; a lost coordinator log means locks until an admin decides. *heuristic decisions* break atomicity. MySQL distributed transactions run "over 10 times slower" *(digest)*. A transaction fails if any participant is down, so availabilities multiply (two 99.5% participants → 99%) and failures are amplified. [DDIA ch. 9; MP ch. 4; BM ch. 6]
- **2PC also leaks intermediate state and serializes on locks.** Commits arrive at participants at different times, so observers can see A committed and B not; under load it is "a quick way to inject huge amounts of latency". [BM ch. 6]
- **Database-internal distributed transactions are a different case.** Spanner, VoltDB and FoundationDB coordinate inside one product and "can often work quite well" *(digest)*. The argument is against heterogeneous transactions across services, brokers and vendors. [DDIA ch. 9; BM ch. 6]
- **Make the coordinator highly available if you do use 2PC, or use consensus-backed commit.** *Why:* an unreplicated coordinator is a single point of failure for every participant's locks. [DDIA ch. 9; TDS ch. 6]
- **Most brokers and NoSQL stores (Kafka, RabbitMQ, MongoDB, Cassandra) can't participate anyway.** Use outbox + sagas. [MP ch. 4]

## 3. Sagas: structure

- **Model a cross-service operation as a saga: a sequence of local ACID transactions, each triggering the next by a message.** Async messaging lets the saga finish even if a participant is temporarily down. There is no saga-level atomicity or isolation ("ACD"), only "enough information to reason about which state it's in" (BM). [MP ch. 4; BM ch. 6; TDS ch. 11]
- **Classify every step as compensatable, pivot or retriable.** Compensatable steps come before the pivot. The pivot is the point of no return (authorizing the card in Create Order). Retriable steps after it must eventually succeed. *Why:* a step after the pivot that can fail for business reasons has no clean recovery. [MP ch. 4]
- **Persist saga state and know it at all times.** Model the orchestrator as a state machine covering the happy path and each failure path; Create Order has four scenarios. With choreography, put a correlation ID on every event and project saga state from the events. [MP ch. 4; BM ch. 6; HP ch. 12]
- **Each step's DB update and its outgoing message must be atomic** (transactional outbox). [MP ch. 4; `messaging-and-events.md` §5]
- **Separate business failures from technical ones.** A saga compensates for business failures (insufficient funds). Timeouts and 500s from a dependency are retried beneath the step (`service-communication.md` §4) and escalated only when the failure is permanent. "a saga allows us to recover from business failures, not technical failures" (BM). [BM ch. 6; TDS ch. 3]

## 4. Compensation

- **Write a compensating transaction for every compensatable step, run in reverse order (T1…Tn, Cn…C1).** Read-only steps and steps followed only by always-succeeding steps need none. [MP ch. 4]
- **Compensations are semantic rollbacks, not undo.** You can't unsend an email, so send a cancellation email, and keep the aborted order's record and reason. [BM ch. 6; DDIA ch. 9, 12]
- **Make compensations idempotent and restartable.** *Why:* a crash during undo re-runs it; an undo applied before its forward operation landed must be a no-op. [TDS ch. 5]
- **Reorder steps to minimize compensation.** Put likely-to-fail steps first; award loyalty points only at dispatch; increase available credit last in Cancel Order so no other saga reads credit that might be taken back. [BM ch. 6; MP ch. 4]
- **Mix fail-backward and fail-forward.** After payment and packaging, a failed dispatch is retried (next day), then escalated to a human, not rolled back. [BM ch. 6; TDS ch. 3]
- **Have an escalation path for failed compensation.** A failed refund becomes a human task; worst case, "someone must sign and mail a refund check". [TDS ch. 3]

## 5. Orchestration vs choreography

| | Orchestration | Choreography |
|---|---|---|
| Where the flow lives | one orchestrator (state machine) | spread over participants' event handlers |
| Strengths | visible process, error handling, recoverability, no cyclic deps, simpler domain objects | loose coupling, responsiveness, scale, no central logic |
| Risks | *smart orchestrator, dumb services*; domain coupling; orchestrator scalability | hard to see the whole flow, cyclic deps, lockstep coupling on shared event sets, saga state hard to query |
| Sources | MP ch. 4; HP ch. 11; BM ch. 6 | BM ch. 6; MP ch. 4; HP ch. 11 |

- **Keep orchestrators to sequencing.** *Why:* "If logic has a place where it can be centralized, it will become centralized!" Use one orchestrator per flow (Order, Returns, Goods Receiving), not one for everything. [BM ch. 6; MP ch. 4]
- **The orchestrator owns sequencing; workers own business logic, including their own retries.** "The orchestrator should have no say about how payments are processed, including how many attempts to make". Publish success, failure and in-progress status to one output stream. [BEDM ch. 8]
- **Keep choreographed sagas to two or three services with stable ordering.** Beyond that, failures surface in a different stream than successes and in-flight state is invisible ("They work best in services with a very small number of microservices, such as a pair or a trio"). [BEDM ch. 8]
- **Write workflows as code, not in BPM GUIs.** Non-developers rarely author them, and GUI flows resist versioning and testing. Project diagrams from code. [BM ch. 6]
- **Choreography needs correlation IDs and a state projection** to answer *where is order 4567?* and to trigger compensation. [BM ch. 6]

- **Try-Confirm/Cancel (TC/C) is the other option:** each phase is a local transaction and Cancel undoes Try in business logic. Intermediate state is visible (after Try, $1 is "missing" from the sum of balances). Persist progress in a phase-status table in the debited account's DB, and handle Cancel-before-Try with a flag that makes the late Try fail. Saga is "the de-facto standard in a microservice architecture"; prefer TC/C when latency matters and steps can run in parallel. [SDI2 ch. 12]
- **Order money movements debit-first.** Crediting first lets the recipient spend money a Cancel must claw back; running both concurrently creates unrecoverable states. [SDI2 ch. 12]
- **Track every payment with an explicit, append-only status machine** (NOT_STARTED → EXECUTING → SUCCESS/FAILED) plus per-side-effect flags, and alert on orders stuck past a threshold. Without a definitive state you can't decide between retry and refund. [SDI2 ch. 11]
- **Reconcile anyway.** Nightly against PSP or bank settlement files and between internal ledgers; classify mismatches as auto-fix, known-manual or investigate. Reconciliation "is usually the last line of defense in the payment system", and "we shouldn't assume the external system is always right". [SDI2 ch. 11]
- **Keep data that must change atomically in one service's DB, even against microservice purity.** Hotel reservation + inventory: "there is only one happy path, but many failure cases". [SDI2 ch. 7]

## 6. Lack of isolation: countermeasures

Sagas expose intermediate state: **lost updates** (Create Order approves an order the Cancel saga just cancelled → shipped a cancelled order) and **dirty reads** (Cancel saga raises credit, Create saga spends it, Cancel rolls back → over the credit limit). [MP ch. 4]

| Countermeasure | How | Use when |
|---|---|---|
| Semantic lock | `*_PENDING` state set by a compensatable step, cleared by retriable or compensating step; others fail-and-retry or wait (then you need deadlock handling) | records other sagas might touch (orders) |
| Commutative updates | debit/credit instead of "set balance" | counters, balances (ignoring overdraft) |
| Pessimistic view | reorder so risky reads happen after the pivot | dirty-read risk on shared quantities |
| Reread value | optimistic check that the record is unchanged before updating, else abort and compensate | lost updates |
| Version file | record out-of-order operations and apply in the right order | commands that can arrive reversed (cancel before authorize) |
| By value | pick saga vs distributed transaction per request risk | rare high-value requests |

[MP ch. 4]

## 7. Durable execution and workflow engines

- **Consider a durable-execution engine instead of hand-written saga state machines.** It records each step's result and replays or resumes after a crash, so the code stays failure-agnostic. TDS argues hand-written sagas obscure the business logic. [TDS ch. 11]
- **Workflow code under log-replay engines must be deterministic.** No wall-clock reads, random numbers or unrecorded I/O outside recorded steps. *Why:* "on replay, the execution must follow the same path". The log grows with steps. [TDS ch. 11]
- **Steps must be idempotent: replay may repeat the last step.** Pick the equivalence you accept ("valid to duplicate last event"). [TDS ch. 11]
- **Restarting from the beginning isn't recovery when steps are time-based or nondeterministic.** Restarting signup resets a one-week delay before charging. Resume from the last save point. [TDS ch. 11]

## 8. Sagas with a monolith (during migration)

- **Sequence extractions so the monolith's step is the pivot or a retriable step, never compensatable.** *Why:* making the monolith's Create Order compensatable needs a new `APPROVAL_PENDING` state that touches every use of Order in untested code. Extract Order first, then Consumer, then Kitchen, and the compensation lives in testable services. [MP ch. 13]

## 9. Disagreements

| Debate | Positions | Apply |
|---|---|---|
| 2PC | *just say no* across services (BM); not "a viable technology for modern applications" (MP); correct but blocking, fine inside one database product, XA poor (DDIA, TDS); MP's own *by value* uses it for high-risk requests | Don't span services, brokers or vendors with XA. Accept DB-internal distributed transactions. If a business invariant truly needs atomicity across stores, first move that data into one store. |
| Orchestration vs choreography | "partly arbitrary" (ASDI); orchestration for all but the simplest (MP), "usually the preferred solution" for wallets (SDI2); choreography when several teams own the steps (BM); by workflow complexity (HP); durable execution in code (TDS) | Orchestrate (or use a durable-execution engine) when the flow has branches, compensation or must be queryable. Choreograph short, linear, multi-team flows with rare errors, and always add correlation IDs + a state projection. |
| Compensation vs state management | compensating transactions (MP, BM) vs accept eventual consistency and fix forward (HP Fairy Tale/Parallel; "Much of the real world isn't transactional") vs business compensation instead of automatic refund-and-cancel (BEDM: reorder stock, offer a discount, let the customer choose) | Prefer forward recovery and per-entity status fields when the business accepts a visible *pending/failed* state. Compensate only what must be undone (money, inventory). |
