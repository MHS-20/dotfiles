# Runbook entry: <AlertName>

One entry per alert, linked from the alert itself. Based on SRE ch. 1, 12, 28; SRW ch. 8; ASDI ch. 2; KBP ch. 7; FDSD ch. 11. Rules → `references/alerting-and-on-call.md` §7. If every step below is a fixed command, automate it instead: "Failure to implement automated failure recovery when possible is runbook abuse" (ASDI ch. 2).

| Field | Value |
|---|---|
| Alert | `<AlertName>` (page / ticket) |
| Owner team | |
| Last reviewed / last fired | |
| SLO affected | link |

## What it means

One paragraph: the condition, why it matters to users, and how much error budget it burns at the threshold (e.g., *14.4× burn: 2% of the 28-day budget per hour*).

## Impact

Who is affected and how (all users, a region, writes only). What users see.

## Triage (first 5 minutes)

1. Open the dashboard: `<link>` (SLIs by region, version, endpoint).
2. Check recent changes: deploys, config pushes, flag flips — `<change log link>`. *What touched it last?* (SRE ch. 12)
3. Black-box vs white-box: is the prober failing too? Is it one region/zone/backend?
4. Is another team paged for the same cause? `<link>`

## Mitigations (in order; each with expected result)

| Step | Command / action | Expected result | Safe to repeat? |
|---|---|---|---|
| Disable the feature flag | `<flag tool> set <flag> off` | error rate back to baseline within 2 min | yes |
| Drain the bad region/zone | `<command>` | traffic shifts; other regions < 70% CPU | yes |
| Roll back | `<rollout undo / git revert PR>` | previous version healthy, SLI recovers | yes |
| Add capacity | `<scale command>` | | yes |

Roll back first, diagnose later. Don't restart non-checkpointed batch jobs blindly.

## Diagnosis

Queries, log searches (prebuilt links), known causes and how to recognize each. Error codes → Known Error Database entry.

## Escalation

Who to page next and when (time box, e.g., 30 min without progress). Vendor/cloud support contacts.

## History

Past incidents for this alert (postmortem links) and what changed afterwards.
