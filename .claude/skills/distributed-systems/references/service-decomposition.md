# Service decomposition mechanics

How to split a system once the decision is made: boundaries that keep services independently deployable, coupling to avoid, splitting the database, data ownership, and migrating a monolith incrementally. *Whether* to split, monolith vs services, granularity trade-offs and Conway's law → **design-decisions** `modularity-and-boundaries.md`, `team-and-architecture.md`. Refactoring steps inside the code → **refactoring**.

Format: **Rule** → *Why* (the failure it prevents) → [source].

Contents: 1. Gate: why are we splitting? · 2. Independent deployability is the test · 3. Coupling to design out · 4. Aggregates and data ownership · 5. Splitting the database · 6. Migrating a monolith · 7. Disagreements

## 1. Gate: why are we splitting?

- **Name the goal and check cheaper options first.** Scale: more copies of the monolith behind a load balancer. Team contention: modularize. "Microservices are not the goal." Decision depth → **design-decisions**. [BM ch. 1, 3; MP ch. 1]
- **Don't split an unclear or young domain.** *Why:* Snap CI drew boundaries from a similar product, changes kept crossing services, they merged back into a monolith, and re-split a year later with stable boundaries. Startups "should almost certainly begin with a monolithic application" (MP). [BM ch. 1, 3; MP ch. 1]
- **Count the microservice tax before paying it:** dev laptops run 4–5 JVM services, not 20; more infrastructure, licenses and on-call; reporting gets harder; end-to-end tests lose value. One person out of a five-person team on platform work is 20% of capacity. [BM ch. 1]

## 2. Independent deployability is the test

- **Each service must be deployable alone, routinely.** That needs "explicit, well-defined, and stable contracts" and no shared database. *Why:* services that must deploy together form a distributed monolith with "all the disadvantages of a distributed system, and the disadvantages of a single-process monolith". [BM ch. 1; MP ch. 1]
- **Treat lockstep deploys, a shared "system version" and shared e2e test gates as coupling alarms.** "Now you have 2.1.0 problems". Teams that never deploy alone stop noticing the coupling. [BM ch. 5, 9]
- **Don't share a database between services; "sharing databases is one of the worst things you can do"** for independent deployability. Instances of the same service sharing one is fine. Read-only static reference data (country codes) is the tolerable exception. [BM ch. 1, 2, 8]
- **Process boundaries don't create decoupling by themselves.** Services stay "strongly coupled by the data they share": a new field in a shared record changes every service that uses it. The Kitty problem: a cross-cutting feature (kitten delivery, allergy rules) touched every taxi service. Judge coupling by how often contracts and shared data change, and give services internal components that can absorb new variants. [CA ch. 27]

## 3. Coupling to design out

| Coupling | Sign | Fix |
|---|---|---|
| Domain (calls another service's functionality) | one service calls many downstreams | fine in moderation; send minimal data |
| Temporal | caller needs callee up now | async messaging, replicated data |
| Pass-through | A sends data via B only because C needs it (Shipping Manifest via Warehouse) | call C directly, let B build C's input from its own contract, or pass an opaque blob |
| Common | shared DB/files; two services set the same Order status | one owning service; others send requests it may reject |
| Content | a service writes another's tables directly | never; go through the owner's API |

[BM ch. 2, 4]

- **A CRUD wrapper over a table is a smell.** Behavior has leaked to callers, who now manage state transitions across services. [BM ch. 2; MP ch. 2]
- **Remove god classes before splitting.** Give each service its own model of the entity (Order → Ticket in Kitchen, Delivery in Delivery), not a shared Order library or an anemic Order data service. [MP ch. 2, 13]

## 4. Aggregates and data ownership

- **One aggregate is owned by exactly one service; one transaction creates or updates one aggregate.** This keeps transactions local and turns cross-aggregate updates into sagas. Keep aggregates fine-grained: a Consumer aggregate containing all Orders serializes a customer's updates and blocks decomposition. [MP ch. 5; BM ch. 2]
- **Reference other aggregates by ID, never by object reference.** Make cross-service references explicit: a URI or `soundcloud:tracks:123` beats a bare `CustID` column. [MP ch. 5, 13; BM ch. 2]
- **The owner of data is the service that writes it.** With several writers, pick one: a single writer service for shared tables like Audit, table split, delegate, or service consolidation. Each has costs (HP table). [HP ch. 6, 9]
- **Read others' data through their API, a replicated copy fed by events, a replicated in-memory cache (small, static data: 500 MB × 5 instances = 2.5 GB), or a deliberately shared data domain.** Pick by volume, update rate and freshness. Remote reads can cost 30–300 ms network + 20–400 ms security + 10–50 ms data, "up to one second". [HP ch. 10; MP ch. 3]
- **Publish core business data to streams first and materialize it back, even in the producing service.** Later splits then need no data migration: the reviews service can split out and swap its search store, both fed from the same streams. Never let another service read your state store directly. [BEDM ch. 4, 7, 13]
- **Replacing in-process calls line-for-line with synchronous calls builds a distributed monolith.** [BEDM ch. 1]
- **Expose a contract, not your schema, even to reporting.** Push a minimal, consumer-shaped subset to a reporting DB and keep it compatible like any endpoint. [BM ch. 3; HP ch. 6]
- **Do the connection math before splitting over one DB.** 50 services × 10 pool × 2 instances = 1,000 connections vs the monolith's 200; set per-service quotas. [HP ch. 6]

## 5. Splitting the database

- **Decide data extraction viability before extracting code.** Code first is common and delivers sooner; data first de-risks joins, integrity and transactions. [BM ch. 3]
- **Split evolutionarily:** (1) assign tables to data domains, (2) one schema per domain (synonyms as visible temporary coupling), (3) separate connections so each service reaches only its schema ("the most difficult" step), (4) move schemas to separate servers, (5) switch over. Merge domains whose tables are too entangled. [HP ch. 6]
- **Budget for what the DB used to do:** joins move into services (bulk lookups, local caches), foreign keys disappear (soft deletes, copy the needed field at write time), cross-table transactions become sagas or must stay together. [BM ch. 3; MP ch. 13]
- **Run schema changes as versioned, ordered, idempotent migrations** (Flyway, Liquibase). Additive changes are safe; drops, renames and retypes break every reader. [BM ch. 3; HP ch. 6; DDIA ch. 4]

## 6. Migrating a monolith

- **Strangle, don't rewrite.** Intercept calls and route migrated functionality to new services; the monolith is unaware. "the only thing a Big Bang rewrite guarantees is a Big Bang!" Deliver value per extraction. Stop when the monolith no longer hurts. [BM ch. 3; MP ch. 13]
- **Extract by expected value and ease:** what changes most (volatility hotspots), what limits load, what unblocks other extractions. Make the first one or two easy. If the easiest extraction fails, reconsider the plan. [BM ch. 3; MP ch. 13]
- **Keep monolith changes small:** replicate moved data back into the monolith (read-only columns kept up to date by events) so only write sites change. Use an anti-corruption layer both ways. [MP ch. 13]
- **Split the data before extracting components that talk through a shared database.** [CAAP ch. 10; BM ch. 3]
- **Extract to a macro service along seams first, then split further.** Replace-as-microservice steps: code-freeze the function, build the service, canary it, make the monolith call it, move callers gradually, delete the old code. A remote proxy behind the old interface keeps callers unchanged at the cost of an extra hop. [CAAP ch. 10]
- **Before cutover, replay captured production inputs through old and new and diff the results** (playback testing). [CAAP ch. 10]
- **Switch with a toggle or proxy, and keep the old path until the new one is proven.** Use a parallel run to compare outputs where it's safe, with one side as source of truth so you don't email or charge twice; then a toggle to cut over and back. [BM ch. 3, 8; MP ch. 13]
- **Sequence extractions so the monolith never needs compensating transactions** (`sagas-and-distributed-transactions.md` §8). [MP ch. 13]
- **Build only the platform you need now.** A deployment pipeline with automated tests is mandatory; hard-coded discovery config is fine for a handful of services. [MP ch. 13; BM ch. 1]
- **Getting the monolith to publish events:** add publish calls at every write site (hard, misses stored procedures) or tail its DB log (no code change, but table-level not business events). [MP ch. 13; DDIA ch. 11]

## 7. Disagreements

| Debate | Positions | Apply |
|---|---|---|
| Are services decoupled? | yes with information hiding and stable contracts (BM, MP) vs "decoupling fallacy": coupled by shared data, boundaries run *through* services (CA) | Measure coupling by co-change: if features routinely touch several services, the split is wrong or the services need internal extension points. |
| Monolith first vs services | monolith is "the sensible default choice" (BM); startups start monolithic (MP); "usually the right choice" for complex SaaS (MP) | Start modular-monolith. Split when a specific driver (team contention, differing scale or availability) is measured. |
