# Weekly ops review: <team> — <date>

Based on SRE App. F (example production meeting minutes) and ch. 31, SRE ch. 6, 16, SRW ch. 8, 17. Rules → `references/alerting-and-on-call.md` §9. 30–60 minutes; the outgoing on-call presents.

## Announcements

## Prior action items

| Item | Owner | Status |
|---|---|---|

## SLOs and budget

| SLI | Target | Actual (trailing 28/30 days) | Budget left | Trend |
|---|---|---|---|---|
| p99 latency | < 100 ms | 88 ms | | |
| Availability | 99.99% | 99.995% | 50% | |

Any policy actions triggered? (`templates/error-budget-policy.md`)

## Outages and incidents

Each with postmortem link and status.

## Paging events

For each page: "should that alert have paged in the way it did, and should it have paged at all?"

| Alert | Times | Actionable? | Decision (keep / retune / demote to ticket / delete / automate) | Bug |
|---|---|---|---|---|

Pager load: incidents per shift (target ≤ 2, median 0), actionable ratio, follow-up hours spilling past the shift.

## Non-paging events and tickets

Ticket volume, oldest open ticket, toil hours this week.

## Monitoring changes and silences

New alerts (reviewed like code, with runbook entries), silences and their expiry.

## Planned production changes

Upcoming risky changes, migrations, events (business calendar), DR tests.

## Resources

Utilization vs plan (CPU, RAM, disk, quota); growth vs forecast.

## Discussion

## New action items

| Item | Owner | Due |
|---|---|---|
