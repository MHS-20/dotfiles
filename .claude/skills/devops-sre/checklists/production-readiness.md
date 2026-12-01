# Production readiness review

Use before a launch, before SRE/ops takes on a service, or when auditing a service that keeps paging. Based on SRE ch. 27, 32 and App. E (launch coordination checklist), DOH ch. 16 (launch guidance), SRW ch. 13 (pipeline maturity), SRW ch. 18, LiA ch. 8, KBP. Scale it to the service: a fast path applies to changes with "no new server executables and a traffic increase under 10%" (SRE ch. 27). Every item should trace to a real past failure; prune the list once or twice a year.

Mark each item: ✅ done · ⚠️ gap with owner and date · ➖ not applicable (say why).

## Architecture and dependencies

- [ ] Request flow diagram: frontends, backends, data stores, third parties, batch vs user-facing paths. User requests don't depend on batch-designed systems.
- [ ] Every dependency listed with its SLO; your SLO is achievable given them (composite availability).
- [ ] Behavior when each dependency is slow or down, at startup and at runtime: timeouts, retries with backoff and jitter, degradation, load shedding. → **distributed-systems**
- [ ] No circular dependencies; the service can cold start. Base services have very few dependencies.
- [ ] No hardcoded IPs or hostnames.

## SLOs and monitoring

- [ ] SLO document and signed error budget policy (`templates/slo-document.md`, `templates/error-budget-policy.md`).
- [ ] SLIs measured close to users; black-box probe from outside.
- [ ] Dashboards cover the SLO metrics and golden signals; deploys and config changes annotated.
- [ ] Burn-rate alerts route to an on-call; every alert has a runbook entry. "Are all user-visible request failures well instrumented and monitored, with suitable alerting configured?"
- [ ] Structured logs with correlation IDs centrally searchable; tracing where calls fan out.
- [ ] Expected pager load is supportable (≤ 2 incidents per shift).
- [ ] Monitoring the monitoring; alerts don't depend on the system being monitored.

## Capacity and performance

- [ ] Demand forecast (launch, 6 months, 10× growth) and load test results with the breaking point known.
- [ ] N+2 capacity per region; launch spikes up to 15× estimates considered; one region at a time if unsure.
- [ ] Autoscaling bounded (min/max), with a manual override; quota available to reach max.
- [ ] Overload behavior tested: sheds load, recovers without manual restarts; caches warm-up plan.
- [ ] Batch and cron jobs jittered; no "midnight" herds.

## Change management

- [ ] All code and config in version control; built once and promoted; deploys from a pipeline, not laptops.
- [ ] Progressive rollout with automatic halt/rollback on SLI regression; "Do updates to the service impact an unreasonably large percentage of the system at once?"
- [ ] Rollback tested; schema changes backward compatible (expand–contract).
- [ ] Feature flags/kill switches for risky features; owners for flag removal.
- [ ] Config changes validated at commit and rolled out gradually.

## Failure modes and resilience

- [ ] Replicas spread across zones; no single points of failure (including people and manual steps).
- [ ] Graceful shutdown and readiness/liveness probes correct (shallow liveness).
- [ ] Failover and DR tested (drill date: ___); region drain time measured.
- [ ] Chaos or game-day results reviewed.

## Data

- [ ] RPO and RTO per dataset stated.
- [ ] Backups automated, encrypted, off-site (3-2-1); retention covers detection time.
- [ ] Restores tested end to end on a schedule and alert when restore tests stop succeeding; restore wall time known.
- [ ] Soft delete / lazy deletion for user data; out-of-band validators for invariants that would devastate users.
- [ ] Old backups restorable after schema changes.
- [ ] PersistentVolumes backed up; reclaim policy `Retain` where data can't be lost.

## Security and compliance (pointers)

- [ ] Secrets in a secret store, short-lived pipeline credentials, least-privilege deploy identity. → **security-audit**
- [ ] Compliance scope known (PII, payment data, regulated revenue).

## Operations

- [ ] On-call rotation staffed (single-site 24/7: 8; two sites: 5–6 each; never one person), trained (shadowing, Wheel of Misfortune).
- [ ] Runbooks for every alert; incident process known; escalation contacts current.
- [ ] Manual processes documented, then automated; "Automate the process for building and releasing".
- [ ] Toil estimated; owners agree who handles tickets.
- [ ] Team can deploy in business hours with negligible downtime.

## Launch plan

- [ ] Launch steps with owners and a contingency per step; schedule avoids hard deadlines, external events, Mondays/Fridays where possible.
- [ ] Rollout stages, success criteria and abort criteria written down.
- [ ] External parties notified (partners, third parties you could overrun).

## Outcome

| Gap | Severity (blocker / before GA / later) | Owner | Due |
|---|---|---|---|
