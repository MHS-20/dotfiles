# Worked examples

Concrete numbers to reuse when answering. Each example names its source; arithmetic not in the book is marked "derived".

Contents: 1. Error budget and burn-rate alerts · 2. Prioritizing by budget cost · 3. Sizing a canary · 4. Staged global rollout · 5. Renaming a column with zero downtime · 6. Capacity on paper · 7. Pager overload · 8. Postmortem in brief · 9. Runaway deletion · 10. Choosing a platform for a small team

## 1. Error budget and burn-rate alerts

SLO 99.9% over 30 days. Budget = 0.1% of requests ≈ 43.2 minutes of full outage per month. [SRE App. A]

| Alert | Burn rate | Long / short window | Budget spent when it fires | Action |
|---|---|---|---|---|
| Fast | 14.4 | 1 h / 5 min | 14.4 × 1 h / 720 h = 2% | page |
| Medium | 6 | 6 h / 30 min | 6 × 6 h / 720 h = 5% | page |
| Slow | 1 | 3 d / 6 h | 1 × 72 h / 720 h = 10% | ticket |

[SRW ch. 5]

```yaml
- alert: ApiErrorBudgetFastBurn
  expr: |
    job:slo_errors_per_request:ratio_rate1h{job="api"} > (14.4 * 0.001)
    and
    job:slo_errors_per_request:ratio_rate5m{job="api"} > (14.4 * 0.001)
  labels: {severity: page}
```

Why not `ratio_rate1m > 0.001` with `for: 1h`: a 100% outage then pages after an hour, having burned 140% of the monthly budget. [SRW ch. 5]

Extremes: at 90% a full outage burns only 1.4% of budget per hour, so the 2%/1 h page could never fire; at 99.999% monthly a full outage empties the budget in 26 seconds — only design (e.g., 1% staged rollouts, which stretch that to 43 minutes) can defend it. [SRW ch. 5]

## 2. Prioritizing by budget cost

Four-week budget ≈ 109,897 failed requests. [SRW ch. 2]

| Event | Errors | Budget | Expected frequency |
|---|---|---|---|
| Bad API release, 4 h of NPEs | 14,066 | 13% | 2–3 per year |
| Database server failure, 20 h restore | ~72,000 | 65% | 1 in 5 years |

Annualized, "bad pushes cost twice as much error budget as database failures" → invest in release safety (canaries, rollback) before database redundancy. [SRW ch. 2]

## 3. Sizing a canary

Canary at 5% of traffic with a 20% error rate adds 1% errors overall. [SRW ch. 16] Against a 99.9% SLO that's a burn rate of 10: one hour costs 10 × 1 h / 720 h ≈ 1.4% of the monthly budget (derived). A canary sized so its worst case stays within (actual availability − SLO) can run continuously. [SRW ch. 16]

Pick duration from release cadence (a daily release can't use a week-long canary), run one canary at a time, include peak load, and compare against a concurrent control on ≤ ~12 SLI-based metrics. [SRW ch. 16]

## 4. Staged global rollout

Rule of thumb: 0.1% of traffic → ×10 every 24 h, varying geography: day 2 1%, day 3 10%, day 4 100%. [SRE ch. 17]

Region plan [KBP ch. 7]:

1. Canary region with internal and dogfood traffic; soak a few days.
2. Low-traffic region, then a high-traffic one.
3. One region per new input profile (e.g., heavy mobile, non-Latin input).
4. Remaining regions in parallel.

Between steps wait time-to-smoke ≈ 2× the historical time problems took to appear (1 h average → 2 h). [KBP ch. 7] Gate each step on SLIs; roll back first, diagnose later. [SRW ch. 3; SRE App. B]

## 5. Renaming a column with zero downtime

Rename `customers.name` → `customers.full_name` while v1 and v2 run side by side (double-write recipe, five deploys). [CDep ch. 10]

1. Add `full_name` nullable; drop NOT NULL on `name`.
2. Deploy code that writes both columns and tolerates NULLs.
3. Backfill: `UPDATE customers SET full_name = name WHERE full_name IS NULL;` then `ALTER ... SET NOT NULL` on `full_name`.
4. Deploy code that reads and writes `full_name` only.
5. Drop `name`.

Each step deploys alone and can be rolled back; never ship the rename with the code that needs it. Double-read alternative: write new only, read `COALESCE(full_name, name)`. [CDep ch. 9–10]

## 6. Capacity on paper

5×10⁵ queries/s × 8.64×10⁴ s/day × 2 KB ≈ 86 TB/day of logs. At 200 IOPS per disk, one write per entry needs 2,500 disks — IOPS, not bytes, forces sharding. Cross-datacenter consensus at ~25 ms per operation allows 40 sequential ops/s per process, so 10⁴ ops/s needs ≥ 250 processes per DC. [SRW ch. 12]

Redundancy: if three deployments serve peak, run four or five (N+2). [SRE ch. 27]

## 7. Pager overload

Budget 2 incidents per 12-hour shift; actual 5; a third of shifts over budget. Response: management-approved project to cut pager load — demote non-user-facing alerts to tickets, root-cause every page, silence with a ticket and deadline, hand a service back if needed. [SRW ch. 8, 17]

Break-even for a fix: 3 working weeks (120 h) of work vs 4 h per page → worth it if it prevents 30+ pages (derived from SRW ch. 8's framing).

## 8. Postmortem in brief

Shakespeare search, 66 minutes, ~1.21 billion queries lost: an 88× traffic spike hit a latent file-descriptor leak; cascading failure across clusters. Mitigation: a sacrificial cluster plus 10× capacity, traffic ramped 1% → 10% → 30% → 50% → 100%. Lessons included "where we got lucky", and the timeline shows a whiteboard capacity estimate that was off by an order of magnitude. Action: production freeze until the budget recovered "or seek exception". [SRE App. D]

## 9. Runaway deletion

Google Music (2012): a refactored privacy-deletion pipeline removed ~600,000 audio references for 21,000 users and went unnoticed for over a month; recovery needed 5,475 programmatic restore jobs and a 5,337-tape recall. Rule that would have caught it: alert when global deletion rate exceeds ~10× its p95. [SRE ch. 26]

## 10. Choosing a platform for a small team

Three engineers, one product, modest traffic. Answer: a managed PaaS or managed container service, a managed database with automated backups, one CI/CD pipeline deploying on merge, structured logs to a hosted service, one SLO with burn-rate alerts. Not Kubernetes, a mesh and twelve microservices — "paying a massive cost to solve problems they don’t have". Revisit when several teams need a shared substrate. [FDSD ch. 1; BM ch. 8]
