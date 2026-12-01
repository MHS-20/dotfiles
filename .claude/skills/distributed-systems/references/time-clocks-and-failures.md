# Time, clocks and failures

What can go wrong between machines, how to detect it, and what a node may and may not conclude. Use it before choosing a protocol, setting a timeout, trusting a timestamp or a lock.

Format: **Rule** → *Why* (the failure it prevents) → [source]. Quotes are verbatim; DDIA quotes come from the Notion digest (no local PDF) and are marked *(digest)*.

Contents: 1. Write down the system model · 2. Partial failure and the unknown outcome · 3. Timeouts and failure detection · 4. Classify failures before handling them · 5. Clocks · 6. Process pauses, leases and fencing · 7. Byzantine or not · 8. Correctness as safety + liveness

## 1. Write down the system model

- **State the system model (component failures, network behavior, timing) before you pick or judge a protocol.** *Why:* "Algorithms and protocols that are correct under one system model may not be correct under another system model". A design that assumes no message duplication breaks on the first retry. [TDS ch. 2; DDIA ch. 8]
- **Default model: partially synchronous, crash-recovery, unreliable network.** Nodes may stop, pause, or restart with volatile state lost; the network may drop, delay, duplicate and reorder messages. "the partially synchronous model with crash-recovery faults is generally the most useful model" *(digest)*. [TDS ch. 2; DDIA ch. 8]
- **Design for safety under asynchrony and liveness under synchrony.** Ensure nothing bad happens even when timing assumptions break; accept that progress may stall until the system behaves again. [TDS ch. 2; DDIA ch. 8]
- **Write the "impossible" branch anyway.** Disk amnesia breaks quorum algorithms that assume stable storage; real code needs a handler for what the model rules out, even if it only stops and pages a human. [DDIA ch. 8]
- **Treat a slow ("limping") node as a failure mode of its own.** A NIC degraded from 1 Gb/s to 1 Kb/s is harder to handle than a dead node: it answers health checks and holds connections. [DDIA ch. 8; BM ch. 12]

## 2. Partial failure and the unknown outcome

- **Assume every remote call can end in *I don't know*.** After sending a request and getting no response, the caller cannot distinguish: request lost, receiver crashed before processing, crashed after processing, response lost, or just slow. [TDS ch. 4; DDIA ch. 8; BM ch. 4; SMT ch. 10]
- **Don't rely on the transport to save you.** TCP acks bytes into the kernel buffer, not processing by the application: "TCP will not save you". Only an application-level response proves the work happened. [TDS ch. 4; DDIA ch. 8]
- **After a timeout, the only choices are move on (at-most-once) or retry (at-least-once).** Pick per operation, and if you retry, make the operation idempotent (`messaging-and-events.md` §3). *Why:* retrying a non-idempotent transfer after a COMMIT timeout moves $22 instead of $11. [TDS ch. 4; DDIA ch. 12]
- **Don't hide the network behind a local-call abstraction.** RPC location transparency is "fundamentally flawed" *(digest)*: remote calls fail, time out with unknown outcome, have wildly variable latency and must serialize parameters. Make network calls visible in code. [DDIA ch. 4; BM ch. 4–5]

## 3. Timeouts and failure detection

- **Put a timeout on every out-of-process call, and on waiting for a connection from a pool.** *Why:* AdvertCorp: a 30 s downstream timeout plus a pool-wait timeout that was disabled by default turned one slow legacy service into 40 → 800 blocked connections in five minutes and took the whole site down. [BM ch. 12; MP ch. 3]
- **Derive timeouts from measured healthy latency and the caller's budget, not from defaults.** AdvertCorp's turnip service normally answered in < 1 s and the page had a 4–6 s target, so 1 s call + 1 s pool wait replaced 30 s. Users refresh after 5–15 s, so a 30 s timeout waits for requests nobody is waiting on. Log every timeout and revisit. [BM ch. 12; DDIA ch. 8]
- **Propagate a deadline, not just per-call timeouts.** With a 1,000 ms budget and 300 ms already spent, downstream calls get at most 700 ms. [BM ch. 12]
- **Expect timeouts to be wrong sometimes.** In a partially synchronous system a timeout is an accurate witness only while the system behaves synchronously; no failure detector is both complete and accurate. [TDS ch. 3, 4; DDIA ch. 8]
- **Weigh false positives against slow detection.** Short timeouts declare live nodes dead: the action may run twice (an email sent twice), and moving an overloaded node's load to others can cascade until "all nodes declare each other dead" *(digest)*. Long timeouts leave users waiting. With variable delay, measure the round-trip distribution and adapt (Phi Accrual in Akka and Cassandra). [DDIA ch. 8]
- **Know the queueing sources behind latency spikes:** switch queues, OS run queues, VM pauses and steal time, TCP flow control and retransmits, noisy neighbors. Queues grow fastest near capacity. [DDIA ch. 8]
- **Supervisors need supervisors, and the chain ends at a human.** Escalate what automation can't resolve (Erlang/OTP supervision trees). [TDS ch. 3]

## 4. Classify failures before handling them

- **Handle each failure at the lowest layer that can handle it completely (end-to-end argument).** `InsufficientFunds` is meaningless to the platform, so the application handles it; `CouldNotConnect` is handled by reconnecting at the platform level. [TDS ch. 3; DDIA ch. 12]
- **Match the mitigation to how the failure behaves over time:**

| Class | Signal | Mitigation |
|---|---|---|
| Transient (router restart) | second failure no more likely | immediate retry |
| Intermittent (stale routing table) | second failure more likely, self-repairs | retries with backoff |
| Permanent (expired certificate) | will fail again until fixed | suspend, repair, resume; then escalate to application-level |
| Application-level (insufficient funds) | business rule | compensate (backward recovery) |

  *Why:* retrying a permanent failure burns capacity; aborting on a transient one fails work that would have succeeded. If compensation itself fails (refund fails), escalate to people: "someone must sign and mail a refund check". [TDS ch. 3]
- **Make the error contract say which failures are retriable.** HTTP 4xx (e.g. 404) means don't retry; 503 may be temporary. Rich error semantics let callers choose compensation over blind retry. [BM ch. 4, 12; ADP ch. 29]
- **Choose and document the failure-tolerance class per component.** *Masking* keeps safety and liveness (transparent, often too costly). *Nonmasking* keeps liveness but not safety (an ordered queue keeps delivering out of order during the failure). *Fail-safe* keeps safety but not liveness (the queue stops). [TDS ch. 3]

## 5. Clocks

- **Measure durations with a monotonic clock and never compare monotonic values across machines.** *Why:* time-of-day clocks jump backward on NTP resets; monotonic clocks only mean something within one process. [TDS ch. 2; DDIA ch. 8]
- **Never order events across nodes by wall-clock time.** *Why:* with < 3 ms skew, `x = 2` (timestamp 42.003) lost to the earlier `x = 1` (42.004) under last-write-wins, and the increment silently vanished. Order with logical clocks: per-partition offsets, per-key versions, Lamport timestamps or version vectors. [DDIA ch. 5, 8; TDS ch. 2; BM ch. 10]
- **Assume real skew is tens of ms to seconds.** Google assumes 200 ppm drift (6 ms per 30 s resync, 17 s per day); NTP over the internet manages ~35 ms at best with ~1 s spikes; misconfigured or firewalled NTP goes unnoticed; VM clocks jump forward when paused. [DDIA ch. 8]
- **If correctness needs synchronized clocks, monitor offsets and eject nodes that drift.** *Why:* bad clocks cause "silent and subtle data loss" rather than crashes *(digest)*. Spanner-style commit-wait needs bounded uncertainty (GPS/atomic clocks, ~7 ms) and waits it out. [DDIA ch. 8]
- **Don't trust client-device clocks.** For offline-buffered events, log device time at event, device time at send, and server receive time to estimate the offset. [DDIA ch. 11]
- **Order messages by a time-sortable unique ID, not `created_at`** ("two messages can be created at the same time"). Per-conversation sequence IDs are enough when ordering only matters within a channel. [SDI1 ch. 12]
- **Derive presence from heartbeats with a timeout, not raw connect/disconnect events**, which flap (e.g. heartbeat every 5 s, offline after 30 s). Fetch presence on demand for large groups: one status change in a 100,000-member group would generate 100,000 events. [SDI1 ch. 12]
- **Log timestamps from different hosts can't establish order or causality.** Use correlation IDs and distributed tracing for cross-service timelines. [BM ch. 10]

## 6. Process pauses, leases and fencing

- **Assume a thread can stop for seconds or minutes at any line.** Stop-the-world GC, VM suspend or live migration, laptop lid, steal time, synchronous I/O on network disks, swapping, SIGSTOP. [DDIA ch. 8]
- **Don't use *check lease, then act* as mutual exclusion.** *Why:* HBase-style bug: a client paused past its lease expiry, another client got the lease and wrote, then the first resumed believing it still held the lock and corrupted the file. [DDIA ch. 8]
- **Fence every lock- or leader-protected write with a monotonically increasing token, checked by the resource.** The lock service issues 33, then 34. Storage rejects 33 after seeing 34. Use ZooKeeper `zxid`/`cversion`, a Raft/Paxos term, or an etcd revision. "it is not sufficient to rely on clients checking their lock status themselves" *(digest)*. If the resource can't check tokens, embed the token in the write (e.g. the filename). [DDIA ch. 8–9; TDS ch. 10]
- **Expect more than one node to believe it's the leader; make sure only one can act.** Raft "does not guarantee that only one node believes itself to be the leader at any given time, but it does guarantee that only one node may act as the leader". The term number is the fencing token. [TDS ch. 10; DDIA ch. 9]
- **Give every lock a TTL, never work past it, and release or renew it with compare-and-swap on the version you acquired.** *Why:* a slow holder outlives its TTL, a second process takes the lock, the first one's plain unlock frees the second's lock and a third grabs it: two owners, "unexpected failures or data corruption". Use a watchdog that exits the process when the TTL passes; renew leases every TTL/2; on losing the lease, stop all guarded work (exiting and restarting is simplest). Build on etcd/ZooKeeper/Consul CAS + TTL or an existing lock library. [DDS ch. 10]
- **Check whether a singleton is enough before electing a leader.** One replica restarted by the orchestrator loses ~2 s/day on crashes (≈ 99.99%), but ~5 min per machine failure, and daily 2-minute deploys mean two nines. Fine for background work; elect a leader for interactive paths. [DDS ch. 10]
- **A node declared dead by a quorum must step down even if it feels alive** (asymmetric link, long GC pause). [DDIA ch. 8]

## 7. Byzantine or not

- **Inside your own datacenter, assume nodes are unreliable but honest.** Treat clients (browsers, devices) as untrusted: validate input, keep the server authoritative, add application checksums against corruption. Byzantine fault tolerance needs > 2/3 honest nodes and doesn't help when every node runs the same buggy software. Reserve it for mutually untrusting parties or radiation-exposed hardware. [DDIA ch. 8; TDS ch. 2]

## 8. Correctness as safety + liveness

- **Specify each guarantee as a safety property (never happens) plus a liveness property (eventually happens).** Example: no participant commits while another aborts (safety); every participant eventually decides (liveness). Safety violations are permanent; liveness may wait for the network to heal. [TDS ch. 1, 3; DDIA ch. 8]
- **"Correct" is application-specific: define which histories are acceptable.** A race condition is a system with several possible executions, some of which you consider incorrect. Decide which ones. [TDS ch. 1–2]
- **Failure detection protects safety; mitigation restores liveness.** A node cut off from its quorum stops answering (safety) until it rejoins (liveness). [TDS ch. 3]
