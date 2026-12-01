# Partitioning (sharding)

Splitting data and load across nodes: choosing keys, avoiding hot spots, rebalancing, secondary indexes, routing. When to partition at all vs scale up or replicate → `system-design-method.md` §4 and the scaling axes in `resilience-patterns.md` §6.

Format: **Rule** → *Why* (the failure it prevents) → [source]. DDIA quotes are from the Notion digest *(digest)*.

Contents: 1. Before you partition · 2. Choosing the key · 3. Hot keys and skew · 4. Rebalancing · 5. Secondary indexes and cross-partition queries · 6. Routing · 7. Disagreements

## 1. Before you partition

- **Check the data size before reaching for sharding.** A 1.7 GB geo index fits in memory and scales with read replicas: "One common mistake about scaling the geospatial index is to quickly jump to a sharding scheme". [SDI2 ch. 1]

- **Partition only when one node can't hold the data or the write load.** Try vertical scaling and read replicas first: they're quick and leave the code alone, while sharding is "more work" with extensive data changes. The common wisdom is to keep the database on one node until cost or availability forces otherwise. [BM ch. 13; DDIA ch. 1, 6]
- **Combine partitioning with replication.** *Why:* partitioning alone doesn't add robustness: one of four partitions down means 25% of requests fail. [BM ch. 13; DDIA ch. 6]
- **Keep partitioning an internal detail of the owning service.** Consumers shouldn't know the shard scheme, so you can change it. [BM ch. 13]
- **Expect repartitioning, and plan to move data while still serving requests.** *Why:* "Partitioning is rarely a one-and-done process"; one client took its main system offline for 3 days to change a bad scheme. [TDS ch. 7; BM ch. 13]

## 2. Choosing the key

- **Pick the key from the dominant access pattern and check its distribution with real data.** *Why:* family-name ranges A–M / N–Z look even but aren't: the 100 most common Chinese surnames, over 80% of people, skew to N–Z. A signup customer ID distributes evenly and survives name changes. [BM ch. 13; TDS ch. 7]
- **Range keys give scans but hot spots on monotonic keys.** Timestamp keys send every write to today's partition. Prefix with another attribute (sensor ID + time) and accept one range query per prefix. [DDIA ch. 6; TDS ch. 7; SMT ch. 8]
- **Hash keys balance load but lose range queries.** Use a stable hash (MD5, FNV), not language `hashCode()`, which differs across processes. A compound key (hash the first part, sort by the rest: `(user_id, timestamp)`) gives per-user range scans. [DDIA ch. 6]
- **Shard on exactly the fields that determine the response.** Hashing the whole request (time, IP) scatters identical lookups; `shard(path)` serves French users English pages; `shard(country(ip), path)` is right. [DDS ch. 7]
- **Sharding a cache multiplies its capacity.** 10 replicas × 10 GB over a 200 GB dataset hold 5% replicated vs 50% sharded at the same RPS. Replicate shards you can't lose or that run hot. [DDS ch. 7]
- **Generate IDs without a central bottleneck when you need scale:** UUIDs (128-bit, unordered), multi-master step increments (not time-ordered, break on resizing), a ticket server (simple, a single point of failure), or Snowflake-style 64-bit IDs (41-bit ms timestamp ≈ 69 years, 5-bit DC, 5-bit machine, 12-bit sequence = 4,096 IDs/ms/machine). Snowflake depends on unique DC/machine IDs ("an accidental change in those values can lead to ID conflicts") and on clocks not going backward, so refuse or wait on clock regression (reviewer judgment). [SDI1 ch. 7]
- **Shard by observed key distribution when ranges are uneven** (a shard map: *s* alone, *u–z* together), not by naive first letters. [SDI1 ch. 13]
- **Data-residency rules are a valid partition key** (EU data stays in the EU). But per-country partitions make every expansion a new deployment. [BM ch. 13]

## 3. Hot keys and skew

- **Write-shard a hot partition key and scatter-gather on read** (`game#2024-05#p{user_id % N}`); benchmark N, since more shards spread writes and multiply reads. For ranking, fixed score-range partitions let top-10 hit one shard, whereas hash slots force top-K across every shard. [SDI2 ch. 10]
- **Split hot aggregation keys** (big advertisers) across extra nodes and merge the results. [SDI2 ch. 6]
- **Shard metadata by the access key** (`hash(bucket, object)`), not by a container that can hold a billion objects. Denormalize listing tables to avoid scatter-gather pagination. [SDI2 ch. 9]

- **Hashing doesn't fix a single hot key.** A celebrity's post or a flash-sale SKU still lands on one partition. Split known hot keys with a suffix (two random digits → 100 sub-keys), read and combine all sub-keys, and track which keys are split. [DDIA ch. 6, 10; TDS ch. 7]
- **Item-based (hash/range) assignment can't place hot items; a directory can, but becomes a bottleneck and SPOF itself.** [TDS ch. 7]
- **Rebalance hot shards: replicate or autoscale the hot one, pack cold ones together** (shard A at 4× B and C → co-locate B and C, replicate A). [DDS ch. 7]
- **Watch for skew in data size, request rate and fan-out separately.** IoT by date is even in data but all writes hit one partition; a user with 80% of traffic puts 80% of the data on one node. [TDS ch. 7; SMT ch. 8; DDIA ch. 1]

## 4. Rebalancing

- **Never place by `hash mod N` over a changing node count** (fine for a fixed shard count, DDS ch. 7). *Why:* changing N moves almost every key. 123456 sits on node 6 of 10, node 3 of 11, node 0 of 12. Measured on 235,976 words, 5 → 6 partitions: mod hashing moved 83.3%, first-letter ranges 51.4%, consistent hashing 18.5% (≈ n/m). [DDIA ch. 6; TDS ch. 7; SMT ch. 8; DDS ch. 7]
- **Use many fixed partitions per node (e.g. 1,000 for 10 nodes) or dynamic split/merge.** Moving whole partitions changes only the partition → node map. The partition count caps node count; too-large partitions make rebalancing and recovery slow, too-small ones add overhead. Pre-split empty range-partitioned tables, or all early writes hit one node. [DDIA ch. 6; TDS ch. 7]
- **Rebalance without stopping reads and writes, and move no more than necessary.** [DDIA ch. 6]
- **An explicit, adjustable range map (in ZooKeeper, config or Redis) rebalanced by measured load** is ASDI's default for assigning connections and data; it argues hash/round-robin assignment leaves hot shards. [ASDI ch. 4, 14, 16]
- **Keep a human in the loop for rebalancing, or rate-limit it.** *Why:* automatic rebalancing triggered by false failure detection piles load onto an already overloaded cluster. [DDIA ch. 6]

## 5. Secondary indexes and cross-partition queries

- **Local (document-partitioned) indexes make writes cheap and reads scatter/gather.** That costs tail latency across all partitions. Global (term-partitioned) indexes make reads cheap and writes multi-partition, usually async (DynamoDB GSIs: a fraction of a second normally, longer on faults). [DDIA ch. 6]
- **Don't hand-roll secondary indexes in application code without a transaction or CDC.** *Why:* "Race conditions and intermittent write failures" *(digest)* desynchronize index and data. Derive indexes from the source of truth (`messaging-and-events.md` §5). [DDIA ch. 6, 11]
- **Plan cross-shard queries:** fan out and merge in memory, or maintain a separate read store (CQRS view) that has all the data. [BM ch. 13; MP ch. 7]
- **Know what you lose across partitions:** no consistent snapshots or foreign keys across partitions with per-partition leaders; cross-partition writes need sagas or a request log. VoltDB manages ~1,000 cross-partition writes/s, orders of magnitude below single-partition throughput. [DDIA ch. 7, 9]

## 6. Routing

- **Decide who knows the partition map:** any node forwards (gossip: Cassandra, Riak), a routing tier, or partition-aware clients. Keep the authoritative map in a coordination service (ZooKeeper, etcd) and use DNS only for stable addresses. [DDIA ch. 6]

## 7. Disagreements

| Debate | Positions | Apply |
|---|---|---|
| "Consistent hashing" | use it for minimal relocation (TDS, SMT) vs avoid the term, call it hash partitioning, prefer fixed partitions (DDIA) | Say what you mean: *fixed N partitions moved whole* or *ring with virtual nodes*. Either way, never `mod N` over live nodes. |
| Fixed ranges vs hashing | fixed score ranges for leaderboards (SDI2 ch. 10) vs hash/consistent hashing by default (SDI1, DDS) | Range when the dominant query is ordered top-K; hash for point lookups and even load. |
| Partition early vs late | scale up/replicas first, partitioning is the hard axis (BM, DDIA ch. 1) vs choose partition count up front because changing it is expensive (SMT ch. 11 for Kafka) | Delay sharding the database. Over-partition topics and tables (many fixed partitions) where adding them later means migration. |
