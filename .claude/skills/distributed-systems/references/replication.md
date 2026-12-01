# Replication

Keeping copies of data on several nodes: leader-based, multi-leader and leaderless replication, sync vs async, failover, replication-lag anomalies, conflict resolution. Choosing a consistency model → `transactions-and-consistency.md`. Splitting data across nodes → `partitioning.md`.

Format: **Rule** → *Why* (the failure it prevents) → [source]. DDIA quotes are from the Notion digest *(digest)*.

Contents: 1. Why replicate and what it costs · 2. Sync vs async · 3. Replication lag: read guarantees · 4. Failover · 5. Multi-leader and leaderless · 6. Conflicts · 7. Replication logs and upgrades

## 1. Why replicate and what it costs

- **Name the goal: latency (geo-proximity), availability, or read throughput.** Each pushes the design differently, and "All of the difficulty in replication lies in handling changes" *(digest)*. [DDIA ch. 5; TDS ch. 8]
- **Duplication without coordination isn't a system.** Every replica set needs a coordination rule (round-robin for stateless replicas; leader, quorum or consensus for stateful), and the coordinator must not become the single point of failure. [TDS ch. 8]
- **Stateless replicas behind a load balancer are the easy case; replicating state is where the problems are.** Instances of the *same* service sharing one database is fine. Logically separate databases on shared DB infrastructure fail together. [TDS ch. 8; BM ch. 8, 12]
- **Spread replicas across failure domains:** availability zones, racks, physical hosts and SANs, not just *different VMs*. A single EC2 instance has no SLA, and AWS compute promises 99.95% per region. [BM ch. 12]

## 2. Sync vs async

- **Read replicas scale reads, not writes:** "it works best when the read/write ratio is heavily skewed toward reads". Synchronous followers make "the total time for any transaction" grow with each follower added. [CAAP ch. 7]
- **Don't make all followers synchronous.** One slow or dead follower blocks every write. Use semi-synchronous replication (one sync follower, the rest async) or a majority quorum. [DDIA ch. 5; TDS ch. 8]
- **Know that async replication can lose acknowledged writes on failover.** "a write is not guaranteed to be durable, even if it has been confirmed to the client" *(digest)*. Decide per data class whether that's acceptable (payments: no; view counts: yes). [DDIA ch. 5, 9]
- **A promise you made must survive the node that made it.** A payment processor that backtracks after you shipped means goods out, money not in. Replicate before acknowledging anything others act on. [TDS ch. 8]

## 3. Replication lag: read guarantees

- **Design for lag of minutes, not milliseconds.** Normal lag is < 1 s, but lag grows to minutes during recovery, near capacity or on network trouble. "Pretending that replication is synchronous when in fact it is asynchronous is a recipe for problems down the line" *(digest)*. [DDIA ch. 5]
- **Followers serve stale reads, so don't route reads to followers without deciding which guarantee each read needs.** "Leaders are for writes and followers are for reads?" (TDS) is an oversimplification that ignores lag. [TDS ch. 8; DDIA ch. 5]
- **Read-your-writes:** read what the user may have modified from the leader (their own profile); or read from the leader for ~1 min after the user's last write; or refuse followers > 1 min behind; or have the client send its last-write position (LSN) and serve only from replicas that caught up. Cross-device needs that position stored server-side, plus same-region routing. [DDIA ch. 5; MP ch. 7]
- **Monotonic reads:** pin each user to one replica (hash of user ID) so refreshes don't go back in time, and reroute on replica failure. [DDIA ch. 5]
- **Consistent prefix:** write causally related records (question and answer) to the same partition, or readers see the answer before the question. [DDIA ch. 5]
- **Read-your-writes for CQRS/event-driven views:** return the event ID or version from the command and make the query wait or error until the view has processed it; or update the client's local model from the command response. [MP ch. 7]

## 4. Failover

- **Treat automatic failover as risky and test it.** Detection by timeout (e.g. 30 s) misfires under load: an unnecessary failover adds load to a struggling system. The new leader may lack the old leader's last writes. The old leader may come back still believing it leads (fence it, `time-clocks-and-failures.md` §6). Some teams prefer manual failover. [DDIA ch. 5, 8]
- **Never let a promoted follower reuse identifiers that other systems already saw.** *Why:* GitHub: a lagging MySQL follower was promoted and reissued autoincrement keys that Redis still mapped to other rows, and "some private data [was] disclosed to the wrong users" *(digest)*. [DDIA ch. 5]
- **Elect the most up-to-date replica.** Raft elects only a candidate whose log has the latest term, then is longest; an entry a follower acknowledged must survive the leader's crash. [TDS ch. 10; DDIA ch. 5]
- **Combine automatic rebalancing with automatic failure detection only with care.** *Why:* an overloaded node is declared dead, its load moves to others, and the cascade spreads; a human in the loop for rebalancing can be the safer choice. [DDIA ch. 6]

## 5. Multi-leader and leaderless

- **Avoid multi-leader within one datacenter; use it only for multi-region writes, offline clients or collaborative editing.** It brings write conflicts, broken autoincrement, triggers and constraints; it's "dangerous territory that should be avoided if possible" *(digest)*. [DDIA ch. 5]
- **Use all-to-all topologies with version vectors, or expect overtaking writes.** In circular or star topologies one node failure stops propagation; with all-to-all, an update can arrive before its insert. [DDIA ch. 5]
- **Configure leaderless quorums with w + r > n, but don't treat them as consistency guarantees.** n = 3, w = r = 2 tolerates one node down; n = 5, w = r = 3 tolerates two. Sloppy quorums, concurrent writes with LWW, partial failed writes that aren't rolled back, and restores from stale replicas all return stale data. No read-your-writes, monotonic or prefix guarantee. [DDIA ch. 5, 9]
- **Dynamo-style mechanics:** replicate to the next N *distinct physical* servers across datacenters; tune N/W/R (N=3, W=R=2 typical); detect concurrent versions with vector clocks and merge on the client; detect failures by gossip, not one peer's word; cover temporary failures with sloppy quorum + hinted handoff and permanent ones with Merkle-tree anti-entropy (transfer proportional to the differences). [SDI1 ch. 6]
- **Run anti-entropy, not just read repair.** Rarely read keys lose durability otherwise. [DDIA ch. 5]
- **A sloppy quorum with hinted handoff is a durability promise, not a read guarantee.** It "isn't a quorum at all in the traditional sense" *(digest)*. [DDIA ch. 5]

- **Replicate latency-sensitive data; erasure-code cold data for cost.** Erasure coding gives higher durability at ~50% overhead, but reads need enough healthy nodes and degraded reads must reconstruct. Spread replicas across failure domains, and verify checksums across process boundaries ("in-memory data corruption is a regular occurrence in large-scale systems"). [SDI2 ch. 9]
- **Financial reads from replicas need either primary-only reads or consensus replication** (Raft-based stores). [SDI2 ch. 11]

## 6. Conflicts

- **Don't use last-write-wins for data you can't lose.** *Why:* concurrent writes all report success, then all but one "will be silently discarded"; skewed clocks drop even non-concurrent writes *(digest)*. LWW is safe only for write-once keys (e.g. UUID keys in Cassandra) or caches. [DDIA ch. 5, 8; TDS ch. 8]
- **Avoid conflicts by routing all writes for a record to one leader** (the user's home region); plan for when routing changes (region failover, user moves). [DDIA ch. 5]
- **When conflicts are possible, detect them (version vectors) and merge deliberately.** Keep siblings; merge with domain logic or CRDTs (union for add-only sets). Deletions need tombstones or removed items reappear: Amazon's cart "resurrected" removed items. Op-based CRDTs need each op applied effectively once and commutative; state-based CRDTs need an associative, commutative, idempotent merge. [DDIA ch. 5; TDS ch. 9]
- **Some conflicts are invariants, not values.** Two leaders each accept a booking for the same room at the same time. Multi-leader can't enforce uniqueness; route that invariant through one leader or partition. [DDIA ch. 5, 12]
- **Prefer monotonic operations when replicas may be stale.** An increment-only counter that passed 10 stays past 10; a counter with reset doesn't. Stale reads of monotone facts are safe. [TDS ch. 8]

## 7. Replication logs and upgrades

- **Prefer logical (row-based) replication logs.** Statement-based replication diverges on `NOW()`, `RAND()`, autoincrement and triggers. WAL shipping ties replicas to one storage format, so database upgrades need downtime. A logical log allows mixed versions (rolling DB upgrades) and doubles as CDC. [DDIA ch. 5]
- **Add a new follower from a consistent snapshot tied to a log position, then catch up.** No global lock. [DDIA ch. 5]
