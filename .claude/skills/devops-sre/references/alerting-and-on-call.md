# Alerting and on-call

What deserves a page, how to alert on SLOs (burn rates), alert hygiene and testing, runbooks, and how to run a sustainable rotation. Incident handling once paged → `incident-response-and-postmortems.md`. Detection rules for attacks → **security-audit**.

Format: **Rule** → *Why* → [source]. Quotes are verbatim from the book.

Contents: 1. What may page · 2. Symptoms vs causes · 3. SLO burn-rate alerting · 4. Thresholds, anomalies and other alert types · 5. Alert content, routing, storms · 6. Alert lifecycle and testing · 7. Runbooks · 8. Rotation design · 9. Pager load and its review · 10. Disagreements and Apply lines

## 1. What may page

- **Only three outputs exist: page (act now), ticket (act within days), log/dashboard (nobody reads it unless prompted).** Email alerts don't count. *Why:* email alerts are "the moral equivalent of piping them to /dev/null"; "If it’s important enough to bother a human, it should either require immediate action (i.e., page) or be treated as a bug". [SRE ch. 1, App. B; SRW ch. 5]
- **Page only if actionable, important AND urgent; automate the response first.** *Why:* "Every page should be actionable."; "If a page merely merits a robotic response, it shouldn’t be a page."; "For most problems, it’s OK to wait a few hours". [SRE ch. 6; FDSD ch. 10]
- **Ask the 3 a.m. question.** "Should this problem cause someone to be woken up at 3 a.m.?" Routine failures (a disk among thousands) become daytime work. [BM ch. 10]
- **Run every new or reviewed alert through the questions:** detects an otherwise undetected condition that is urgent, actionable and user-visible (or imminently: N+0, nearly full)? Will I ever ignore it as benign? Does it filter drained traffic and test deployments? Could the action be automated? Is someone else already paged for this? [SRE ch. 6] → `checklists/alert-review.md`
- **Never alert because "something seems a bit weird".** *Why:* frequent pages make people "second-guess, skim, or even ignore incoming alerts", including the real one. [SRE ch. 6]
- **Don't page on what the platform self-heals** (one pod crash, high CPU, a node lost). *Why:* a "that issue resolved itself" page should never have fired; high CPU alone "probably doesn’t merit an alert". [KBP ch. 3; FDSD ch. 10; SRE ch. 10]
- **Learn of failures from your systems, not your customers.** *Why:* proactive failure notification predicts delivery performance; "every user expects that we will notice (and fix) problems in our services before the user notices". [Acc ch. 13; DDS ch. 14]

## 2. Symptoms vs causes

- **Page on user-facing symptoms that threaten the SLO; use causes for debugging and tickets.** *Why:* "spend much more effort on catching symptoms than causes; when it comes to causes, only worry about very definite, very imminent causes." Evernote moved paging from InnoDB row-lock waits to API responsiveness. [SRE ch. 6, 11; SRW ch. 8; KBP ch. 3]
- **Black-box for paging, white-box for imminent problems and diagnosis.** *Why:* white-box alone misses requests that never arrive ("You can only alert on the failures that you expected"); black-box is useless for not-yet-happening failures. [SRE ch. 6, 10]
- **Alert on business/semantic health** (orders per hour, funnel completion, a request type disappearing) next to technical symptoms. *Why:* infra can look fine while the product is broken. [BM ch. 10; SWEG ch. 24; CDep ch. 4, 7; MP ch. 11]
- **Exceptions where causes may page:** saturation predicted to hit within hours (*disk will fill in 4 hours*), certificates or quotas about to expire, a runaway deletion rate (alert when the global rate exceeds ~10× its observed p95), data that should have arrived but didn't. [SRE ch. 6, 26; LiA App. D]
- **Don't alert per machine; aggregate and keep per-instance drill-down.** [SRE ch. 10; SRW ch. 4]

## 3. SLO burn-rate alerting

- **Alert on events that consume a significant fraction of the error budget; judge any alert by precision, recall, detection time and reset time.** [SRW ch. 5]
- **Burn rate = speed of budget consumption relative to the SLO** (burn 1 spends the budget exactly at window end). For a 99.9% / 30-day SLO: burn 1 → 30 days, 10 → 3 days, 1,000 → 43 min. Budget spent when the alert fires = burn rate × alert window / period. [SRW ch. 5]
- **Use multiwindow, multi-burn-rate alerts as the default** (30-day window):

  | Budget spent | Long window | Short window | Burn rate | Action |
  |---|---|---|---|---|
  | 2% | 1 h | 5 min | 14.4 | Page |
  | 5% | 6 h | 30 min | 6 | Page |
  | 10% | 3 days | 6 h | 1 | Ticket |

  The short window (≈1/12 of the long one) must also be burning, so the alert resets soon after recovery. *Why:* a single fast-burn alert misses a 35× burn that empties the budget in 20.5 h; long windows alone keep firing for a day after the fix. [SRW ch. 5]
  ```yaml
  # 99.9% SLO, page on 2%/1h with 5m confirmation
  expr: job:slo_errors_per_request:ratio_rate1h{job="api"} > (14.4*0.001)
    and job:slo_errors_per_request:ratio_rate5m{job="api"} > (14.4*0.001)
  labels: {severity: page}
  ```
- **Don't implement SLO alerts with `for:` durations.** *Why:* "a 100% outage alerts after one hour, the same detection time as a 0.2% outage" and burns 140% of the budget; a flapping SLI "may never alert". `for:` is fine for short noise filtering on non-SLO alerts. [SRW ch. 5]
- **One parameter set for all services; bucket request classes** (CRITICAL 99.99% / HIGH_FAST 99.9% 100 ms / HIGH_SLOW 99.9% 1 s / LOW 99% / NO_SLO). Per-service tuning only temporarily during an outage. *Why:* per-service knobs become unmaintainable. [SRW ch. 5]
- **Low-traffic services:** one failure in 10 req/h is a 1,000× burn and pages for nothing. Add synthetic traffic, combine services that share a failure domain, make clients retry, or lower the target/lengthen the window. [SRW ch. 5]
- **SLO alerts fire after users hurt; add a few operational (cause) signals that act before the SLO breaks,** routed as tickets unless imminent. [SRW ch. 13]

## 4. Thresholds, anomalies and other alert types

- **Static thresholds come from written SLOs** (p90 > 0.5 s; 5xx > 1%), then are tuned over the service's life; not every metric needs an alert. [DDS ch. 14; FDSD ch. 10]
- **Use relative or historical triggers for seasonal metrics** (+50% vs same time last week). Absolute thresholds suit unambiguous values (free disk = 0). [FDSD ch. 10; SWEG ch. 24]
- **Anomaly detection only with statistics that fit the data.** σ rules assume Gaussian data; ops data is usually skewed — they page at "2:37 AM, 4:13 AM, 5:17 AM" and still miss a 50% drop. Use smoothing, seasonal comparison or Kolmogorov–Smirnov tests; expect a noisy training period. See §10. [DOH ch. 15; SWEG ch. 24]
- **Turn single exceptional events into counter metrics and alert on the rate, not on log lines.** *Why:* keeps alert config in one place; "ten segfaults last week" vs "thousands of segfaults in the last hour". [SRW ch. 4; DOH ch. 14]
- **Monitor for things that should have happened but didn't** (cron not run, batch not finished, heartbeat missing) and for scrape/collection failure itself. [LiA App. D; SRE ch. 10, 24]
- **Minimum duration and minimum count for non-SLO rules:** at least two evaluation cycles (`for: 2m`) and e.g. errors > 1, so a missed scrape or a single error doesn't page; KBP suggests ≥ 5-minute windows on a ladder (5/10/30/60 min). [SRE ch. 10; KBP ch. 3; SDI2 ch. 5]
- **Alert when many servers enter degraded/load-shedding mode.** [SRE ch. 22]

## 5. Alert content, routing, storms

- **Every alert carries: what's broken (first line), impact/severity, owner, region/cluster, a link to its runbook and dashboards; readable in three seconds.** "If you can’t read it in three seconds, it’s not good enough." [SDO ch. 8; KBP ch. 3; SRE ch. 12; SRW ch. 8]
- **Route each page to exactly one owner through an escalation service with a rotation** (ack timeout → secondary → manager), never to individuals or mailing lists. *Why:* lists get filtered as noise and everyone assumes someone else has it. [SDO ch. 8; KBP ch. 3; SWEG ch. 24; SRE ch. 16]
- **Pages to on-call, subcritical to tickets, the rest to dashboards; dedupe, group and inhibit.** Aim for one alert per incident; suppress your error alerts while a dependency's alert fires, and make sure suppression ends. [SRE ch. 10–11; SRW ch. 4; SDI2 ch. 5]
- **Throttle and suppress storms** (one notification per alert type per 5 min while validating; burst filters in the pipeline). *Why:* floods hide the critical alert (Three Mile Island) and train people to unsubscribe. [BM ch. 10; SDO ch. 8; LiA ch. 10]
- **Keep paging config away from sensitive data;** alert channels and SLI feeds are attack surface. [HK ch. 10]

## 6. Alert lifecycle and testing

- **Review new alerts like code; every alert ships with a runbook entry; run it in non-paging test mode for about a week and estimate its pager cost before enabling.** "relaxing alert thresholds is rarely an appropriate response to being paged" when alerts are on SLO symptoms. [SRW ch. 8]
- **After every page, decide: fix the cause, automate the response, retune, or delete the alert.** "You will never get alerts right the first time, the second time, or really, ever". Rote pages are a red flag: "Unwillingness on the part of your team to automate such pages implies that the team lacks confidence that they can clean up their technical debt." [FDSD ch. 10; SRE ch. 6]
- **Root-cause every page; never close as "transient" or "unknown"** — add logging if unknown. Break-even: a 120-hour fix pays off after 30 pages at 4 hours each. [SRW ch. 8]
- **Test alerting at three levels:** metrics are exported, rules fire on synthetic series (`promtool test rules`), routing delivers to the right receiver. Break the app on purpose to test end to end. *Why:* "It’s very likely that your alerting rules will not fire for months or years after you configure them". [SRW ch. 4; FDSD ch. 10; HK ch. 9]
- **Silence generously but briefly** (a day, at most a week) with a tracking ticket; long silences mask outages. [SRW ch. 17]
- **Measure alert precision and recall:** on-call tags each alert real/noise; each incident review records whether an alert fired. [SWEG ch. 24; SRE ch. 16]

## 7. Runbooks

- **Write a runbook (playbook) entry for every alert:** what the alert means, impact, diagnosis with links, mitigations, escalation, past incidents. *Why:* playbooks give "roughly a 3x improvement in MTTR" over "winging it" and "reduce stress, the mean time to repair (MTTR), and the risk of human error." [SRE ch. 1; SRW ch. 8; SWEG ch. 24] → `templates/runbook.md`
- **If a runbook is a deterministic list of commands, automate it.** "Failure to implement automated failure recovery when possible is runbook abuse". [ASDI ch. 2; SRW ch. 8]
- **Use error codes linked to remediation steps** (a Known Error Database) so alerts and logs point at the fix. [LiA ch. 1, 10]
- **Update the runbook as part of every incident review and whenever a page reveals a gap.** [SWEG ch. 24; SRW ch. 8]

## 8. Rotation design

- **Response time follows the SLO:** ~5 min for user-facing/critical (laptop within reach), ~30 min for less time-sensitive, ticket for work hours. 99.99%/quarter allows ~13 minutes total. [SRE ch. 11; SRW ch. 8]
- **Size the rotation:** single-site 24/7 needs 8 (9 with a buffer); two sites need 5–6 each; never one person. With one-week shifts nobody should be on call more than once a month. [SRE ch. 11, App. B; SRW ch. 8; SWEG ch. 24; see §10]
- **Prefer follow-the-sun across two sites 6–8 hours apart; shifts ≤ 12 h when pages are daily.** *Why:* "Night shifts have detrimental effects on people’s health". [SRE ch. 11; SRW ch. 8, 20]
- **On-call week = no project work.** "If a project is too important to let slip by a week, that person shouldn’t be on-call." Quiet shifts go to alert and runbook cleanup. [SRE ch. 29; SRW ch. 8]
- **Builders share the pager** (devs, dev managers, architects). *Why:* "After devs have been woken up a few times at 3 a.m., they’ll start to write their code a bit differently". [DOH ch. 7, 16; FDSD ch. 10; SRE App. B]
- **Compensate out-of-hours on-call (time off or pay), with a cap.** [SRE ch. 11; SRW ch. 8; SWEG ch. 24]
- **Onboard with a checklist, shadow, then reverse shadow** (3–9 months; roll back a bad push, drain a cluster, add capacity, rate-limit traffic). Wheel of Misfortune keeps skills fresh. [SRE ch. 28; SRW ch. 8]
- **Handoffs:** read the previous handoff, minimize user impact first, then fully address; write a handoff at the end. Automate scheduling but never rewrite an existing schedule; allow documented swaps. [SRW ch. 8; SRE ch. 16]
- **Underload is a risk:** each engineer on call at least once or twice a quarter; drills if pages are rare. [SRE ch. 11; SRW ch. 1]
- **Give the pager back** (route pages to the dev team) when a service can't be run within load limits. [SRE ch. 11; DOH ch. 16; SRW ch. 20]

## 9. Pager load and its review

- **Budget: at most 2 incidents per 12-hour shift (an incident = one problem, however many alerts); median 0.** *Why:* each incident needs ~6 hours of remediation and follow-up. Track a 21-day trailing average and alert the TL above a threshold. [SRE ch. 1, 11; SRW ch. 8]
- **Hold a weekly ops review** of paging events ("should that alert have paged in the way it did, and should it have paged at all?"), non-paging events, silences, upcoming changes and SLO status. → `templates/ops-review.md` [SRE ch. 31, App. F]
- **Report pager load to management quarterly** (incidents per shift, actionable ratio, top noisy components). [SRE ch. 6, 16]
- **Overload signals:** > 2 pages per shift, tickets > 10 per person, follow-up spilling into rest days, noisy newly onboarded services. Fix: audit non-user-facing alerts, silence-with-ticket, hand a service back, management-approved load-reduction project. Perceived overload is real overload. [SRW ch. 8, 17]
- **Watch burnout drivers:** too-frequent shifts, non-actionable alerts, woken more than once a week, project work expected on call. "People don’t only quit managers, they also quit terrible oncall rotations." Personal side → **work-coach** `habits-and-energy.md`. [SWEG ch. 24; Acc ch. 9]

## 10. Disagreements and Apply lines

| Debate | Positions | Apply |
|---|---|---|
| Symptom vs leading-indicator alerts | SRE/SRW: page on symptoms and burn rate; DOH ch. 15: derive alerts from precursors seen in past incidents | Page on SLO burn; route precursor signals from postmortems as tickets unless they predict imminent breach. |
| Anomaly detection | SRE: avoid "magic"; BM: dubious; DDS: critical at scale; SWEG: anomaly for most metrics + static for drop-to-zero | Start static and SLO-based; add anomaly detection for many seasonal business metrics only with a tuning period and a non-paging trial. |
| 4xx paging | ASDI: high-urgency on 4xx/5xx; SRE/SRW: SLO on 5xx | Count 4xx only where they signal server fault (auth outage → 403s); otherwise ticket on a 4xx spike. |
| Rotation size | SRE: 8 single-site, 6 per site; SRW: 5 per site +1 buffer; SWEG: ≥5, 6 with buffer, 10–12 with secondary | Use SRE/SRW for 24/7 with secondary; SWEG's 6 works for business-hours-heavy, low-page services. |
| `for:` durations | SRE ch. 10 uses `for: 2m`; SRW: never for SLO alerts | `for:` on non-SLO rules to absorb scrape gaps; multiwindow burn rates for SLOs. |
| Playbook style | step-by-step vs general — "a contentious topic" (SRW) | Step-by-step for mitigation commands, general guidance for diagnosis; automate anything fully deterministic. |
| Who carries the pager | DOH/FDSD: devs on call; SRE: SRE team with dev overflow | Builders on call by default; a separate SRE rotation only with explicit load caps and handback rights. |
