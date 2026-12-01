# Incident: <short title> — <date>

Live incident state document, owned by the Incident Commander. Based on SRE ch. 14 and App. C, SRW ch. 9. Rules → `references/incident-response-and-postmortems.md` §4–5. Host it somewhere that doesn't depend on the system that's broken. Newest and most important information at the top.

## Status (update every <15/30> minutes)

| Field | Value |
|---|---|
| Status | investigating / mitigating / monitoring / resolved |
| Severity | |
| Started (UTC) / detected / declared | |
| User impact now | who, what, how many |
| Error budget burned so far | |
| Next update at (UTC) | |

## Roles

| Role | Person | Since (UTC) |
|---|---|---|
| Incident Commander | | |
| Ops lead (only person changing production) | | |
| Communications lead | | |
| Planning lead / scribe | | |

Hand-offs are explicit ("You’re now the incident commander, okay?") and logged below.

## Summary

Two or three sentences a newcomer can read in 30 seconds.

## Working theories

| Theory | Evidence | Owner | Status |
|---|---|---|---|

Eliminated causes (keep them; they save the next responder time):

## Mitigations tried

| Time (UTC) | Action | By | Result |
|---|---|---|---|

## Exit criteria

e.g., fix deployed and SLIs within SLO for 30 minutes; no customer reports for 30 minutes.

## Temporary changes to revert later

Drains, silenced alerts, raised quotas, disabled flags — with owner.

## TODO

## Communications log

| Time (UTC) | Audience | Channel | Message link |
|---|---|---|---|

## Timeline (UTC)

Append-only, terse: `14:02 alert X fired`, `14:05 IC declared`, `14:11 rolled back v1.4.2 → v1.4.1`.
