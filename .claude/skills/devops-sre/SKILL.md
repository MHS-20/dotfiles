---
name: devops-sre
description: "Run and ship production services reliably: SLIs, SLOs and error budget policies; burn-rate alerting, on-call and runbooks; incident command, mitigation and blameless postmortems; toil and safe automation; capacity, load testing, chaos and DR drills; backups and restores; CI/CD pipelines (trunk-based development, build once, flaky tests, change approval and compliance); deployment safety (canary, blue-green, progressive delivery, feature flags, expand-contract schema changes, rollback); infrastructure as code, config validation and GitOps; observability (metrics, logs, traces, cardinality, log pipelines); DORA metrics and DevOps culture; internal platforms and Kubernetes operations (probes, resources, PDBs, multi-tenancy, upgrades). Use when designing, reviewing or debugging any of these, writing an SLO, alert, runbook, postmortem or rollout plan, or judging production readiness. Not for retries/idempotency, latency profiling, test design, pipeline security hardening or architecture choices."
---

# DevOps and SRE

The standard in one sentence: **decide how reliable a service must be with users' needs and an error budget, make every change small, automated, gradual and reversible, detect user pain with symptom-based alerts on SLOs, mitigate first and learn blamelessly, engineer away toil instead of scaling people, prove recovery by drilling it, keep everything that defines production in version control, and adopt only the minimum effective dose of process and platform for the team's stage.** [SRE ch. 1, 3–6; SRW ch. 2, 5; Acc ch. 2, 4, 7; DOH ch. 12; FDSD ch. 1]

Bar: a strict senior SRE or platform engineer at a top company. Every recommendation carries numbers (targets, windows, burn rates, rollout stages, soak times, capacity, budget cost) and names its failure mode (bad push, config push, cascading overload, silent data loss, alert fatigue, drift). No dogma: not every service needs 99.99%, Kubernetes, a service mesh, canary analysis or a separate SRE team; a three-person startup with twelve microservices is "paying a massive cost to solve problems they don’t have". [FDSD ch. 1; SRE ch. 3; CDep ch. 4; BM ch. 8]

## When this applies

- Setting or reviewing SLIs, SLOs, error budget policies; deciding whether to ship given reliability.
- Writing or reviewing alerts, on-call rotations, runbooks, ops reviews; pager overload.
- Running or reviewing an incident; writing or reviewing a postmortem.
- Designing or reviewing a CI/CD pipeline, branching strategy, deploy or rollout plan, feature-flag use, schema migration during a rollout, rollback plan.
- Infrastructure as code, config management, GitOps repo layout, drift.
- Observability: what to measure, metrics/labels design, logging standards, log pipelines, tracing, dashboards.
- Capacity planning, autoscaling, load tests, chaos/DR drills, backups and restores.
- Internal platforms, Kubernetes workload and cluster operations, choosing PaaS vs containers vs serverless.
- DORA metrics, change approval/CAB questions, DevOps adoption.
- *is this production ready?*, *how do we roll this out safely?*, *why does this keep paging?*

Not for: timeouts, retries, idempotency, circuit breakers, consistency (**distributed-systems**; this skill keeps rollout, overload as an ops requirement and probes); latency measurement, percentiles in depth, profiling (**performance**); test design and harnesses (**testing**; this skill keeps pipeline stages and flaky-test policy); pipeline hardening, secrets, signing, detection rules, SAST/DAST, pod security (**security-audit**); architecture characteristics, service boundaries, API versioning policy, ADRs (**design-decisions**); PR process (**code-review**); coaching and team leadership (**tech-lead-coach**, **work-coach**). Building AI/ML systems is out of scope.

## Core rules

1. **Set reliability targets from users, never 100%.** SLIs as good/total events measured close to users; targets below what dependencies and users can perceive; error budget = 1 − SLO, owned jointly by product, dev and ops. [SRE ch. 3–4; SRW ch. 2] → `references/slos-and-error-budgets.md`
2. **Let the error budget decide release pace.** Written, signed policy: within budget ship; budget for the trailing four weeks exhausted → halt all but P0 and security fixes; a single incident over 20% of budget gets a postmortem with a P0 action. [SRW ch. 2, App. B; SRE ch. 3] → `slos-and-error-budgets.md` §6–7
3. **Page only on urgent, actionable, user-visible symptoms.** Multiwindow multi-burn-rate SLO alerts (14.4× over 1 h / 6× over 6 h page; 1× over 3 days ticket), no `for:` on SLO alerts; causes go to dashboards or tickets; every alert has a runbook. [SRE ch. 6; SRW ch. 5, 8] → `references/alerting-and-on-call.md`
4. **Keep on-call humane and bounded.** ≤ 2 incidents per shift, ≤ 50% ops work (target ⅓), rotations of 8 single-site or 5–6 per site across two, compensated, with builders on the pager. [SRE ch. 5, 11; SRW ch. 8] → `alerting-and-on-call.md` §8–9
5. **In an incident, command first, mitigate before diagnosing.** Declare early; IC, ops, comms roles; live incident doc; roll back, drain or flag off as soon as you know where — "you only need to know the location of the root cause". [SRE ch. 13–14; SRW ch. 9] → `references/incident-response-and-postmortems.md`
6. **Learn blamelessly and close the loop.** Postmortem for every significant incident, systems not people, specific numbers, owned and prioritized action items, searchable archive. [SRE ch. 15; SRW ch. 10; DOH ch. 18–19] → `incident-response-and-postmortems.md` §9–12
7. **Engineer toil away; automate safely.** Measure toil; refuse, simplify, self-serve, then automate; idempotent automation with blast-radius caps, rate limits, halt on unknown state and a big red button. [SRE ch. 5, 7; SRW ch. 6, 10] → `references/toil-and-automation.md`
8. **Integrate continuously on trunk; build once, promote.** Merge daily, < 3 short-lived branches, self-testing build ≤ 10 min, red build stops the line, flaky tests quarantined, the same immutable artifact (semver + SHA, never `latest`) promoted everywhere. [Acc ch. 4; DOH ch. 10–11; BM ch. 7; SEG ch. 23] → `references/ci-cd-pipelines.md`
9. **Replace external approval with peer review plus an automated pipeline.** CABs are "negatively correlated with tempo and stability"; segregation of duties via recorded review and pipeline-only production changes. [Acc ch. 7; DOH ch. 23] → `ci-cd-pipelines.md` §8
10. **Make every change small, gradual and reversible.** ~70% of outages are changes: progressive rollouts with SLI gates (0.1% → 1% → 10% → 100%, or canary region first), config treated like code, deploy separated from release by flags, N/N+1 compatibility and expand–contract for schemas, roll back first. [SRE ch. 1, 17, App. B; SRW ch. 14, 16; CDep ch. 3, 10] → `references/deployment-strategies-and-release-safety.md`
11. **Everything that defines production lives in version control and is applied by automation.** Declarative IaC with reviewed plans, immutable infrastructure, config validated at commit, GitOps reconciliation with drift detection, no manual changes. [Acc ch. 4; DOH ch. 9; FDSD ch. 2, 5; GOK ch. 1–3; SRW ch. 14–15] → `references/infrastructure-as-code-and-gitops.md`
12. **Instrument for questions you'll need to answer.** Golden signals per service and dependency, histograms not averages, low-cardinality labels, structured logs with correlation IDs, black-box probes, change annotations, monitoring that outlives what it monitors. [SRE ch. 6, 10; SRW ch. 4; BM ch. 10; LiA] → `references/observability.md`
13. **Plan capacity with numbers and test the limits.** Forecast demand, N+2 per region, bounded autoscaling with an override, load tests to the breaking point, overload behavior as a requirement, chaos and DR drills on a schedule. [SRE ch. 18, 21–22, 27; SRW ch. 11–12; DOH ch. 19] → `references/capacity-and-load-testing.md`
14. **Design for recovery, not backups.** RPO/RTO per dataset, defense in depth (soft delete, backups, validators), 3-2-1, restores tested end to end and alerted on; replication is not recoverability. [SRE ch. 26; FDSD ch. 9] → `references/backups-and-disaster-recovery.md`
15. **Measure delivery with DORA, run platforms as products, adopt the minimum effective dose.** Lead time, deploy frequency, restore time, change fail rate — per team, never as a weapon; thinnest viable platform earned by usability; PaaS before Kubernetes; incremental adoption. [Acc ch. 2; DOH ch. 8; TT ch. 5; FDSD ch. 1] → `references/delivery-metrics-and-culture.md`, `references/platform-and-cluster-operations.md`

## Workflow

1. **Frame.** What's being decided or reviewed (SLO, alert, rollout, pipeline, incident, platform)? Who are the users, what's the current reliability and delivery data, what's the team's size and stage? Small, low-risk change → the relevant checklist only.
2. **Anchor on the SLO.** If none exists, propose one (`templates/slo-document.md`) before arguing about alerts, rollouts or freezes; most disputes resolve against the budget.
3. **Read the relevant reference(s)** from the table below; apply its rules with concrete numbers.
4. **Review with the checklist:** `checklists/production-readiness.md` (launches, onboarding), `checklists/release-change-review.md` (deploys, migrations, risky changes), `checklists/alert-review.md` (alerts), `checklists/postmortem-review.md` (postmortems).
5. **Produce the artifact** from a template when one fits (SLO doc, error budget policy, runbook, incident doc, postmortem, ops review); otherwise give a plan with stages, owners, numbers, abort criteria and rollback.
6. **Call out failure modes and trade-offs** using `references/common-mistakes.md` and the disagreements map; state when a practice is overkill for this team.
7. **Hand off** to the owning skill for anything outside scope (retry design, profiling, security hardening, architecture).

In a review, treat these as blockers: changes that can't be rolled back without a plan; global all-at-once pushes of binaries or config; schema changes shipped with the code that needs them; pages without a runbook or on causes alone; SLO alerts using `for:` durations; production changes outside version control; untested restores for data that can't be lost; single replicas for user-facing services; unbounded autoscaling; deploys from laptops or with personal credentials.

## Disagreements map (each has an Apply line)

| Debate | Where |
|---|---|
| First SLO from current numbers; window; planned maintenance; dependency-caused misses; loosening an SLO | `slos-and-error-budgets.md` §11 |
| Symptom vs leading-indicator and anomaly alerts; 4xx paging; rotation size; `for:`; runbook style; who carries the pager | `alerting-and-on-call.md` §10 |
| Single root cause; postmortem for every incident; SANS phases vs ICS roles; blame; weekend rollouts | `incident-response-and-postmortems.md` §13 |
| Toil cap; humans vs automation; automation vs expertise; custom operators | `toil-and-automation.md` §9 |
| Traffic replay; chaos in staging vs prod; preprod vs prod load tests; autoscaling by default; who needs chaos | `capacity-and-load-testing.md` §9 |
| PITR vs snapshots; GitOps as DR; multi-region by default | `backups-and-disaster-recovery.md` §9 |
| Release branches vs trunk; red-build policy; monorepo; manifests repo; E2E tests; pairing vs PRs | `ci-cd-pipelines.md` §10 |
| Canary for everyone; rollback vs fix-forward; staging vs testing in prod; freezes; flag lifetime | `deployment-strategies-and-release-safety.md` §13 |
| Helm vs Kustomize; env branches vs folders; config server vs env vars | `infrastructure-as-code-and-gitops.md` §10 |
| Three pillars; stdout logging; log-derived metrics; pull vs push; retention | `observability.md` §12 |
| CFR in the construct; productivity metrics; withdrawing SRE support; MTTR vs MTBF | `delivery-metrics-and-culture.md` §10 |
| Health-check depth; Kubernetes by default; one vs many clusters; mandate vs earn the platform | `platform-and-cluster-operations.md` §10 |
| Error budgets vs safety-critical systems: "When the stakes are high, a conservative approach to achieving high reliability is warranted." [SRE ch. 33] | Apply: use budgets where failure costs money or time; where lives are at risk, use conservative engineering and hard gates instead. |

## References

| File | Use it for |
|---|---|
| `references/slos-and-error-budgets.md` | SLIs, targets, windows, error budget policy, dependencies and SLAs, adoption |
| `references/alerting-and-on-call.md` | What pages, burn-rate alerts, thresholds, alert lifecycle, runbooks, rotations, pager load |
| `references/incident-response-and-postmortems.md` | Declaring, roles, mitigation order, comms, cascading failures, security incidents (process), postmortems, action items, blameless culture |
| `references/toil-and-automation.md` | Toil definition and budgets, what to automate, safe automation, self-service, overload recovery |
| `references/capacity-and-load-testing.md` | Forecasting, N+2, paper estimates, autoscaling, overload as a requirement, load tests, chaos/DiRT, batch scheduling |
| `references/backups-and-disaster-recovery.md` | RPO/RTO, defense in depth, backup tiers, restore testing, zones/regions, cold start, Kubernetes data |
| `references/ci-cd-pipelines.md` | CI, trunk, stages and gates, build once, speed, flaky tests, repos and dependencies, approval and compliance, CD vs continuous deployment |
| `references/deployment-strategies-and-release-safety.md` | Deploy vs release, strategy choice, canary design, flags, contracts, schema changes, rollback, config pushes, global/client rollouts, testing in prod, launch reviews |
| `references/infrastructure-as-code-and-gitops.md` | VCS for everything, IaC tools, drift, plan/apply/state, config design and validation, environments, GitOps, repo layout, secrets strategy |
| `references/observability.md` | What to measure, metrics design, logging, log pipelines, tracing, probes, dashboards, retention and cost, monitoring stack |
| `references/delivery-metrics-and-culture.md` | DORA metrics, measuring well, misuse, batch size and flow, change approval, culture, ownership and SRE engagement, adoption |
| `references/platform-and-cluster-operations.md` | Platform as product, where to run, workload hygiene, environments and tenancy, policy, cluster lifecycle, networking, DevEx, fire drills |
| `references/common-mistakes.md` | Review catalogue: mistake → failure → fix → reference |
| `checklists/production-readiness.md` | Launch or onboarding review, including §Data |
| `checklists/release-change-review.md` | Deploy plans, migrations, risky changes |
| `checklists/alert-review.md` | New, changed or fired alerts |
| `checklists/postmortem-review.md` | Before publishing a postmortem |
| `templates/slo-document.md` | SLO document |
| `templates/error-budget-policy.md` | Error budget policy |
| `templates/runbook.md` | Runbook entry per alert |
| `templates/incident-doc.md` | Live incident state document |
| `templates/postmortem.md` | Blameless postmortem |
| `templates/ops-review.md` | Weekly ops review agenda |
| `examples/worked-examples.md` | Burn-rate math, budget prioritization, canary sizing, staged rollout, zero-downtime rename, capacity math, pager overload, postmortem, platform choice |
| `sources.md` | Books, who read what, skipped items with owners, source issues |

## Related skills

- **distributed-systems**: timeouts, retries, idempotency, circuit breakers, load shedding mechanics, replication and failover (`references/resilience-patterns.md`, `references/replication.md`); this skill keeps rollout, overload as an operational requirement and probes.
- **performance**: latency measurement, percentiles and profiling (`references/measuring-and-percentiles.md`, `references/benchmarking-and-profiling.md`); this skill keeps golden signals and capacity planning.
- **security-audit**: CI/CD hardening, signing, secrets (`references/supply-chain-and-dependencies.md`, `references/secrets-and-cryptography.md`), Kubernetes security (`references/containers-and-kubernetes.md`), security logging (`references/data-privacy-and-logging.md`).
- **testing**: test design, pyramid, contract tests, fuzzing; this skill keeps pipeline stage placement and flaky-test policy.
- **design-decisions**: architecture characteristics, service boundaries, API evolution (`references/api-design.md`), team-aligned architecture (`references/team-and-architecture.md`), ADRs.
- **code-review**: PR process and review etiquette; this skill keeps review as a change-approval control.
- **open-source**: CI for open-source projects and release mechanics for maintainers.
- **work-coach** / **tech-lead-coach**: on-call stress and burnout as a personal issue, leading reliability culture change.
- **agentic-engineering**: coding agents in CI/headless runs and unattended agents (`references/orchestration-and-subagents.md` §6); this skill keeps CI/CD and deploy mechanics.
