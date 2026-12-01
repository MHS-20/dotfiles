# Backups and disaster recovery

Recovery objectives, backup tiers, defense in depth for data (soft delete, backups, validation), restore testing, multi-zone and multi-region recovery, cold start and dependency order, and DR drills. Replication and consistency mechanics → **distributed-systems** `replication.md`. Encryption of backups and privacy deletion deadlines → **security-audit** `secrets-and-cryptography.md`, `data-privacy-and-logging.md`.

Format: **Rule** → *Why* → [source]. Quotes are verbatim from the book.

Contents: 1. Recovery, not backup · 2. Failure modes to plan for · 3. Defense in depth · 4. Backup tiers and retention · 5. Proving restores · 6. Zones, regions and DR drills · 7. Cold start and restart order · 8. Kubernetes and GitOps specifics · 9. Disagreements and Apply lines

## 1. Recovery, not backup

- **Design recovery systems with SLOs, not backup jobs.** "No one really wants to make backups; what people really want are restores." Teams set data-availability SLOs per failure mode and practice meeting them. [SRE ch. 26]
- **State RPO and RTO per dataset:** how much recent data you can lose and how fast you must recover. These choose method, frequency, location and retention. [SRE ch. 26]
- **Backups can be loaded back into the application; archives can't.** Archives (e.g., 7-year financial records, week-long retrieval) satisfy compliance, not recovery. [SRE ch. 26]
- **The integrity bar is stricter than uptime:** 99.99% good bytes in a 2 GB file is up to 200 KB of garbage. Users can't tell loss, corruption and unavailability apart; set a "too long" threshold (24 h is a starting point for productivity data). [SRE ch. 26]
- **"replication and redundancy are not recoverability."** *Why:* replicas copy "a corrupt database row or errant delete" everywhere within seconds. [SRE ch. 26]

## 2. Failure modes to plan for

- **Enumerate root cause × scope × rate:** user action, operator error, application bug, infrastructure defect, hardware, site disaster; wide or narrow; big bang or creeping. *Why:* in 19 Google recoveries the most common loss was deletion or broken references from software bugs, and the hardest was low-grade corruption found "weeks to months after". [SRE ch. 26]
- **Plan for three disasters:** data loss, data corruption, inaccessible data (a lost encryption key). [FDSD ch. 9]
- **"two failure domains that you can never escape: the software itself, and human error"** — back up consensus-replicated state elsewhere too. [SRE ch. 23]
- **Uncoordinated backups of several stores restore to inconsistent combinations;** independently versioned services and several code versions writing in parallel complicate restores. [SRE ch. 26]
- **Revisit when data becomes irreplaceable:** a derived index needs no backup until users can annotate it. [SRE ch. 26]
- **Old copies leak:** replicas, caches, queues, warehouses and backups linger for years; protect backups like primary data (encryption, private networks, auth). [FDSD ch. 8–9]

## 3. Defense in depth

- **Layer 1, soft delete:** trash for users and soft delete for developers (15–60 days; most problems surface within 60 days), built into the storage API so new code can't bypass it. *Why:* the worst acute deletions came from developers new to the code writing batch deletion pipelines. [SRE ch. 26]
- **Layer 2, backups with point-in-time or tiered restore** (see §4). "don’t resort to not using either!" [SRE ch. 26]
- **Layer 3, early detection with out-of-band validators:** "“Bad” data doesn’t sit idly by, it propagates." Validate only invariants that would devastate users (files vs folder listings); daily for disasters, deeper checks less often; rate-limit validators; give on-call playbooks and dashboards for validation failures. [SRE ch. 26]
- **Alert on runaway deletion:** global deletion rate above ~10× its p95. *Why:* Google Music's refactored deletion pipeline removed ~600,000 tracks for 21,000 users and went unnoticed for over a month. [SRE ch. 26]
- **Diversity per layer:** an export on the same filesystem shares the filesystem's bugs; use different media and locations. [SRE ch. 26]

## 4. Backup tiers and retention

- **Follow 3-2-1:** at least 3 copies, 2 media types, 1 offsite (e.g., primary + replica + nightly snapshots in another datacenter). [FDSD ch. 9]
- **Tier by restore speed and reach:** local snapshots (hours to days, minutes to restore) → site-local distributed storage (days to ~2 weeks; at least 1–2 weeks if you release twice a week) → nearline/offsite (site disasters). Google keeps 30–90 days for many services. [SRE ch. 26]
- **Freshness costs depth:** replication takes seconds, a DB export ~40 min, a filesystem backup hours, and a restore takes about as long as the backup. Use incrementals or streaming backups for tight RPOs; full backups off-peak. [SRE ch. 26]
- **Schedule snapshots after important daily business processes and at low load.** Example (RDS): `backup_retention_period = 14`, `backup_window = "04:00-05:00"`, final snapshot on destroy, continuous backups and cross-region/account copies. [FDSD ch. 9]
- **Schema and code changes can make old backups unusable;** test restoring older backups too. [SRE ch. 26]
- **Back up before risky releases** (e.g., a Helm pre-upgrade hook job). [KBP ch. 6]
- **At extreme scale, use trust points and incrementals,** and shard copy/verify; 700 PB at 300 MB/s takes "8 decades" otherwise. [SRE ch. 26]

## 5. Proving restores

- **Continuously test recovery end to end and alert when a recovery job stops reporting success.** "you only know that you can recover your recent state if you actually do so"; "If you never test your backups, there’s a good chance they don’t work." [SRE ch. 26; FDSD ch. 9]
- **Check:** backups valid and non-empty; enough resources to restore; finishes in acceptable wall time; progress is monitorable; no dependencies outside your control (a vault only open business hours). [SRE ch. 26] → `checklists/production-readiness.md` §Data
- **Automate a restore that compares query results with the primary, plus a documented manual runbook practiced at least yearly.** [FDSD ch. 9]
- **Rehearse big restores before you need them.** *Why:* the Gmail tape restore and Google Music's 5,337-tape recall worked because DiRT had exercised the tools weeks before; even then a vendor omitted 1,862 tapes and 17 were bad. [SRE ch. 26]
- **Restores may need automation themselves** (5,475 restore jobs had to be requested programmatically). [SRE ch. 26]

## 6. Zones, regions and DR drills

- **Run multiple instances across zones;** providers give no SLA for one machine or one zone. Spread across hosts, racks and shared storage (a single SAN under every VM disk fails too). [BM ch. 8, 12]
- **If your downtime target is below your provider's SLA, change your design or your SLA;** consider DR on a second supplier for critical systems. [BM ch. 12; SRW ch. 13]
- **Don't compute availability as if zones were independent** (shared fate, global control planes). [SRW ch. 2]
- **Multi-region is an architecture change:** cross-continent round trips are hundreds of times slower than in-datacenter (183 ms vs 0.5 ms); multiple primary databases break auto-increment keys, constraints, transactions and joins. Active/standby buys resilience; active/active needs a data redesign. [FDSD ch. 6] → **distributed-systems**
- **Set and drill a traffic-drain SLO** (e.g., 99% drained in < 10 minutes). DNS-based draining can take nearly a day. [KBP ch. 7; SRE ch. 19]
- **Use both environments routinely** (blue-green across two sites) so failover is exercised by every deploy. [DOH ch. 12]
- **Run DR drills and game days that turn off a zone, a datacenter or a region,** prepared in advance and escalating until routine; they reveal that recovery tooling dies with the site and that business processes (purchasing, comms) fail too. [DOH ch. 19; SEG ch. 14; SRW ch. 9, 13] → `capacity-and-load-testing.md` §7
- **Practice full-scale data recovery and global rollback with time goals; automate steps where practice exposed mistakes.** [KBP ch. 7]
- **Replicate images and artifacts to every region;** a single registry stops CI/CD and slows node replacement. [KBP ch. 7]

## 7. Cold start and restart order

- **Hunt circular dependencies; make sure the system can cold start.** *Why:* internal DNS depended on itself through another service — "a cold start would have been impossible". Whitelist dependencies and cache critical addresses locally. [SRW ch. 7]
- **Document and rehearse the restart/dependency order of critical services; restore by business priority.** *Why:* after a breach, restoring order processing took until 11 p.m. because nobody had restarted components one by one. [SDO ch. 10]
- **Recovering from corrupt data:** stop the inflow, then restore known-good data or reprocess selected users from checkpoints; "Stale data is almost always better than incorrect data." [SRW ch. 13]

## 8. Kubernetes and GitOps specifics

- **Git restores stateless config; it doesn't restore data.** "There is no substitute for traditional disaster recovery solutions for storage-related infrastructure: backups, snapshotting, and replication." [GOK ch. 1]
- **Kubernetes doesn't back up PersistentVolumes;** use CSI snapshots or app-level backups and set reclaim policy `Retain` for data you can't lose (dynamic PVs default to `Delete`). [KBP ch. 16]
- **Use operators that implement backup and recovery for complex stateful systems** rather than hand-rolled scripts. [KBP ch. 16, 21]
- **Back up etcd and cluster state** as part of cluster operations. → `platform-and-cluster-operations.md` §6

## 9. Disagreements and Apply lines

| Debate | Positions | Apply |
|---|---|---|
| Point-in-time recovery vs tiered snapshots | SRE ch. 26: use either, ideally both | PITR (continuous WAL) for OLTP databases; tiered snapshots for files/objects; both for critical data. |
| GitOps as DR | GOK: re-apply Git; GOK too: not for storage | Git covers manifests; data and secrets need their own backup and restore drills. |
| Multi-region by default | FDSD: architecture change; BM: maybe multi-region | Multi-zone by default; multi-region only when the SLO or regulation requires it and the data model supports it. |
| Lazy deletion length | SRE: 15–60 days; privacy deadlines force deletion | Pick the shortest window that covers detection time; document the privacy deadline with **security-audit**. |
