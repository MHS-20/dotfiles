# SLO document: <service>

Based on SRW ch. 2 and App. A (the example SLO document), SRE ch. 4. Rules → `references/slos-and-error-budgets.md`. Pair with `templates/error-budget-policy.md`.

| Field | Value |
|---|---|
| Authors | |
| Reviewers | |
| Approvers (product, dev, SRE/ops) | |
| Approved on | |
| Next review | monthly while new, then quarterly |
| Status of numbers | experimental / observational / committed. "Even if the SLOs are totally ad hoc, this fact should be documented" (SRW ch. 2) |

## 1. Service overview

What the service does, who its users are (people, other services, batch consumers), and the user journeys that matter. Name the critical user journeys, not components.

## 2. SLIs

One row per SLI. Specification = what users care about; implementation = how you measure it and what it misses.

| SLI | Type | Specification | Implementation (source, query) | Known blind spots |
|---|---|---|---|---|
| Availability | ratio of good events | proportion of `<requests>` served without a 5xx | LB logs: `sum(rate(http_requests_total{status!~"5.."}[28d])) / sum(rate(http_requests_total[28d]))` | misses requests that never reach the LB |
| Latency | threshold | proportion of `<requests>` faster than `<X> ms` | histogram bucket at `le="<X>"` / total | |
| Freshness / correctness / durability | as applicable | | | |

Exclusions (e.g., load tests, health checks, requests from known abusive clients) and why.

## 3. Objectives

| SLI | Target | Window | Error budget |
|---|---|---|---|
| Availability | 99.9% | 28-day rolling | 0.1% of requests (≈ 40 min of full outage) |
| Latency | 90% < 100 ms; 99% < 400 ms | 28-day rolling | 10% / 1% |

Rationale for each target: user expectations, what dependencies allow (composite availability), historical performance, cost of the next nine. No 100%.

## 4. Error budget

How consumption is calculated and where it's shown (dashboard link). Which incidents count, how planned maintenance counts, how dependency outages count.

## 5. Alerting

Burn-rate alerts derived from this SLO (`references/alerting-and-on-call.md` §3): page at 14.4× over 1 h (5 min short window) and 6× over 6 h (30 min); ticket at 1× over 3 days (6 h).

## 6. Change log

| Date | Change | Why |
|---|---|---|
