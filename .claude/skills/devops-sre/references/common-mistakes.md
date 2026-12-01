# Common mistakes

A review catalogue: each mistake with the failure it causes, the fix, and where the full rule lives. Use it when reviewing a pipeline, a rollout plan, an alert set, a postmortem, a platform proposal or an ops team's way of working.

Format: **Mistake** → *what goes wrong* → fix → [source] → reference.

Contents: 1. Delivery and pipelines · 2. Rollouts and changes · 3. Infrastructure and config · 4. SLOs and alerting · 5. Incidents and postmortems · 6. Observability and log pipelines · 7. Capacity and automation · 8. Platforms and Kubernetes · 9. Organization and culture

## 1. Delivery and pipelines

- **Long-lived branches and release trains.** *LinkedIn's integration took weeks and manual deploys "ran late into the night and frequently caused bugs and outages".* Trunk-based development, flags, branch by abstraction. [FDSD ch. 5; DOH ch. 6] → `ci-cd-pipelines.md` §2
- **Ignoring red builds.** *More breaks pile on, tests rot, a weeks-long "stabilization phase" appears.* Stop the line, revert first. [DOH ch. 10] → `ci-cd-pipelines.md` §6
- **Nightly builds as CI.** *A break found tomorrow has ten changes on top; "slow and periodic feedback kills".* Build every commit. [DOH ch. 10]
- **Rebuilding per environment.** *Production runs something nobody tested.* Build once, promote the same artifact. [BM ch. 7; CAAP ch. 3] → `ci-cd-pipelines.md` §4
- **`latest` tags in production.** *Re-apply is a no-op, no traceability, rollback impossible.* Immutable semver + SHA tags. [GOK ch. 2; KBP ch. 5]
- **Building only for your laptop's CPU.** *arm64 images won't run on amd64 nodes.* Multi-arch builds. [FDSD ch. 3]
- **Tolerating flaky tests.** *People ignore red, and real breaks slip through.* Quarantine with a bug and owner; budget < 1 failure per 1,000 runs. [SEG ch. 23; KBP ch. 2]
- **End-of-project hardening phases.** *Defects batch up; integration fails late.* Test in daily work. [DOH ch. 5]
- **Continuous deployment without tests or rollback.** *Bad code reaches every environment fast.* Meet the preconditions first. [CDep ch. 4; KBP ch. 5] → `ci-cd-pipelines.md` §9
- **Deploying from laptops or with personal credentials.** *Unrepeatable deploys, audit gaps, broken automation when people leave.* Dedicated deploy system, machine identities. [FDSD ch. 5]
- **Pipeline config outside version control.** *REA lost every pipeline in one incident.* Pipelines as code. [CDep REA]

## 2. Rollouts and changes

- **Global all-at-once pushes, especially of "low-risk" config.** *A Friday config push crash-looped a whole fleet; it "wasn’t considered risky".* Stage every change, canary config too. [SRE ch. 13; SRW ch. 14; KBP ch. 7] → `deployment-strategies-and-release-safety.md` §4, §9
- **Treating config as safer than code.** *Config pushes cause 31% of Google's outages.* Version, review, validate, roll out gradually. [SRW App. C; FDSD ch. 6]
- **Shipping a schema change with the code that needs it.** *Old instances hit the renamed column: failed requests and lost data.* Expand–contract, migrations deployed alone, sync writes. [CDep ch. 10] → `deployment-strategies-and-release-safety.md` §7
- **Lockstep or ordered multi-service deploys.** *Ordering grows ~n²; rollback cascades; "a short burst of application 500s" becomes normal.* N/N+1 compatibility, flags enabled after both sides ship. [CDep ch. 3; FDSD ch. 6; BEDM ch. 16]
- **Diagnosing before rolling back.** *Tight SLOs leave no time; 99.99% is ~15 minutes a quarter.* Roll back first. [SRE App. B; SRW ch. 8] → `deployment-strategies-and-release-safety.md` §8
- **Resuming a rollout after a mitigation but before root cause.** *Google Home's bug reached 100% of users on a weekend.* Pause until the cause is known. [SRW ch. 9]
- **Dead flags and never-removed toggles.** *Knight Capital lost $440 million.* Removal ticket at creation; kill switches documented. [SRE ch. 9; DOH ch. 18]
- **Responding to failures with more approvals and freezes.** *Bigger batches, longer lead times, more incidents.* Smaller changes, automated gates. [DOH ch. 3, 18; Acc ch. 7]
- **Partial deployments used as product experiments.** *A manual gate that blocks urgent fixes.* Flags for releases; deployments stay automatic. [CDep ch. 12]
- **Blue-green on a stream processor that emits events.** *Duplicate or overwritten output.* Rolling or full-stop. [BEDM ch. 16]
- **Copying production data to staging.** *Weaker controls, GDPR exposure.* Test in production behind flags with marked test data. [CDep ch. 11]

## 3. Infrastructure and config

- **ClickOps and manual production changes.** *Drift; environments matched production only 50% of the time.* Everything from version control; disable logins. [DOH ch. 9; FDSD ch. 2] → `infrastructure-as-code-and-gitops.md` §1, §3
- **Partial IaC adoption.** *Some keep changing things by hand, which "invalidates most of the benefits of IaC".* Stop manual changes as each part moves. [FDSD ch. 2]
- **Mixing `kubectl edit/scale` with declarative apply.** *Stale fields survive; a later sync silently reverts.* Change through Git only. [GOK ch. 2]
- **HPA-owned `replicas` kept in Git.** *Sync scales the Deployment to one replica.* Remove the field. [GOK ch. 2]
- **`helm --set` in deploys.** *Not declarative, not reproducible.* Values files in Git. [GOK ch. 3]
- **Copy-pasted per-environment or per-region directories.** *"guaranteed to lead to drift".* Templates with overlays. [KBP ch. 7; GOK ch. 3]
- **Plaintext or base64 secrets in Git.** *"Base64 encoding is not the same thing as encryption."* External store or sealed secrets. [GOK ch. 7] → **security-audit**
- **An empty set meaning "everything".** *Diskerase wiped a CDN; `/` marked the whole web as malware.* Validate inputs; keep the previous config on implausible input. [SRE ch. 7, App. B]
- **Unset variables falling back to silent defaults.** *A collector started on port 0 and did nothing.* Fail on missing required config. [LiA ch. 7]
- **Running `destroy` in production.** *"there’s no “undo” for the destroy command".* [FDSD ch. 2]
- **Trusting generated infra code (GenAI) unreviewed.** *Hallucinated APIs and inconsistent output.* Use for boilerplate; verify security and reliability. [FDSD ch. 11] (Agent workflow → agentic-engineering `references/working-with-agents.md` §1.)

## 4. SLOs and alerting

- **100% or *as many nines as possible* targets.** *No budget to change anything; users can't tell 99.99% from 100% behind a 99% phone.* Pick the target users need. [SRE ch. 3] → `slos-and-error-budgets.md` §4
- **SLOs that don't drive alerts or decisions.** *Thresholds "aren’t integrated with SLOs"; budgets ignored.* Burn-rate alerts and a signed policy. [SRW ch. 3, 5]
- **`for:` durations on SLO alerts.** *A 100% outage pages after an hour, having burned 140% of the monthly budget.* Multiwindow burn-rate alerts. [SRW ch. 5] → `alerting-and-on-call.md` §3
- **Paging on causes (CPU, one host).** *Noise trains people to ignore pages.* Page on symptoms; causes go to dashboards or tickets. [SRE ch. 6]
- **Common alerts nobody investigates.** *"Kindling" for the next big incident.* Investigate fully or fix the rule. [SRE ch. 30]
- **σ thresholds on skewed ops data.** *Pages at "2:37 AM, 4:13 AM, 5:17 AM" and missed 50% drops.* Smoothing, seasonal comparisons, or SLO alerts. [DOH ch. 15]
- **Untested alerts.** *Rules may "not fire for months or years after you configure them".* Test rule evaluation and routing. [SRW ch. 4]
- **Shrinking a rotation or converting emails to tickets without a plan.** *Perceived and real overload.* Model the load before changing it. [SRW ch. 17]

## 5. Incidents and postmortems

- **Not declaring early.** *Unmanaged incidents take longer.* Declare on clear criteria, downgrade freely. [SRW ch. 9] → `incident-response-and-postmortems.md` §2
- **Root-causing before mitigating.** *Rolling back at 9:56 would have ended it by 10 a.m. instead of 12:11.* Mitigate as soon as you know where. [SRW ch. 9]
- **Troubleshooting tools that depend on the failing system.** *CSG responders worked blind for hours.* Out-of-band access and comms, practiced. [SRE ch. 13; DOH ch. 19]
- **Blame and counterfactuals in postmortems.** *People hide information; low-trust controls make recurrence likelier.* Blameless analysis of systems. [DOH ch. 18; SRW ch. 10] → `incident-response-and-postmortems.md` §11
- **Action items with no owner or priority.** *The same outage repeats.* Tracked items, prioritized like features. [SRW ch. 10]

## 6. Observability and log pipelines

- **Averages instead of distributions.** *1% of requests at 5 s hide behind a 100 ms mean.* Histograms and percentiles. [SRE ch. 6]
- **High-cardinality metric labels.** *Storage and query blow-up.* IDs in logs or event stores. [BM ch. 10; SDI2 ch. 5] → `observability.md` §3
- **Only white-box monitoring.** *Requests that never arrive are invisible.* Black-box probes. [SRE ch. 10]
- **No correlation IDs from day one.** *"Easy to do at the start and hard to retrofit later".* [BM ch. 10]
- **Collector defaults left as-is:** no persisted tail position, `flush_at_shutdown` false, overflow that throws events away, shared position files, two `Match *` outputs. *Silent log loss.* Set durability explicitly. [LiA ch. 2–4] → `observability.md` §5
- **Schema-enforcing sinks dropping records silently.** *"Fluentd will be none the wiser, resulting in data loss".* [LiA ch. 4]
- **Mounting config over an image's config folder.** *The mount hides the files already there.* Mount into a separate directory. [LiA ch. 8]
- **Monitoring that dies with production.** *Blind during the outage.* Separate utility cluster or HA monitoring. [KBP ch. 3; DOH ch. 14]

## 7. Capacity and automation

- **Autoscaling without bounds.** *A CPU-burning bug scales "until all available quota is wasted"; a stuck dependency gets more stuck traffic.* Min/max bounds and a kill switch. [SRW ch. 11] → `capacity-and-load-testing.md` §4
- **Load balancer treating fast errors as spare capacity.** *All traffic went to the region shedding 503s.* Count errors as >100% utilization; design LB, shedding and autoscaling together. [SRW ch. 11; SRE ch. 20]
- **Disabled or 30 s timeouts on pools to a slow dependency.** *Connections rose from ~40 to ~800 in five minutes and the site fell over.* Timeouts, bulkheads, breakers. [BM ch. 12] → **distributed-systems** `resilience-patterns.md`
- **Midnight cron for everyone.** *Thundering herd.* Jittered schedules. [SRE ch. 24]
- **Non-idempotent automation and implicit safety signals.** *Retried decommissions re-erased machines; automation that read an unused first disk as no storage configured wiped a cluster.* Idempotence, blast-radius caps, halt on unknown state. [SRW ch. 10; SRE ch. 7] → `toil-and-automation.md` §5
- **Automation nobody exercises.** *Failover rots between uses.* Drill it. [SRE ch. 7]

## 8. Platforms and Kubernetes

- **Kubernetes, mesh and twelve microservices for a three-person startup.** *"paying a massive cost to solve problems they don’t have".* Minimum effective dose. [FDSD ch. 1; BM ch. 8] → `platform-and-cluster-operations.md` §2
- **Building a platform nobody asked for.** *Low adoption, wasted team.* Thinnest viable platform; pave existing trails. [TT ch. 5; CAAP ch. 9]
- **A shared platform every team must change in lockstep.** *Teams "tripping over each other" (SB&G's "Chef all the things").* Versioned modules, self-service. [TT ch. 5]
- **Shared layers that force multi-team changes.** *Etsy's Sprouter: "almost every deployment caused a mini-outage".* Remove the layer incrementally. [DOH ch. 7]
- **Single replica, no anti-affinity, no PodDisruptionBudget.** *Node drain or crash takes the service down.* [KBP ch. 1, 8]
- **Liveness probes that check dependencies.** *A shared outage restarts every pod.* Shallow liveness. [KBP ch. 5; MP ch. 11] → `platform-and-cluster-operations.md` §3
- **Apps in `default` without quotas or limits.** *Noisy neighbours, rejected pods when quotas lack LimitRange defaults.* [KBP ch. 8]
- **Running the app as root, configured by user data, without a supervisor.** *Nothing restarts it; 16 KB limit.* [FDSD ch. 1]
- **Webhooks matching all resources or failing open silently.** *Cluster-wide denials or skipped policy.* Scope narrowly; alert on fail-open. [KBP ch. 17]
- **Hardcoded IPs.** *"frequent bugs and outages due to errors in the configuration files".* Service discovery. [FDSD ch. 7]

## 9. Organization and culture

- **"Rename and shame":** retitling ops as DevOps/SRE with nothing else changed. Give ownership, engineering time and parity of esteem. [SRW ch. 1, 8] → `delivery-metrics-and-culture.md` §7
- **Separate gatekeeping QA, ops or security teams.** *Ticket queues where "every project ends up moving at the same slow crawl".* Embed skills or offer self-service. [DOH ch. 7; CDep OTTO]
- **Measuring only release incidents.** *CSG's real problem was the 98% in operations.* [DOH ch. 12]
- **Using DORA metrics to rank teams.** *"whenever there is fear, you get the wrong numbers".* [Acc ch. 2]
- **Local optimization** (feature completion, Ops availability). *Global flow worsens.* [DOH ch. 2]
- **Approvers far from the work.** *They "rubber stamp their approvals".* Peer review plus pipeline. [DOH ch. 3, 18]
- **Low-trust compliance controls.** *Etsy's PCI zone bred "fear and reluctance around deployment and maintenance".* Automated controls with evidence. [DOH ch. 23]
- **Splitting a codebase too early.** *A one-commit fix became "a multi-week slog" across dozens of services.* Split only truly independent parts at scale. [FDSD ch. 6] → **design-decisions**
- **Survive-the-week on-call culture.** *Duplicate pages ignored, no fixes.* Ownership and engineering time for the rotation. [SRW ch. 8]
