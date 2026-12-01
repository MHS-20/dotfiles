# Data models and storage choices

Choosing data models and stores per access pattern, gluing several stores together, and evolving stored data. Storage-engine tuning and indexing performance → **performance** (`eliminating-work.md`, `colocation-and-data-placement.md`). Designing tables, collections, constraints and indexes → **database-design**. Choosing a database as an architecture decision (ADR, trade-off table) → **design-decisions** `tradeoff-analysis.md`.

Format: **Rule** → *Why* (the failure it prevents) → [source]. DDIA quotes are from the Notion digest *(digest)*.

Contents: 1. Pick the model from the relationships · 2. One system of record, derived everything else · 3. Evolving stored data · 4. Engines and workloads

## 1. Pick the model from the relationships

- **Document model for trees of one-to-many data loaded whole; relational for many-to-one and many-to-many; graph for highly interconnected data.** Data "has a tendency of becoming more interconnected as features are added" *(digest)*: the résumé gains organizations and recommendations that need joins. [DDIA ch. 2]
- **Normalize facts that change; reference them by ID.** *Why:* duplicated human-readable values (region names) need every copy updated and drift. Denormalize only for read speed, with a mechanism that keeps copies consistent (derived views, `messaging-and-events.md` §5). [DDIA ch. 2, 11]
- **"Schemaless" means schema-on-read: the schema still exists, implicitly in code.** Use it for heterogeneous or externally controlled data; use explicit schemas when records share a structure. [DDIA ch. 2; BM ch. 5]
- **Keep documents small and avoid writes that grow them** (whole-document rewrites). [DDIA ch. 2]
- **Pick stores with explicit criteria:** learning curve, modeling ease, scale and throughput, availability, consistency (ACID vs tunable), ecosystem and talent, read/write priority, and a business justification for adding a new type. [HP ch. 6]

## 2. One system of record, derived everything else

- **If you combine a DB with a cache, search index or warehouse, you own the consistency between them.** "You are now not only an application developer, but also a data system designer" *(digest)*. Decide which store is the system of record and derive the others from its change stream, in order. No dual writes. [DDIA ch. 1, 11, 12]
- **Don't run analytics on the OLTP database.** Feed a warehouse or lake by ETL/CDC; with microservices, push data to a reporting store or data products. [DDIA ch. 3; BM ch. 1, 3; HP ch. 14]
- **Use a write-once (immutable) store for derived bulk data** and swap it atomically (build files in batch, load, switch, keep the old version to roll back). Don't write record-by-record from a batch job into the serving DB. [DDIA ch. 10]

## 3. Evolving stored data

- **Data outlives code; make every stored format backward- and forward-compatible during rolling deploys.** New code reads old data; old code reads new data written mid-rollout. Add nullable columns or optional fields with defaults; never reuse field tags; widening types (int32 → int64) truncates in old readers. [DDIA ch. 4]
- **Preserve unknown fields on read-modify-write.** Old code that decodes into a model and re-saves can drop a new field. [DDIA ch. 4]
- **Backfill large tables lazily if a full UPDATE is too slow:** leave the new column NULL and fill at read time. Note MySQL copies the whole table on some ALTERs. [DDIA ch. 2]
- **For big restructurings, run old and new schemas as two derived views, shift a few users, then grow and drop the old.** Every step is reversible. [DDIA ch. 12]

## 4. Engines and workloads

- **Benchmark candidate engines with your workload.** LSM trees usually favor writes, B-trees reads, but "benchmarks are often inconclusive" *(digest)*. LSM compaction can fall behind under sustained writes. Monitor it. [DDIA ch. 3]
- **In-memory stores are fast because they skip encoding, not because they skip disk;** cache-only (Memcached) loses data on restart by design. Durability needs logs, snapshots or replication. [DDIA ch. 3]
- **Size the *big data* decision honestly:** big data is "anything that doesn't fit on one node." Many datasets fit in RAM on one machine. 100k req/s × 1 kB and 3 req/min × 2 GB have the same throughput but need different architectures. [TDS ch. 7; DDIA ch. 1, 3]
