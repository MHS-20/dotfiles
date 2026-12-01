# Capacity, load testing and chaos

Forecasting and provisioning, redundancy (N+2), capacity estimates, autoscaling, overload behavior as an operational requirement, production load tests, and chaos engineering, game days and DiRT. Benchmark methodology, coordinated omission and percentile math → **performance** `references/benchmarking-and-profiling.md`, `measuring-and-percentiles.md`. Load shedding, retries, backpressure as design → **distributed-systems** `resilience-patterns.md`. Kubernetes autoscaler config → `platform-and-cluster-operations.md` §4.

Format: **Rule** → *Why* → [source]. Quotes are verbatim from the book.

Contents: 1. Planning · 2. Redundancy and failure domains · 3. Estimates on paper · 4. Autoscaling · 5. Overload and cascading failure as requirements · 6. Load testing · 7. Chaos engineering, game days, DiRT · 8. Batch, schedules and shared clusters · 9. Disagreements and Apply lines

## 1. Planning

- **Forecast organic and inorganic demand beyond the lead time for acquiring capacity, and validate forecasts against reality until they match.** Launches, campaigns and events are inorganic. "Don’t mistake day-one load for steady-state load." [SRE ch. 1, App. B]
- **Use load tests, not tradition, to set the resource-to-capacity ratio,** and repeat them as the system changes. *Why:* "a cluster of X machines could handle Y queries per second three months ago" may no longer hold. [SRE ch. 1, App. B]
- **Model capacity in resources (CPU, memory), not QPS.** *Why:* request cost varies by client, time of day and release; QPS "often makes for a poor metric". [SRE ch. 21]
- **A slowdown is lost capacity; provision for a capacity target at a specific latency.** [SRE ch. 1]
- **Plan from intent, not from implementation** ("I want to meet service Foo’s demand in each geographic region, and have N + 2 redundancy", not "I want 50 cores in clusters X, Y, and Z"), so plans survive slips and changes. [SRE ch. 18]
- **Launch spikes can be 15× (Google) to 50× (Pokémon GO) the estimate;** launch one region at a time and keep swing capacity for known events. Measure demand as close to the client as possible: refused connections at proxies don't show up in inbound-request metrics. [SRE ch. 27, 33; SRW ch. 11]
- **Don't put SLOs on utilization; do monitor saturation of every resource** (hard: CPU quota, RAM, disk; soft: FDs, thread pools, queue waits) and alert before hard limits. [SRW ch. 3–4]
- **Automate rightsizing.** *Why:* humans don't keep resource numbers current; configs drift until a spike eats the slack (more than half of Borg usage is set by rightsizing automation). [SEG ch. 25]
- **Track cost per team/service and tier "premium" capabilities** (zero downtime, autoscaling) with internal pricing. [TT ch. 5] → **performance** `resource-efficiency-and-cost.md`

## 2. Redundancy and failure domains

- **Provision N+2:** peak served by N instances (possibly degraded) while the two largest are down — one for planned maintenance, one for unplanned failure. Example: 3,470 QPS peak at 100 QPS/task → 35 → 37 tasks. N+1 in a small region can save ~20% at a latency risk. [SRE ch. 2, App. B]
- **Never run one copy in production;** a minimum of 3 tasks (losing 1 of 2 loses 50%); size clusters so a node loss (1 of 4 = 25%) still fits. [FDSD ch. 3; SRE ch. 20; KBP ch. 8]
- **Spread across failure domains** (rack, power, zone, region) and keep a minimum per location for failover. *Why:* when cluster B fails, A gets 1,200 QPS instead of 1,000 and the cascade spreads in minutes. [SRE ch. 2, 22; SRW ch. 11]
- **Replica-count traps:** five consensus replicas tolerate two failures; six tolerate only two as well; with three, maintenance plus one failure loses quorum. → `platform-and-cluster-operations.md` §6 [SRE ch. 23]
- **Caches that carry load are capacity:** a "capacity cache" service cannot serve under an empty cache. Either provision for full load without the cache or treat the cache as a hard dependency with its own redundancy. [SRE ch. 22; SEG ch. 25]

## 3. Estimates on paper

- **Turn every whiteboard design into resource numbers (non-abstract large system design):** requests/s × bytes, IOPS, RAM, network, machines, per failure domain; round generously, use scientific notation, state assumptions. *Why:* "Is it feasible?" and "Is it resilient?" are only answerable with numbers. [SRW ch. 12]
- **Worked example:** 5×10⁵ queries/s × 8.64×10⁴ s/day × 2 KB ≈ 86 TB/day; at 200 IOPS per disk, one write per entry needs 2,500 disks — IOPS, not size, forces sharding. Cross-DC consensus at ~25 ms per op gives 40 sequential ops/s per process, so 10⁴ ops/s needs ≥ 250 processes per DC. [SRW ch. 12] → `examples/worked-examples.md`
- **Separate components by how they grow** so each scales independently; double-check whiteboard math (a postmortem timeline shows an order-of-magnitude capacity error mid-incident). [SRW ch. 12; SRE App. D]
- **Ask at the end:** can we build it without magic, is it as simple as possible, does it fit budget and time, will it survive disruptions? [SRW ch. 12]
- → **distributed-systems** `system-design-method.md` for the full method.

## 4. Autoscaling

- **Scale up fast, down slowly; set min and max with quota to reach them.** *Why:* "Using autoscaling to scale up is more important and less risky than using it to scale down"; a CPU-burning bug scaled until all quota was wasted; a stuck dependency gets more stuck traffic. [SRW ch. 11, 13; KBP ch. 8]
- **Scale on a signal that tracks work,** LB-observed capacity or consumer lag, not an average that includes zombie instances; add cool-down and hysteresis. Throttle components that burn CPU without doing work, or the autoscaler "will scale indefinitely". [SRW ch. 11, 13; BEDM ch. 14]
- **Autoscale before load shedding kicks in, and teach load balancers that shed requests are expensive, not cheap.** *Why:* a utilization-aware LB saw 503s as idle capacity and sent all traffic to the shedding region (count an error as ~120% CPU). [SRW ch. 11]
- **Provide a kill switch and manual override** — "easy, obvious, fast, and well documented". [SRW ch. 11]
- **Dependency analysis first:** downstreams need headroom; separate quotas so one scaling service can't starve others; FaaS concurrency can overwhelm non-scaling stores (Bustle's Lambdas overloaded Redis). [SRW ch. 11; BM ch. 8]
- **Instances aren't instant** (10–45 min for Netflix VMs then): keep spare capacity, keep startup in seconds, or scale predictively from known patterns. [DOH ch. 15; CDep ch. 5; BM ch. 8]
- **Start with manual proactive scaling until you know the workload profile;** then add cluster autoscaling for variable load. [KBP ch. 8]
- **Stateful hotspots need routing or vertical scaling, not more replicas.** [SRW ch. 11]

## 5. Overload and cascading failure as requirements

- **A task must keep serving its provisioned rate under 2–10× excess load, rejecting the rest cheaply.** "It’s a common mistake to assume that an overloaded backend should turn down and stop accepting all traffic." [SRE ch. 21]
- **Provision for all critical traffic; let sheddable traffic absorb the shortfall.** [SRE ch. 21]
- **Exercise degraded modes:** "the code path you never use is the code path that (often) doesn’t work"; keep a few servers near overload and alert when many enter degraded mode. [SRE ch. 22]
- **Ramp load into new or cold clusters slowly** and keep all clusters at nominal load so caches stay warm. [SRE ch. 22]
- **Updates consume capacity:** account for in-flight updates or push off-peak. Don't depend on slack CPU in shared clusters. [SRE ch. 22]
- **"no amount of load shedding, autoscaling, or throttling will save our services when they all fail in sync"** — prepare flags, defaults and logging toggles in advance. [SRW ch. 11]
- Cascading-failure response → `incident-response-and-postmortems.md` §7.

## 6. Load testing

- **Load-test before most launches; behavior under overload can't be predicted from first principles.** *Why:* debug logging on backend errors cost more than normal handling and ground one service to a halt; GC thrashing; caches make unloaded services slower. [SRE ch. 27; SRW ch. 8]
- **Test until failure and beyond:** find the breaking point, check the error rate rises without throughput collapsing, test gradual and impulse load, test recovery (does it leave degraded mode without humans; how far must load drop?), check correctness under load for stateful systems, each component separately. [SRE ch. 22]
- **Two purposes:** regression (each release sustains the previous release's load) and prediction (10%/month growth → test at 110% of peak; pre-launch forecast load). [KBP ch. 20]
- **Automate performance tests in the pipeline and fail on regressions** (DOH: > 2% from the previous run); run a subset daily and more weekly; actually check the numbers against targets. [DOH ch. 10; BM ch. 9]
- **Model real usage** (read/write mix, resources hit); naive replay leaks data and tokens and hits stale content; a single-user test gives a fake cache hit rate. See Apply in §9. [KBP ch. 20]
- **Test a full clone with its dependencies, never production storage; generate load from many distributed workers;** inside the cluster for max load, outside to exercise edge LBs; stay within committed resource limits. [KBP ch. 20; SRE ch. 22]
- **Use production-like data volume and topology;** compare base and candidate on the same machine or calibrate over runs; watch RPS, p90/p99 latency and resource shifts (2× memory) even when the test passes. [KBP ch. 7; SEG ch. 14] → **performance** for percentile and coordinated-omission pitfalls
- **Prefer dark launches, shadow traffic and canaries for realistic load** when preprod is expensive or unrealistic (Facebook Chat ran invisible load from every session for months before 70M users). [DOH ch. 12; CDep ch. 11; SRW ch. 16]
- **Test popular clients and noncritical backends:** do clients back off with jitter, queue during outages, stampede after an update? Does a blackholing noncritical backend exhaust the frontend? [SRE ch. 22, 27]
- **Pod shape matters:** 5 pods × 3 cores ≠ 3 pods × 5 cores for GC runtimes; tune empirically. [KBP ch. 20]

## 7. Chaos engineering, game days, DiRT

- **Chaos engineering = "experimenting on a system in order to build confidence in the system’s capability to withstand turbulent conditions in production"** — the system includes people and process; "running a chaos engineering tool doesn’t make you resilient." [BM ch. 12]
- **Prerequisites:** good monitoring (the test also checks whether monitoring suffices), automated recovery, a tested rollback/abort, small blast radius. *Why:* a DiRT test blocking one of a hundred databases broke many services and the untested rollback failed: "We now require thorough testing of rollback procedures before such large-scale tests." [KBP ch. 5, 20; SRE ch. 13]
- **Experiment shape:** hypothesis and steady-state SLIs → realistic event → control group → run → judge by SLIs → abort criteria → write up. Gate each step on SLIs being within tolerance. [KBP ch. 5; SRW ch. 3]
- **Escalate gradually:** latency between services (a proxy injecting 2,000 ms), ~10% of pods in one Deployment, a namespace, ~10% of nodes, a zone, a region. [KBP ch. 20; DOH App. 9; BM ch. 12]
- **Test plausible rare events for your resilience target, not average cases;** skip failures your providers absorb; "a mobile game" needs far less than an aircraft. [KBP ch. 20]
- **Run in production when tolerance allows; otherwise a loaned instance under synthetic load** ("Let’s burn a search cluster to the ground!" quarterly — predict, impair, compare; systems rarely degrade as gracefully as expected). [SRE ch. 28; DOH ch. 4, 19]
- **Game days (Robbins):** announce a future catastrophe, let teams remove SPOFs and add failover, drill, then execute — escalating until routine. "a service is not really tested until we break it in production." [DOH ch. 19]
- **DiRT tests people and business processes too:** comms bridges capped at 50 people, unknown emergency purchasing. Plan it, then launch as a surprise; it's expensive, so infrequent; continuous low-level chaos runs in the background. [DOH ch. 19; SEG ch. 14; SRE ch. 11; BM ch. 12]
- **Do what you're sure of when the best people are around,** not at 2 a.m. Saturday: "Until your system has actually failed, you don’t truly know how that system ... will react." [SRE ch. 13]
- **Deliberate outages against over-reliance:** if a dependency over-delivers its SLO, synthesize a planned outage (Chubby) so callers find hidden hard dependencies. [SRE ch. 4]
- **Statistical chaos isn't repeatable;** log the seed and replay failures as release tests. [SRE ch. 17]
- **Persistence layers too** (Netflix rebooted 218 of 2,700+ Cassandra nodes; 22 failed to return; zero downtime). [DOH ch. 19]
- → DR drills and restore tests: `backups-and-disaster-recovery.md` §6.

## 8. Batch, schedules and shared clusters

- **Jitter scheduled jobs; don't all run at midnight.** *Why:* 30 teams × MapReduce at 0 0 * * * is a thundering herd. [SRE ch. 24]
- **Don't add workers to a struggling pipeline blindly;** "nothing is harder on cluster infrastructure ... than a buggy 10,000 worker pipeline job". Watch overlapping (Moiré) peaks across pipelines. [SRE ch. 25]
- **Separate batch from production priority;** an execution interval shorter than scheduling delay stacks runs or kills a nearly finished one. [SRE ch. 25]
- **Shared pools let batch soak up serving slack** (serving requests sum to machine size at ~30% use), with throttled rescheduling and termination warnings for serving. Guard one-off jobs with quotas (8,000-worker debug runs, forgotten 1,000-VM load tests). [SEG ch. 25]
- **Broker quotas** so one producer or replaying consumer can't saturate a cluster (e.g., cap a client at 20% of broker CPU). [BEDM ch. 14]

## 9. Disagreements and Apply lines

| Debate | Positions | Apply |
|---|---|---|
| Traffic replay for load tests | KBP ch. 7: replay is useful; KBP ch. 20: "not a best practice" | Model-based load by default; replay only scrubbed, re-signed traffic against a clone with time-shifted data. |
| Chaos where | KBP ch. 20: test environments; KBP ch. 5, DOH, Netflix: production | Start in staging; move to production once monitoring, auto-recovery and abort switch exist and the error budget can pay for it. |
| Preprod load tests vs production | CDep: prefer shadow/canary over costly preprod tests; BM/KBP: prod-like perf environment | Both: preprod regression tests in the pipeline; shadow/dark-launch for realistic peak load before big launches. |
| Autoscaling by default | KBP: manual first; SRW: conservative autoscaling with bounds | Manual + alerts until the profile is known; then autoscale up aggressively, down slowly, with min/max. |
| Who needs chaos | SEG: only systems with enough fault tolerance; Netflix: everyone | Not dogma: a small service with an SLO of 99.5% needs tested backups and a failover drill, not a Chaos Monkey. |
