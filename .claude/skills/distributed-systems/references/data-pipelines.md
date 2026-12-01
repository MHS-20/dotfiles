# Data pipelines: batch and stream

Deriving data from data: batch jobs, stream processors, windows and time, stream joins, fault tolerance and exactly-once inside pipelines, reprocessing. Message brokers and consumer semantics → `messaging-and-events.md`. Query engines and job tuning → **performance**.

Format: **Rule** → *Why* (the failure it prevents) → [source]. DDIA quotes are from the Notion digest *(digest)*.

Contents: 1. Derived data principles · 2. Batch jobs · 3. Streams and time · 4. Stream joins · 5. Fault tolerance in pipelines · 6. Reprocessing and evolution

## 1. Derived data principles

- **Know which datasets are systems of record and which are derived, and derive deterministically from immutable inputs.** *Why:* "human fault tolerance". Buggy code that wrote bad derived output is fixed by redeploying and rerunning; buggy code that overwrote a read-write DB is not fixed by a rollback. [DDIA ch. 10, 12]
- **Keep inputs immutable and outputs replaceable (no side effects beyond the output).** This is what makes task retries safe: frameworks discard failed tasks' output. [DDIA ch. 10]
- **Prefer async derivation to keep faults local.** Distributed transactions abort when any participant fails; event-log derivation keeps a broken consumer from stopping the producer. [DDIA ch. 12]

## 2. Batch jobs

- **Write batch output as new immutable files and swap atomically.** Never write record-by-record into a production DB from a parallel job. *Why:* per-record network calls are orders of magnitude slower, the job can overwhelm the serving DB, and partial output escapes on job retry. [DDIA ch. 10]
- **Handle hot keys explicitly:** sample them, spread them over several reducers (replicate the other join side), or aggregate in two stages. *Why:* one celebrity key makes one reducer the job's tail. [DDIA ch. 10; SMT ch. 8]
- **Keep operators deterministic, or rerunning after a failure gives different output and downstream must be killed too.** Nondeterminism sneaks in via hash-map iteration order, random numbers, the system clock and external lookups. [DDIA ch. 10]
- **Design for preemption where it's the norm:** at Google, an hour-long task had ~5% risk of being killed; 100 tasks × 10 min means > 50% chance one dies. [DDIA ch. 10]
- **Keep an explicit DAG of chained queues and stages** (copier, filter, splitter, sharder, merger). Error handling across chained queues otherwise "rapidly makes a simple work queue much more complicated". [DDS ch. 12]
- **Join (barrier) only when the next stage needs the complete set; otherwise reduce incrementally** with an associative merge (merge histograms weighted by population, not by averaging percentages). Don't delete inputs until the whole stage succeeds. [DDS ch. 13]
- **Use work stealing when slow items clump on one shard.** [DDS ch. 12]
- **Move computation to data when data no longer fits one machine;** choose partitioning (date for cold storage, access pattern for online) and joins (co-locate, broadcast only small and bounded sides) to minimize shuffles. Depth → **performance**. [SMT ch. 8]

## 3. Streams and time

- **Design for determinism: same output live or replayed.** "a microservice should produce the same output whether it is processing in real time or catching up to the present time". Wall-clock logic and external calls break it. [BEDM ch. 6]
- **Schedule across partitions by event time when order matters.** Round-robin over deposit and withdrawal streams applied a $25 withdrawal before the $20 deposit and charged an overdraft. Within one partition, always use offset order. Never rewrite event time when repartitioning. [BEDM ch. 6]
- **Lateness is a business decision per consumer** ("An event is late only when it has missed a deadline specific to the consumer"): drop, wait, or emit early and correct. Financial events must be handled; sensor readings may be dropped. A producer that publishes late after a broker outage looks late to live consumers but on time on replay, so make producer failures noisy. [BEDM ch. 6]

- **Window by event time, not processing time.** *Why:* a one-minute redeploy makes a processing-time requests-per-second metric spike when the backlog drains, although real traffic was flat. [DDIA ch. 11]
- **Decide what happens to late (straggler) events:** drop and count them (alert on rising drops), or publish corrections and retract earlier results. Track per-producer watermarks if needed. [DDIA ch. 11]
- **Don't trust device clocks for event time.** Log device-event, device-send and server-receive times and correct by the offset. [DDIA ch. 11]
- **Pick the window type deliberately:** tumbling (fixed, non-overlapping), hopping (overlapping fixed), sliding (within an interval of each other), session (ends after inactivity, e.g. 30 min). [DDIA ch. 11]
- **Streams aren't inherently approximate.** Probabilistic structures (HyperLogLog, Bloom filters) are an optional memory optimization. [DDIA ch. 11]

## 4. Stream joins

- **Stream–stream joins need a window and state.** Join search and click by session within 1 h; emit "not clicked" when the window expires. Embedding search data in the click event isn't a join. [DDIA ch. 11]
- **Enrich streams from a local copy of the table kept fresh by CDC, not by querying the remote DB per event** (slow, and it overloads the DB). [DDIA ch. 11, 12]
- **Make time-dependent joins reproducible.** The tax rate or exchange rate at the time of sale needs a versioned dimension: store the version ID on the fact. This disables log compaction for that table. [DDIA ch. 11–12]

## 5. Fault tolerance in pipelines

- **Back state stores with compacted changelog streams, keep state partitioned with the input, and don't process new events while restoring** ("could produce nondeterministic and erroneous results"). Hot standbys cut failover time. Never share a state store with another service. [BEDM ch. 7]
- **Know the remote-state cost:** a local SSD read (~65 µs) caps one thread at ~15.4k req/s; adding a 1 ms round trip drops it to ~939 req/s. [BEDM ch. 7]

- **Exactly-once inside the framework (microbatching ~1 s, checkpoints) isn't exactly-once outside it.** External writes, emails and messages to other systems repeat on restart. Make them idempotent: store the source offset with the written value and skip already-applied ones; this assumes ordered replay, deterministic processing, no concurrent writer, and fencing on failover. [DDIA ch. 11; SMT ch. 11]
- **Recover operator state from checkpoints or a compacted changelog topic,** or rebuild short windows by replay. Querying a remote DB per message is slow. [DDIA ch. 11]
- **Avoid one transaction spanning an N-stage pipeline.** It "may be fragile and not fault tolerant"; prefer per-stage idempotence, and back any transactional exactly-once setup with performance and chaos tests. [SMT ch. 11]

## 6. Reprocessing and evolution

- **Reprocessing checklist:** restart stateful consumers from the beginning of every stateful input; estimate volume and use broker quotas; warn and scale downstream; suppress side effects (don't resend "years' worth of promotional emails"). Rebuilding state is the default over migrating it, and doubles as a DR drill. [BEDM ch. 6–7, 16]
- **Don't blue-green a service that consumes a stream and produces one**: both colors write, so entity outputs overwrite each other and event outputs duplicate. Rolling updates break if the internal topology changes. For expensive rollbacks, deploy as a new consumer group with new state. [BEDM ch. 16]

- **Keep raw immutable events and be able to replay them** (from offset 0, from archives in object storage when broker retention is short, or from incremental snapshots) to build new views or fix bugs. [DDIA ch. 11–12; MP ch. 7]
- **Store raw events as well as aggregates** so a bug in aggregation can be fixed by recomputing; prefer kappa (one engine, replay through a separate instance) over lambda; reconcile streaming totals with a daily batch recount by event time. [SDI2 ch. 6]
- **Prefer one engine for batch and stream (replay through the streaming engine with event-time windows) over Lambda architecture.** *Why:* Lambda duplicates logic in two systems, needs a merge step, and its incremental batches recreate streaming's problems. [DDIA ch. 12]
- **Audit derived data end to end.** Rerun derivations or run a redundant one and compare; hash the event log; restore backups regularly. "Trust, but verify": even mature databases have shipped integrity bugs. [DDIA ch. 12]
