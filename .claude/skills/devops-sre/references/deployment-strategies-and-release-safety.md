# Deployment strategies and release safety

Deploy vs release, rollout strategies (rolling, blue-green, canary, progressive delivery), canary design and math, feature flags, schema and contract changes during mixed-version rollouts, rollback vs fix-forward, config pushes, global and client rollouts, testing in production, launch reviews and change freezes. Pipeline stages and approval → `ci-cd-pipelines.md`. API versioning policy → **design-decisions**. Schema evolution in event streams, sagas, retries → **distributed-systems**. Probes and Kubernetes rollout mechanics → `platform-and-cluster-operations.md` §3.

Format: **Rule** → *Why* → [source]. Quotes are verbatim from the book.

Contents: 1. Why rollout safety comes first · 2. Deploy vs release · 3. Choosing a strategy · 4. Canary design · 5. Feature flags · 6. Contracts and mixed versions · 7. Database and stateful changes · 8. Rollback, mitigation, fix-forward · 9. Config changes · 10. Global, client and device rollouts · 11. Testing in production · 12. Launch reviews, freezes and timing · 13. Disagreements and Apply lines

## 1. Why rollout safety comes first

- **Most outages are changes.** "roughly 70% of outages are due to changes in a live system"; Google 2010–2017 triggers: binary push 37%, configuration push 31%, user behavior change 9%, pipeline 6%, provider change 5%, performance decay 5%, capacity 5%, hardware 2%. The levers: "Implementing progressive rollouts • Quickly and accurately detecting problems • Rolling back changes safely when problems arise". [SRE ch. 1; SRW App. C; FDSD ch. 6]
- **Small, frequent releases are the safety mechanism, not the risk.** *Why:* "frequent releases result in fewer changes between versions"; deferring deploys grows batches, which makes deploys rarer and more painful (spiral); Bazaarvoice's first big release had 44 customer incidents. Facebook: a deploy can absorb only so many changes, so more changes need more deploys. [SRE ch. 8–9; DOH ch. 2, 11–12; FDSD Preface]
- **Deploy one commit (or a few) at a time** so root cause is a small diff and rollback doesn't undo unrelated work ("it often takes less than one hour to determine the root cause"). [CDep ch. 2]
- **Fit rollout speed to risk:** dev/preprod push on green hourly; user-facing services one cluster then exponential expansion; sensitive infrastructure "over several days, interleaving them across instances in different geographic regions." [SRE ch. 8]
- **Use SLO math to size rollout risk:** at 99.999% monthly, a 100% outage burns the budget "in 26 seconds"; staging to 1% of users stretches that to 43 minutes. Bad pushes cost twice the budget of DB failures in SRW's example → fix releases first. [SRW ch. 2, 5] → `slos-and-error-budgets.md`
- **Zero-downtime deploys are a prerequisite for deploying often** and let you release in working hours without warning consumers; FT cited them as their single biggest delivery-speed gain. Kubernetes only for this is "huge overkill". [CDep ch. 4; BM ch. 8]

## 2. Deploy vs release

- **Deployment installs a version; release exposes behavior to users.** "not every deployment is a release, and a release doesn’t require a deployment". Engineers own deploys (many per day, invisible); product owns releases. Any unplanned observable change from a deploy "should be considered a regression". [DOH ch. 12; CDep ch. 3; BM ch. 8]
- **Two families, combinable:** environment-based (blue-green, canary, cluster immune system) and application-based (feature flags, dark launch). [DOH ch. 12]
- **Separate experiments from rollouts:** a canary asks *is the release broken?* and is rolled back by the CD tool; an A/B test asks *is the hypothesis right?* and may drop the feature. "canary releases are designed to tell you if there is an unexpected issue with your release. A/B tests, on the other hand, are designed to tell you if your hypothesis about user behavior is correct." [CDep ch. 12; ASDI ch. 1]
- **Never use partial deployments as partial releases** (N+1 on some instances while product compares): it is a manual gate that blocks urgent fixes. [CDep ch. 4, 12]
- **No manual steps inside a deployment;** "Partial deployments with manual activity around them are still a gate to production." [CDep ch. 4]
- **Promotion to production is a business decision once every passing build is production-ready;** the mechanism (PR to the prod environment) is the same whether a human or the pipeline triggers it. [GOK ch. 10; FDSD ch. 5]
- **Readiness to deploy any time yields most of the value** even before you deploy that often. [SEG ch. 24]

## 3. Choosing a strategy

| Strategy | Use when | Cost / caveat | Sources |
|---|---|---|---|
| Recreate / downtime | Workloads that tolerate outage (queue consumers); some data migrations, where brief downtime "can sometimes make a data migration 10 times cheaper and less error prone" | User-visible downtime | KBP ch. 6; FDSD ch. 5 |
| Rolling | Stateless, backward-compatible services | Mixed versions live; bugs after readiness reach a growing share | GOK ch. 5; MP ch. 12 |
| Rolling with replacement | Stateful clusters (Consul, Elasticsearch, ZooKeeper): move the disk to the new replica | Slow; one node at a time | FDSD ch. 5 |
| Blue-green | Instant cutover, fast rollback, non-backward-compatible or sticky releases | 2× capacity; in-flight transactions, schema compatibility, deleting both envs by accident | DOH ch. 12; GOK ch. 5; KBP ch. 5 |
| Canary | Validate with real traffic and dependencies on a subset | Longer deploys, version skew, needs good metrics | SRW ch. 16; GOK ch. 5 |
| Progressive delivery | Automated metric analysis, auto-promote and auto-rollback (Argo Rollouts, Spinnaker/Kayenta, Flagger) | Needs metrics pipeline and analysis | GOK ch. 5; BM ch. 8 |

- **Rolling config that never drops capacity:** `maxSurge` > 0 with `maxUnavailable: 0`, readiness gates, preStop drain, auto-rollback. AWS ASG instance refresh: `min_healthy_percentage = 100`, `max_healthy_percentage = 200`, `auto_rollback = true`. Ansible in place: `serial: 1`, `max_fail_percentage: 30` so "you never lose more than one server to a broken update". Verify with a request loop during the deploy. Kubernetes defaults are 25%/25%. [FDSD ch. 3; GOK ch. 5; KBP ch. 5]
- **A stuck rollout** (bad image name, missing env var) leaves old pods serving: fix forward or `kubectl rollout undo deployment <name>`. [MP ch. 12]
- **Start with rolling; add blue-green and canary once comfortable;** always test client-connection and schema-upgrade handling. Canaries are optional for many small orgs: tests, flags and alerts may do. [KBP ch. 5; CDep ch. 4]
- **Blue-green across two sites doubles as DR practice:** "by routinely using both environments, we are continually ensuring that our disaster recovery process works". [DOH ch. 12] → `backups-and-disaster-recovery.md` §6
- **Event consumers:** blue-green needs its own store copy and consumer group, switched once lag catches up — never for services that produce output events from input streams (duplicates/overwrites; use rolling or full-stop). Rolling only without breaking changes to state stores, internal topology or schemas ("one of the most common mistakes"). [BEDM ch. 16]
- **Lame duck and graceful shutdown:** SIGTERM → stop accepting → finish in-flight → exit; drain "between 10s and 150s depending on client complexity"; prewarm restarted tasks before full traffic. [SRE ch. 20] → `platform-and-cluster-operations.md` §3
- **Long-running jobs don't belong on serving instances;** externalize job state so a redeploy resumes them. [CDep ch. 5]
- **Map every cache between client and server and how deploys invalidate it;** at 10–20 deploys a day, misses add load. Version frontend assets on the CDN for quick rollback. [CDep ch. 5, TravelPerk]

## 4. Canary design

- **A canary is "a partial and time-limited deployment of a change in a service and its evaluation"** — canary vs control, effectively an A/B test. It needs a subset deploy, a good/bad evaluation, and integration into the release process. [SRW ch. 16]
- **Size by error budget:** budget impact ∝ traffic exposed (20% errors on a 5% canary = 1% overall). [SRW ch. 16]
- **Ramp by orders of magnitude:** "start by having the release impact 0.1% of user traffic, and then scaling by orders of magnitude every 24 hours while varying the geographic location of servers being upgraded (then on day 2: 1%, day 3: 10%, day 4: 100%)"; host-percentage ladders like 1, 5, 10, 25, 50, 75, 100% work too. [SRE ch. 17; ASDI ch. 1]
- **Duration fits cadence** (daily releases can't have week-long canaries); "We strongly advise running only one canary deployment at a time." Cover peak load: "Performance defects typically manifest only under heavy load". Tune from past canary failures. [SRW ch. 16]
- **Metrics: start from SLIs, rank by how well they show user pain, "perhaps no more than a dozen".** CPU is a poor canary metric; exclude 4xx; isolate per-process, per-request metrics; "If a metric can change wildly with no impact to service, it’s unlikely to make a good canary metric." Metric intervals must be ≤ canary duration. [SRW ch. 16]
- **Compare against a concurrent control, not before/after:** "time is one of the biggest sources of change in observed metrics". [SRW ch. 16; CDep ch. 12]
- **Multi-stage:** a small first stage watching crashes and request failures, larger later stages for subtle metrics; also check absolute SLOs (shared backends can move both arms). [SRW ch. 16]
- **Canary everything, including "low-risk" config.** *Why:* a global Friday config push crash-looped an anti-abuse fleet; the change "wasn’t considered risky, and therefore followed a less stringent canary process". [SRE ch. 13]
- **Gate each stage on SLIs** ("verify that VALET is within tolerance before rolling out a change to the next server, zone, or region") and auto-roll back when user-facing metrics leave range (cluster immune system). [SRW ch. 3; DOH ch. 12; GOK ch. 8]
- **Sticky assignment** so a user doesn't flip versions mid-session; single-digit % start, ramp over hours. [CDep ch. 12]
- **Pipelines and batch jobs:** canary at least one work unit; keep a unit's stages in one pool; or flag-ramp the data share ~1%, ~10%, ~50%, 100% with two-phase mutations. [SRW ch. 13, 16]
- **A canary "isn’t perfect":** it catches order-1 bugs; data-corrupting higher-order bugs need validation too. [SRE ch. 17]

## 5. Feature flags

- **Uses:** hide unfinished trunk work, kill switch without a deploy, graceful degradation under load, per-cohort ramp, A/B tests, turning off features when a dependency fails. Ramp: off → employees → 1% → 10% → 50% → 100%. [DOH ch. 12; FDSD ch. 5; SRE ch. 27; BM ch. 8]
- **Build kill switches for launches:** Knight Capital lost $440 million in a fifteen-minute deployment error while teams "were unable to disable the production services". [DOH ch. 18; SRE ch. 27]
- **Default off.** "The default value for all feature toggles is off." [FDSD ch. 5]
- **Pick flag vs expand–contract per change:** new features → flag by default; refactoring live behavior → expand–contract, unless big or performance-affecting. [CDep ch. 3]
- **One toggle, outermost layer, evaluated once** where behavior diverges; at most one level of nesting; separate toggles for separately releasable increments. [CDep ch. 6–8]
- **Test both paths until removal;** cover toggled features with E2E tests that bypass the toggle. [CDep ch. 3, 6]
- **Prefer runtime flags with a per-request override for production testing;** the flag service can become "a new single point of failure" — cache, default safely. Buy (Unleash, LaunchDarkly) or start with a config file; set it up in iteration 0. [CDep ch. 3; BM ch. 8]
- **Roll flag flips gradually through a config service, never 100% at once.** [SEG ch. 24]
- **Remove release flags ~1–2 weeks after go-live via a backlog task;** long-lived business config needs real config, not toggles. *Why:* dead flags are "a metaphorical time bomb waiting to explode" (Knight Capital). [CDep ch. 7–8; SRE ch. 9]
- **Don't build inventory behind flags:** "That would just mean building inventory in a different place: production." Keep an A/B calendar so built features don't wait months. [CDep ch. 3, 6, 12]
- **Flags don't protect sensitive features** (client code can be scraped). [SEG ch. 24]
- **Config as flags in Kubernetes:** version ConfigMaps by name (`app-config-v2`) or add a `checksum/config` annotation, so each change is a health-checked rollout; env vars are read once. [KBP ch. 1, 4]

## 6. Contracts and mixed versions

- **Every interprocess boundary is a contract** (UI↔API, API↔schema, queues, caches); Hyrum's Law makes latency and ordering part of it. [CDep ch. 3]
- **Every version N+1 must work with production version N of everything else,** both directions, so services deploy and roll back in any order: "every version N + 1 of any system is always compatible with production version N of any other system". No simultaneous deploys, delayed merges or paused pipelines (they normalize "a short burst of application 500s"). [CDep ch. 3–4; FDSD ch. 6]
- **Under continuous deployment, change providers before consumers;** put the feature toggle first, on the outermost consumer. [CDep ch. 3]
- **Wrap new cross-service calls in flags enabled after both sides deploy;** ordering dependencies grow ~n². [FDSD ch. 6]
- **Lockstep deploys signal bad boundaries.** [BEDM ch. 16; BM ch. 7] → **design-decisions**
- **Test version-skew combinations** and block rollouts until bad combinations are impossible. [SRE ch. 17]
- **Breaking API change:** add new, deploy both, deprecate, watch access logs for old-endpoint use, remove at zero; generate schemas to catch breaking changes in PR review. [FDSD ch. 6; CDep Maze] → **design-decisions** `api-design.md`

## 7. Database and stateful changes

- **Schema changes are backward compatible and deploy separately from the code using them.** *Why:* during rolling or blue-green, N and N+1 run together; a rename shipped with its code breaks old instances and loses data. "database evolutions should always be deployed on their own". [CDep ch. 10; KBP ch. 5; GOK ch. 3]
- **Expand–contract:** "we make only additive changes to our database; we never mutate existing database objects"; remove old columns only after rollout completes. [DOH ch. 12; KBP ch. 5]
- **Expand–contract loses writes made between expand and migrate unless you sync:** double-write (add column → write both → backfill + NOT NULL → read/write new → drop old) or double-read (`COALESCE(new, old)`), five deploys each. A key migration took 13 small deploys, each testable in production. [CDep ch. 9–10]
- **New columns nullable or defaulted; backfill, then add NOT NULL.** Check readers tolerate new fields (document stores deserializing whole entries may break). [CDep ch. 9]
- **Migrations as code** (Flyway, Liquibase): ordered files in VCS, run by the pipeline or in-cluster PreSync hooks rather than CI scripts with prod access. [FDSD ch. 9; GOK ch. 9]
- **Test migrations against realistic volume:** CSG's failures came from "100’s of MB vs. 100’s of GBs". [DOH ch. 12]
- **NoSQL still has a read schema:** migrate on read (versioned upgraders), convert on write, or a background job after the deploy that writes the new format. [CDep ch. 10]
- **Back up before risky releases** (Helm pre-upgrade hook). [KBP ch. 6] → `backups-and-disaster-recovery.md`
- **Event-driven full-stop deploy:** validate streams, permissions and schemas → stop, reset offsets/state as needed → deploy → validate lag and errors; if rebuilding state is expensive, deploy as a new service for fast rollback. Plan reprocessing side effects (resending "multiple years’ worth of promotional emails"). [BEDM ch. 16]
- **Parallel run for migrations:** both implementations get each request; only one is source of truth — never double side effects. DFP→F1 required the new pipeline's output to match the old exactly. [BM ch. 8; SRE ch. 31]

## 8. Rollback, mitigation, fix-forward

- **"If unexpected behavior is detected, roll back first and diagnose afterward in order to minimize Mean Time to Recovery."** [SRE App. B, ch. 30]
- **"roll back, fix, and roll forward" beats "roll forward, fix, and roll forward again."** *Why:* 99.99% is ~15 min of budget a quarter; a roll-forward build may exceed it. Avoid changes that can't be rolled back (API-incompatible, lockstep). [SRW ch. 8]
- **Restore options by risk:** flip the flag (no deploy) → drain/shift traffic away (seconds) → roll back → fix forward. Fix forward only with fast pipelines, good tests and telemetry. [DOH ch. 16; SRW ch. 8–9]
- **You need only the location of the cause to mitigate:** "To mitigate an incident, you don’t have to fully understand the details—you only need to know the location of the root cause." [SRW ch. 9] → `incident-response-and-postmortems.md` §3
- **Rollback isn't enough after data corruption.** [SRW ch. 8] → `backups-and-disaster-recovery.md` §7
- **Pause a rollout until the root cause is known,** even after a mitigation worked. [SRW ch. 9]
- **During an incident deploy nothing major — except the rollback.** [SRW ch. 13]
- **GitOps rollback = `git revert` through a PR, never `git reset`** (audit trail). [GOK ch. 4]
- **Every change rollbackable "with two clicks";** automate rollback when confidence is high. [SEG ch. 23]
- **Optimize for MTTR, not only MTBF:** most orgs spend "little to no effort on better monitoring or recovering from failure". [DOH ch. 16; BM ch. 9]

## 9. Config changes

- **Treat config pushes like binary releases:** "Configuration changes are just as likely to cause outages as code changes." Gradual rollout, rollback, auto-halt; "avoid a global all-at-once push". [FDSD ch. 6; SRW ch. 14; SEG ch. 14]
- **Classify config files:** MTTR levers (edited only in emergencies) vs release state (changes often) — the latter must go through release testing or "that file will dominate site reliability in a negative way". Provide a noisy break-glass. [SRE ch. 17]
- **Config must be hermetic to be rollbackable** (a VCS file pointing at a network filesystem isn't). Rollback beats a patch. [SRW ch. 14]
- **Prefer build-time config in VCS;** runtime stores only for fast-changing values (discovery, flags). Promote static config with the release candidate. [FDSD ch. 6; SEG ch. 23]
- **Smoke-test that the binary starts with its real config** before rollout. [SEG ch. 14, 23] → `ci-cd-pipelines.md` §3

## 10. Global, client and device rollouts

- **Never deploy to all regions at once.** Order: canary region with internal/dogfood traffic soaked a few days → low-traffic region → high-traffic → one region per new input/load profile → parallel. Wait a time-to-smoke ≈ 2× the historical time problems took to appear. [KBP ch. 7; SRE App. B]
- **Ship dark region by region, then ramp the flag.** [KBP ch. 7]
- **DNS cutovers are slow:** TTL sets a floor and "not all DNS resolvers respect the TTL"; lower TTLs before migrations. [SRE ch. 19; FDSD ch. 7]
- **Ramp new clusters and cold caches slowly;** a capacity cache can't sustain load empty. [SRE ch. 22]
- **Push off-peak or provision overhead for update capacity loss.** [SRE ch. 22]
- **Mobile and desktop can't roll back:** staged store rollouts, server-controlled client config (sync rate, retries, dormant features), built-in force update, ship variants in one build, new code beside old with fallback. Backends support old app versions "for months or even years". [SRE ch. 27; CDep ch. 5; ASDI ch. 1, 12; SEG ch. 24]
- **Devices and appliances:** continuous delivery with consent windows, not continuous deployment. [CDep ch. 5]
- **A/B the deployment itself** against a placebo re-ship when user bases are large. [SEG ch. 24]

## 11. Testing in production

- **Preproduction lies:** data volume and shape, request patterns, instance counts, network rules, third-party versions. Testing in production is routine, and "TIP requires more discipline to do well". [CDep ch. 11; FDSD ch. 10; BM ch. 9]
- **Dark launch:** send a share of real traffic to the new path and discard the responses; Facebook Chat ran a hidden load harness in every session for a year, then went to seventy million users via employees → 1% → 5%. [SRE ch. 32; DOH ch. 12]
- **Traffic teeing / A/B diff testing** for parity; beware shared state (caches). [SRW ch. 16; SEG ch. 14]
- **Precise toggle targeting** for QA in production (specific users, not percentages). [CDep ch. 11]
- **Mark test data** with a test-only flag filtered by default; test payment paths with magic cards; assume users may find test data ("Webdriver Torso"). [CDep ch. 11; SEG ch. 14]
- **Never copy production data into staging, even anonymized.** [CDep ch. 11] → **security-audit**
- **Synthetic transactions mustn't ship goods or take payments;** health checks mustn't become "an internal denial of service attack". [BM ch. 9]
- **Watch production after every deploy;** "we should never consider our code deployment or production change to be done until it is operating as designed in the production environment". Don't push right before a meeting. [DOH ch. 16; CDep ch. 5]

## 12. Launch reviews, freezes and timing

- **Launch review lightweight, with a fast path:** "no new server executables and a traffic increase under 10%" got a near-trivial checklist; heavy processes get sidestepped. [SRE ch. 27] → `checklists/release-change-review.md`, `checklists/production-readiness.md`
- **Launch checklist themes:** architecture/dependencies, integration (DNS, LB, monitoring), capacity (launch spikes up to 15× estimates; N+2), failure modes, client behavior, documented processes, rollout plan with contingency per step; plus pager load, deterministic deploys, monitoring sufficient to restore. [SRE ch. 27; DOH ch. 16]
- **Gates get gamed:** a check for every past outage makes developers ship more "flag flips" and cherrypicks instead. [SRE ch. 1]
- **Deploy and flip flags in business hours** when the team can watch; plan rollouts so they don't finish on weekends without paid coverage. [CDep OTTO; SRW ch. 9; DOH Preface]
- **Freezes are context, not blankets:** show the business calendar and block named high-risk days (Adidas hype drops) or exhausted budgets with an automated go/no-go gate; TurboTax ran 165 experiments at peak because releases were safe. More manual testing and freezes backfire. [DOH ch. 14, 17, 18] → `slos-and-error-budgets.md` §5
- **Release trains:** late features catch the next train rather than cherry-picks; "One release responsibility is to protect the product from the developers." [SEG ch. 24]
- **Coordinate rather than authorize:** announce changes in chat to spot collisions; scheduling meetings sequence changes, they don't approve them. [DOH ch. 18]
- **Record who deployed what, when, where, and the output.** [DOH ch. 12] → `ci-cd-pipelines.md` §8

## 13. Disagreements and Apply lines

| Debate | Positions | Apply |
|---|---|---|
| Canary for everyone? | SRW/GOK: canary every prod release; CDep: optional for small orgs | Canary (or automated progressive delivery) when traffic gives statistically useful signal in minutes; otherwise rolling + flags + golden-signal alerts with fast rollback. |
| Rollback vs fix-forward | SRE/SRW: roll back first; DOH: fix-forward fine with fast pipelines | Roll back by default; fix forward only when rollback is unsafe (data migrated) or the fix ships faster than the rollback. |
| Staging | GOK: QA/E2E/Stage ladder; ClimatePartner/FDSD: no staging, test in prod | Keep one production-like pre-prod for infra and third-party mirrors; move feature verification to prod behind flags. |
| Downtime deploys | FDSD: acceptable for some migrations; CDep/BM: zero-downtime prerequisite | Zero downtime by default; scheduled downtime only for rare migrations with users warned and a tested rollback. |
| Change freezes | Traditional peak freezes; DOH/TurboTax: experiment at peak; Adidas: block named event days | No blanket freezes; automated gates for named high-risk events and spent budgets. |
| Release flag lifetime | CDep: remove in 1–2 weeks; SEG: flag-guard all changes | Every release flag gets a removal ticket at creation; ops kill switches can stay, documented. |
| Same toggle for release and experiment | CDep: reuse one toggle; ASDI: separate tools | Reuse is fine for small teams; use a real experimentation platform when experiments need statistics. |
| Blue-green for event processors | BEDM: never for output-producing stream processors | Rolling or full-stop for producers; blue-green for request/response and pure consumers. |
