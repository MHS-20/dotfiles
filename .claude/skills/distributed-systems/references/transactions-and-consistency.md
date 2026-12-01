# Transactions, isolation, consistency models and consensus

What guarantees a database or replicated system actually gives you, which anomalies each level allows, when you need linearizability or consensus, and how to talk about CAP without hand-waving. Cross-service transactions → `sagas-and-distributed-transactions.md`. Replication mechanics → `replication.md`.

Format: **Rule** → *Why* (the failure it prevents) → [source]. DDIA quotes are from the Notion digest *(digest)*.

Contents: 1. Know what "ACID" means in your database · 2. Anomalies and the level that prevents each · 3. Concurrency recipes · 4. Name the consistency model · 5. When you need linearizability · 6. Consensus, quorums and coordination services · 7. CAP, honestly · 8. Disagreements

## 1. Know what "ACID" means in your database

- **Don't accept *ACID* or a level's name as a guarantee: read what your database implements.** "ACID has unfortunately become mostly a marketing term" *(digest)*. Oracle's *serializable* is snapshot isolation, PostgreSQL/MySQL *repeatable read* are snapshot isolation, DB2 *repeatable read* is serializable. Most defaults (read committed in Oracle 11g, PostgreSQL, SQL Server) allow lost updates and write skew. [DDIA ch. 7]
- **Atomicity means abortability: an aborted transaction changed nothing, so it can be retried.** Consistency (invariants) is the application's job; the DB enforces only declared constraints (`CHECK(balance >= 0)`, unique, FK). [DDIA ch. 7; TDS ch. 5]
- **Retry aborted transactions, carefully.** ORMs that don't retry waste the abort. But retrying after a lost commit ack duplicates the work unless deduped; retrying on overload makes it worse (cap retries, back off); only transient errors are worth retrying (deadlock, serialization failure, failover), not constraint violations; side effects outside the DB (emails) happen again. [DDIA ch. 7]
- **Multi-key APIs aren't transactions.** A multi-put may half-succeed; "lightweight transactions" (single-object CAS) are useful but group nothing. [DDIA ch. 7]

## 2. Anomalies and the level that prevents each

| Anomaly | Example | Prevented by |
|---|---|---|
| Dirty read/write | car sold to Bob, invoice sent to Alice | read committed |
| Read skew | $500 + $500, mid-transfer view shows $900; backups and integrity scans see mixed times | snapshot isolation (MVCC) |
| Lost update | two concurrent counter increments 42 → 43 | atomic update, `SELECT … FOR UPDATE`, automatic detection (PostgreSQL RR, Oracle, SQL Server SI — **not MySQL/InnoDB RR**), CAS |
| Write skew | two on-call doctors both go off call; double-booked meeting room; double spend | serializable only, or lock the rows read |
| Phantom | check-for-absence then insert (username, booking slot) | serializable (predicate/index-range locks, SSI), unique constraint, or materialized conflict rows |

[DDIA ch. 7]

- **Assume concurrency bugs pass tests.** They appear only with unlucky timing under load; weak-isolation bugs "have caused substantial loss of money" *(digest)*. Reason about interleavings, not test results. [DDIA ch. 7; TDS ch. 1]

## 3. Concurrency recipes

- **Watch the check-then-act race on counts.** 100 rooms with 99 booked: two transactions both read 99, both insert, both commit, and the room is double-booked. Pessimistic locking (`FOR UPDATE`) suits heavy contention but deadlocks and scales poorly. Optimistic version columns are fast when contention is low but retry-storm under high contention. A DB `CHECK` constraint on remaining inventory is the simplest guard. [SDI2 ch. 7]
- **Never represent money as floating point.** Use exact decimals or strings in storage and transit (values range from ~5×10^14 yen to 10^-8 BTC). Keep a double-entry ledger whose entries sum to zero ("One cent lost means someone else gains a cent"). [SDI2 ch. 11]

- **Use the DB's atomic operations for read-modify-write** (`UPDATE … SET value = value + 1`). *Why:* ORMs make it easy to load, modify in memory and save, which loses concurrent updates. [DDIA ch. 7]
- **For check-then-write invariants, use serializable isolation, or lock exactly the rows the decision depends on** (`SELECT … FOR UPDATE` on the on-call doctors for that shift). [DDIA ch. 7]
- **Enforce uniqueness with a unique constraint, not a SELECT-then-INSERT.** Constraints hold even at weak isolation; application checks don't. [DDIA ch. 7, 12]
- **Materialize conflicts (a slot table to lock) only as a last resort.** It leaks concurrency control into the data model. [DDIA ch. 7]
- **Check that your CAS is safe.** `UPDATE … WHERE content = 'old'` can pass against an old snapshot in some databases. [DDIA ch. 7]
- **Pick the serializability implementation knowingly:** serial execution (VoltDB, Redis) needs short in-memory transactions and ≤ one core of writes; 2PL means writers block readers, deadlocks and unstable tail latency; SSI (PostgreSQL ≥ 9.1) aborts at commit and degrades under high contention, so keep read-write transactions short. [DDIA ch. 7]
- **Keep transactions short and never wait on a human inside one.** [DDIA ch. 7]

## 4. Name the consistency model

- **Never say *consistent* without naming the model.** "a system can violate only the terms of a specific consistency model". Pick from: linearizable (single up-to-date copy, real-time order), sequential, causal, read-your-writes, monotonic reads, consistent prefix, eventual (convergence only). [TDS ch. 9; DDIA ch. 5, 9]
- **Stronger models simplify code but cost latency and availability, all the time, not only during faults.** Attiya–Welch: linearizable response time is at least proportional to network delay uncertainty. Many systems drop linearizability for performance, not fault tolerance. [DDIA ch. 9; TDS ch. 9]
- **Prefer causal consistency when it's enough.** It is "the strongest possible consistency model that does not slow down due to network delays, and remains available in the face of network failures" *(digest)*; many "need linearizability" cases only need causality. [DDIA ch. 9]
- **Eventual consistency promises convergence, not timing.** "Until the time of convergence, reads could return anything or nothing" *(digest)*. Its edge cases show up only under faults or high concurrency, so design for minutes or hours of lag, not milliseconds. [DDIA ch. 5, 9]
- **Linearizability ≠ serializability.** One is recency on single objects, the other isolation of multi-object transactions. SSI is serializable but not linearizable (snapshot reads). [DDIA ch. 9]
- **Separate timeliness from integrity.** Stale reads ("eventual consistency") heal by waiting; corrupted or lost data ("perpetual inconsistency") doesn't. "integrity is much more important than timeliness" *(digest)*. Spend coordination on integrity. [DDIA ch. 12]

## 5. When you need linearizability

- **Need it for:** leader election and locks (all nodes must agree who holds it), hard uniqueness at write time (usernames, file paths), *balance never negative*, *never oversell the last seat*. [DDIA ch. 9; TDS ch. 10]
- **Often you can relax it with an apology.** Overbooking with rebooking and compensation, overdraft fees with daily limits, oversell → restock + discount (the same process you need when a forklift breaks stock anyway). Whether the apology costs less than coordination is a business decision; still validate before irreversible actions. [DDIA ch. 12; BM ch. 12]
- **Watch for cross-channel races.** The upload writes the image to storage and then enqueues a resize job; the queue outruns storage replication, so the resizer reads the old image and the thumbnail is permanently wrong. Fix with linearizable storage, or pass the version/ID through the second channel. [DDIA ch. 9]
- **Know which replication schemes can be linearizable:** single-leader with leader reads (if leadership is fenced), consensus (yes), multi-leader (no), leaderless/Dynamo quorums (assume no: LWW, sloppy quorums and even strict quorums race). [DDIA ch. 9; TDS ch. 8]
- **ZooKeeper/etcd writes are linearizable, reads may not be.** Use quorum reads (etcd) or `sync()` (ZooKeeper) when it matters. [DDIA ch. 9]

## 6. Consensus, quorums and coordination services

- **Don't build your own consensus, lock service or strongly consistent store.** Use ZooKeeper, etcd or Consul. "Friends don't let friends write their own distributed consistent data store." Leader election, atomic commit, CAS registers, total order broadcast, locks and uniqueness are all equivalent to consensus. [BM ch. 12; DDIA ch. 9]
- **Put coordination and config state in a strongly consistent store; default application data to availability-favoring stores.** Nodes "need to see the latest data at the same time"; "Cloud Applications favor availability". [CAAP ch. 7]
- **Use a coordination service for slow-changing control data, not application traffic.** Who leads partition 7, membership and config, on 3 or 5 nodes. "not intended for storing the runtime state of the application" *(digest)*. Service discovery doesn't need consensus; DNS staleness is fine. [DDIA ch. 9]
- **Size quorums from the failures to tolerate: N = 2f + 1** (3 nodes tolerate 1, 5 tolerate 2). Majorities intersect, which prevents split brain; the minority side must stop serving. [TDS ch. 10; DDIA ch. 8–9]
- **FLP doesn't make consensus impossible in practice.** It applies to deterministic algorithms without clocks; with timeouts or randomness it's solvable. Consensus guarantees safety always and liveness only while a majority is up and timing behaves. [TDS ch. 10; DDIA ch. 9]
- **Expect consensus costs:** synchronous replication on every decision; static membership; frequent false elections on geo-distributed or flaky links ("more time choosing a leader than doing any useful work"); Raft can bounce leadership forever if one link is consistently bad. [DDIA ch. 9]
- **A manually chosen leader is consensus by "act of God" *(digest)*.** It works, but progress waits for a human; automatic failover needs a proven algorithm. A single leader only "kicks the can down the road" *(digest)*: you still need consensus for leadership changes. [DDIA ch. 9]
- **Total order across partitions or services doesn't scale beyond one leader.** Per-partition order is the norm; microservices with private state have no defined order between their events. Carry causal references instead (`messaging-and-events.md` §4). [DDIA ch. 9, 12]

## 7. CAP, honestly

- **Don't use CAP to end a design discussion.** It covers one model (linearizability) and one fault (partitions). *pick two out of three* is misleading because partitions aren't optional; the real choice is linearizability vs total availability *during* a partition. "Please stop calling databases CP or AP" (Kleppmann, quoted in TDS). [TDS ch. 9; DDIA ch. 9]
- **Make the trade per capability, not per system.** Show a stale points balance (available) but make spending points consistent; the catalog can be stale, inventory reservation must not oversell. Cassandra lets you pick consistency per call. *Beating CAP* means mixing CP and AP capabilities. [BM ch. 12]
- **Remember the real world isn't consistent either.** A broken album makes stock 98 while the DB says 99, so you need reconciliation anyway, which is one reason AP is often right. [BM ch. 12; DDIA ch. 12]

## 8. Disagreements

| Debate | Positions | Apply |
|---|---|---|
| CAP framing | "choose two" (SDI2 ch. 3); *keep two in a failure mode*, AP/CP per service (BM); classic two-of-three with relational = "CA" (CAAP, DDS); CP vs AP per use case, "a CA system cannot exist in real-world applications" (SDI1); *pick two* outdated, little practical value, use precise models (TDS, DDIA) | In reviews, ask which operations need linearizability, what they do during a partition, and what the user sees. Never accept *it's AP* as a design. |
| Consistency vs apology | serializable/linearizable constraints (DDIA ch. 7, 9) vs loosely interpreted constraints + compensation (DDIA ch. 12, BM) | Coordinate only before irreversible or expensive-to-apologize actions (money leaving, shipping, legal). Elsewhere, validate asynchronously and compensate. |
