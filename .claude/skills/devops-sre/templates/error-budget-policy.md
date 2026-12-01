# Error budget policy: <service>

Based on SRW ch. 2 and App. B (example policy), SRE ch. 3 and App. B. Rules → `references/slos-and-error-budgets.md` §6–7. A policy only works if product, development and SRE/ops all sign it; disagreement means the SLO isn't fit yet.

| Field | Value |
|---|---|
| Authors / reviewers / approvers | product: · dev: · SRE/ops: |
| Approved on / next review | |
| SLO document | link |

## Goals

- Protect users from repeated SLO misses.
- Give a clear, pre-agreed incentive to balance reliability with features.

Non-goal: punishing teams for misses. The policy is a decision rule agreed in calm times.

## While within budget

Releases (including data and config changes) proceed under the normal release policy. Spend budget deliberately: faster rollouts, experiments, planned risky migrations.

## When the budget for the trailing four weeks is exhausted

Halt all changes and releases other than P0 issues or security fixes until the service is back within SLO. Exceptions need approval from `<named role>`.

The development team gives top priority to reliability bugs and postmortem action items from the past four weeks. Choose and state which applies:

- [ ] Freeze: no feature releases until back within SLO.
- [ ] Reliability focus: the team works only on reliability until within SLO, with leadership backing to push back on feature requests.
- [ ] Slowdown: releases continue at reduced rate or with longer canaries.

## When budget was burned by something outside the team

Features may continue if the miss came from a company-wide network problem, another team's service that has itself frozen, out-of-scope traffic (load tests, pen testers) or miscategorized errors with no user impact. The team must work on reliability if the cause was its own code or procedure, a postmortem shows a hard dependency to soften, or miscategorized errors hid a real miss.

## Single-incident rule

An incident that consumes more than 20% of the four-week budget gets a postmortem with at least one P0 action item. Recurring outage classes that exceed 20% of a quarter's budget become planning priorities.

## Escalation

If parties disagree on the calculation or on whether the agreed actions apply: escalate to `<role>` (e.g., the CTO) within `<n>` working days.

## Review

Revisit this policy when the SLO changes, after any freeze, and at least yearly.
