# Postmortem: <title>

Blameless. Based on SRE ch. 15 and App. D (example postmortem), SRW ch. 10 (good vs bad postmortem). Rules → `references/incident-response-and-postmortems.md` §9–11. Review with `checklists/postmortem-review.md`. Name systems and decisions, not culprits; include specific numbers.

| Field | Value |
|---|---|
| Incident date/time (with time zone) | |
| Owners (postmortem owner; contacts per area) | |
| Status | draft / in review / final |
| Shared with | all engineering |
| Published | |
| Incident doc | link |

## Executive summary

Impact and root cause in three to five sentences.

## Problem summary

| Item | Value |
|---|---|
| Duration (main outage / residual) | |
| Products affected | |
| % of users or requests affected | |
| User impact (numbers) | e.g., 1.21B queries failed |
| Revenue impact (with error bars) | |
| Error budget consumed | e.g., 35% of the 28-day budget |
| Detection | how and how fast (alert, customer report) |
| Resolution | what ended it |

## Background

What a reader outside the team needs to understand the system.

## Impact

Users, revenue, other teams (including their pager load), data.

## Root causes and trigger

The technical mechanism, why the condition was latent, and what triggered it. Go past the first *why*; incidents can have several root causes, and each needs repair. Avoid *human error* as a cause — ask why the system let the action do harm.

## Timeline (UTC)

From the incident doc: detection, escalations, decisions, mitigations, recovery.

## Lessons learned

**Went well:**

**Went poorly** (split outage vs recovery):

**Where we got lucky** (near misses to treat as real):

## Action items

Prefer systemic fixes (automation, guardrails, tests) over one-off monitoring; beware "knee-jerk" items too costly to finish.

| Action | Type (prevent / mitigate / detect / repair / investigate) | Priority (P0–P2) | Owner | Tracking bug | Status |
|---|---|---|---|---|---|

## Glossary / appendix

Graphs, logs, Q&A from the review.
