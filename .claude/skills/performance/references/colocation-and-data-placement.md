# Colocation and data placement

Cutting the distance data travels: placing compute next to data and users, the latency cost of replication and partitioning choices, network round trips, the kernel network stack, NUMA and CPU caches. Replication/partitioning *correctness* (lag anomalies, failover, rebalancing, hot-key mechanics) is owned by **distributed-systems** `replication.md` and `partitioning.md`; this file keeps only what each choice costs in latency.

Format: **Rule** → *Why* (with numbers) → [source]. DDIA quotes come from the Notion digest *(digest)*.

Contents: 1. Order of work · 2. Network distance · 3. Round trips and chattiness · 4. Replication from the latency angle · 5. Partitioning from the latency angle · 6. Inside one machine · 7. Disagreements

## 1. Order of work

- **Fix placement before you tune code.** *Why:* "communication latency can overshadow any application-level latency optimizations you implement"; an app in us-east-1 serving other continents makes "many applicationlevel latency optimizations ... negligible". Start internode (where are users, app, DB?), then intranode (network stack, cores, NUMA). [Lat ch. 3]
- **Know the latency constants and do the arithmetic first.** L1 ≈ 1 ns, LLC ≈ 10 ns, DRAM ≈ 100 ns, NVMe ≈ 10 µs, SSD ≈ 100 µs, in-DC RTT 10–50 µs (PoSD) to ~500 µs per hop (SDI2), NY–London RTT ≈ 60 ms premium / 100–150 ms typical, London–Sydney ≈ 250 ms. [Lat ch. 1, 3; PoSD ch. 20; SDI2 ch. 13]
- **Measure the real network baseline in the target environment, not a local simulator.** *Why:* Enberg's real-time system passed local tests, then was too slow in production because it ran "on the wrong side of the Atlantic Ocean" (100 ms RTT). [Lat ch. 3]

## 2. Network distance

- **Put the database in the same data center (region) as the code that queries it.** A DB 6,000 km away adds 60 ms per query; moving it local brought queries under 10 ms, "a 6x improvement through a simple change in placement". Serverless functions near users with a DB in one region pay the long hop on every query. [Lat ch. 2, 3]
- **For global users, move compute and data toward them** (multiple regions, edge PoPs, CDNs for static and programmable edge for dynamic content). Know which "edge" you're buying: near edge (provider PoPs) cuts geography; far edge (user's network, devices) also cuts last mile. [Lat ch. 3]
- **Budget for last-mile latency you can't remove.** Wi-Fi and broadband add a few to tens of ms; a colocated server still leaves 10–50 ms. Hide it with client-side caching, prefetching and optimistic UI (`predictive-techniques.md`). [Lat ch. 3, 6, 11]
- **Embed the store when one process owns the data and you need microseconds.** Same machine, `SELECT 'hello world'`: Postgres over the loopback network stack p99 33.75 ms, max 75 ms; embedded SQLite p99 1.97 ms, max 13.76 ms. *Caveat (reviewer judgment):* best-case query and a closed-loop tool; real queries and the shared `Mutex` change the picture, so measure your workload. [Lat ch. 3]

## 3. Round trips and chattiness

- **Count round trips per user action; each one costs a full RTT.** *Why:* in-process calls are cheap, a network round trip is "measured in milliseconds" — *a thousand in-process calls are fine, a thousand network calls are not*; 10 chained calls at 100 ms each = 1,000 ms. DWA's dashboard: 25 calls in 7 sequential steps on 3G = 4.2 s; persistent connections alone removed 6 × 300 ms → 2.4 s; compression cut 310 KB to < 2 KB. [BM ch. 4; FoSA ch. 9; DWA ch. 10]
- **Parallelize independent calls; batch dependent ones; fix N+1 query patterns.** Page latency becomes the slowest call plus coordination "instead of the sum" (`async-and-backpressure.md` §2). [Lat ch. 9, 10]
- **Disable Nagle (`TCP_NODELAY`) for request/response protocols with small messages.** *Why:* Nagle batches small writes to save packets, "this batching introduces queuing delays to your application". [Lat ch. 3]
- **Reuse connections.** Each new connection pays DNS + TCP handshake + TLS; pool them (`async-and-backpressure.md` §4). [Lat ch. 10; DWA ch. 10]

## 4. Replication from the latency angle

- **Read from the nearest replica only where stale reads are acceptable; say how stale.** Eventual consistency gives local reads/writes; linearizability needs "an expensive network round trip between multiple nodes", and it is *slow all the time, not only during faults* (DDIA). Read-your-writes must be checked, not assumed. [Lat ch. 4; DDIA ch. 9]
- **Expect quorum and consensus writes to cost the RTT to the k-th nearest replica.** VSR/Raft: client → leader RTT, then the leader waits for a quorum of PrepareOK; replicas spread across data centers for availability make that quorum slow — "a tradeoff between latency and high availability". Larger clusters tolerate more failures but cost more latency. [Lat ch. 2, 4]
- **Read-heavy eventual consistency isn't automatically faster.** Reading several replicas to find the latest version, or read repair, adds read latency; only reads that tolerate inconsistency can hit one replica. [Lat ch. 4]
- **Use multi-leader or local-first only when local write latency is worth conflict handling** (multi-DC writes, collaborative and offline apps); "rarely used in single data center setups". [Lat ch. 4; DDIA ch. 5]
- **Synchronous replication adds the slowest required replica to every write; asynchronous hides it and risks loss on failover.** Choose per data class. [Lat ch. 4]

## 5. Partitioning from the latency angle

- **Partition to cut coordination, not only for capacity.** *Why:* a shared mutex or distributed lock serializes clients and creates "high tail latency because of contention"; per-customer partitions coordinate only within one customer. Cost: no cross-partition transactions (a bank transfer between two accounts can't span independent partitions). [Lat ch. 5]
- **Make the hot query carry the partition key.** *Why:* without it the engine scans every partition, "likely to result in worse latency than no partitioning". Local secondary indexes make reads scatter/gather and amplify tail latency. [Lat ch. 5; DDIA ch. 6]
- **Choose high-cardinality keys and check skew on real data.** Low-cardinality keys (order status) make few, lopsided partitions; zip-code ranges create hot partitions — switch to hashing. Over-provision for known spikes (Black Friday); replicate hot partitions ("overpartitioning"). Mechanics → distributed-systems `partitioning.md`. [Lat ch. 5]
- **Route directly when latency matters.** Direct (partition-aware client): one hop, more coupling. Proxy: an extra hop; cache partition locations to bypass it. [Lat ch. 5]
- **Column-oriented (vertical) layouts for scans and aggregates; row layouts for OLTP writes.** Columnar reads only needed columns, compresses well, enables SIMD; writes touch several partitions. [Lat ch. 5]
- **Move computation to data once data no longer fits one machine; minimize shuffles.** Broadcast the small side only while it fits in memory; "The more data shuffling our big data processing has, the slower it is." Measure hand-tuned plans against the engine's optimizer. [SMT ch. 8]

## 6. Inside one machine

- **Keep the working set in cache and on the local NUMA node.** "it is often paramount to ensure that your application's working set comfortably fits within the LLC"; on NUMA, partition data per node/core (thread-per-core, `mbind`, hwloc) and steer requests to the owning core (NIC flow steering). [Lat ch. 3, 7]
- **Isolate or colocate interrupt processing deliberately.** Either pin NIC IRQs to dedicated CPUs and keep app threads off them, or process packets on the app thread's core; an IRQ on another core costs a cross-CPU interrupt. [Lat ch. 2, 3, 7]
- **Reach for kernel bypass (DPDK, RDMA, XDP, TCP offload) only for single-digit-µs targets.** It cuts tens of µs to single digits, but "the complexity of setting it up and the potential protocol compatibility issues mean that many applications are willing to live with standard TCP/IP implementation latency". [Lat ch. 3]
- **Keep latency-critical paths on one host when the budget is microseconds.** SDI2's exchange: co-located gateway → sequencer → matching engine, shared memory (`/dev/shm` mmap) instead of network hops, single-threaded loops pinned to cores; even logging off the critical path. Cost: harder code; tasks must never block the loop. [SDI2 ch. 13]

## 7. Disagreements

| Debate | Positions | Apply |
|---|---|---|
| Scale up or out? | DDIA *(digest)*: "several fairly powerful machines can still be simpler and cheaper than a large number of small virtual machines"; keep the DB on one node until cost or HA forces otherwise. Latency: partition/replicate to cut latency. | Partition or replicate for *latency* only when the measured bottleneck is distance or contention; for capacity alone, scale up first. Distributed-systems owns the correctness cost. |
| Embedded vs client–server DB | Latency: embedding removes the network entirely (100× in its demo). | Embed when one process owns the data and you can live without shared multi-writer access; keep a server DB when several services or writers share it. Benchmark your real queries, open-loop. |
