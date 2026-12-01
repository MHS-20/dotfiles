# Incident response and postmortems

Declaring and running incidents, mitigation-first, roles and communication, security incidents (process only), and blameless postmortems with tracked action items. Paging and rotations → `alerting-and-on-call.md`. Personal ownership and the individual write-up → **work-coach** `mistakes-and-incidents.md`. Personal debugging method → **work-coach** `debugging-process.md`. Forensics and detection depth → **security-audit**.

Format: **Rule** → *Why* → [source]. Quotes are verbatim from the book.

Contents: 1. Before the incident · 2. Declaring and severity · 3. Order of work: mitigate first · 4. Roles and command · 5. Communication and records · 6. Generic mitigations and playbooks · 7. Cascading failures and data corruption · 8. Security incidents · 9. Postmortems: when and how · 10. Action items · 11. Blameless culture · 12. Learning at scale · 13. Disagreements and Apply lines

## 1. Before the incident

- **Write the incident-response plan down:** team and escalation paths (security incidents → security team), response-time SLOs, communication channels picked in advance, one notes location, prepared contact lists, two or three public-statement templates. *Why:* unprepared responders panic and "start blaming each other, focusing more on protecting their own integrity than mitigating the incident"; SOC 2 requires a plan. [FDSD ch. 10; SRW ch. 9; SDO ch. 10]
- **Build generic mitigations before you need them:** rollback, drain a region/cluster, disable a feature flag, block or rate-limit traffic, add capacity. "The right time to create general-purpose mitigation tools is before an incident occurs". [SRW ch. 9; CDep Maze; KBP ch. 7]
- **Drill:** Wheel of Misfortune (game master, primary and secondary, 30–60 min), DiRT, fictional four-hour incidents, treating minor issues as major for practice; write a report after each drill. Test communications and business processes too (DiRT found nobody knew emergency purchasing). [SRE ch. 28; SRW ch. 9; SDO ch. 10; DOH ch. 19] → `capacity-and-load-testing.md` §7
- **Keep tooling that survives the outage:** out-of-band chat/bridge, CLI fallbacks, monitoring not hosted on the failing stack, incident doc not on the system you're fixing. *Why:* during a fleet-wide crash loop, troubleshooting tools depended on the crashing services; CSG responders worked blind for 13 hours. [SRE ch. 13–14; DOH ch. 19]
- **Make ownership findable:** resources tagged by team/app, accounts and projects grouped, so you can find and escalate to the owner of a cluster or namespace in minutes. [HK ch. 10; SDO ch. 10]
- **Log every deploy and config change at every layer** and overlay them on dashboards: the first question is what changed. *Why:* ~70% of outages follow changes; "80% of MTTR is spent determining what changed". [SRE ch. 1, 12; DOH ch. 14; GOK ch. 8]

## 2. Declaring and severity

- **Declare early and often; it's cheaper to close a false alarm than to start structure hours late.** Declare if: a second team is needed, customers see it, or it's unsolved after an hour of focused analysis. [SRE ch. 14; SRW ch. 9]
- **Define severities with SLI-based criteria in advance** (e.g., SEV-1 = broad user impact or data exposure → IC paged, scribe, comms lead, full postmortem; SEV-2/3 → abbreviated). [SRW ch. 8; SWEG ch. 24]
- **Size impact in error-budget terms** ("this outage consumed 30% of my quarterly error budget") to prioritize follow-up. [SRW ch. 2] → `slos-and-error-budgets.md` §7
- **Privacy or integrity failures can justify taking the service down entirely.** *Why:* showing one user's contacts to another destroys more trust than an outage. [SRE ch. 3]

## 3. Order of work: mitigate first

- **Assess → mitigate → root-cause → fix and write up.** "1. Assess the impact of the incident. 2. Mitigate the impact. 3. Perform a root-cause analysis of the incident. 4. After the incident is over, fix what caused the incident and write a postmortem." [SRW ch. 9; SWEG ch. 24]
- **Stop the bleeding before diagnosing; you only need the location of the cause, not its mechanism.** "Stopping the bleeding should be your first priority"; "customers do not care whether or not you fully understand what caused an outage." Rolling back at 9:56 would have ended an outage by 10:00 instead of 12:11. [SRE ch. 12; SRW ch. 9]
- **Roll back first, diagnose later; roll back, fix, roll forward.** "it is better to “roll back, fix, and roll forward” rather than “roll forward, fix, and roll forward again.”" Toggle-off is the least risky; fix-forward only with fast, tested deploys and good telemetry. A rollback is not enough if data was corrupted. [SRW ch. 8; DOH ch. 16; SRE App. B]
- **Preserve evidence while mitigating:** logs, versions, host state, memory of compromised hosts. *Why:* quick-and-dirty resets destroy the insight needed for preventive fixes. [SRE ch. 12, 14; LiA App. D; SDO ch. 10]
- **Freeze when continuing makes it worse:** suspected unrecoverable corruption → stop writes; destructive automation running → disable all team automation; a rollout mid-incident → pause it until the root cause is known. [SRE ch. 12–13; SRW ch. 9]
- **No major changes during an incident except rolling back the suspect change;** announce risky infra changes to the team before making them and verify right after. [SRW ch. 13; SDO ch. 10; SRE ch. 14]
- **Verify each mitigation actually helped** (some make things worse) and keep changes "in a systematic and documented fashion" so you can return to the pre-test state. [SWEG ch. 24; SRE ch. 12]
- **Under urgency, slow down for risky actions:** pair, speak out loud, double-check ("please merge this PR quickly" is a social-engineering lever). [HK ch. 10]

## 4. Roles and command

- **Use Incident Command roles: Incident Commander (holds state, decides, holds every role not delegated), Ops lead (the only one changing the system), Communications lead (periodic updates), Planning (bugs, handoffs, tracking divergence from normal for later revert), scribe.** *Why:* unmanaged incidents fail through tunnel vision on the technical problem, poor communication and freelancing (an uncoordinated "fix" killed the remaining servers). [SRE ch. 14; SRW ch. 9; DOH ch. 19]
- **Principles:** "Maintain a clear line of command." "Designate clearly defined roles." "Keep a working record of debugging and mitigation as you go." "Declare incidents early and often." [SRW ch. 9]
- **Pick the IC for knowledge of customer impact and coordination skill, not seniority; hand off explicitly** ("You’re now the incident commander, okay?" and wait for acknowledgment). Rotate responders and IC every ~4 hours in long incidents; enforce breaks. [SRE ch. 14; SRW ch. 9; SDO ch. 10]
- **Use the person who triggered it:** "the person with the most state is the one whose actions somehow triggered the event. Utilize that person." [SRE ch. 13]
- **If overwhelmed, pull in more people; escalation is not failure.** [SRE ch. 13; SRW ch. 8, 10]
- **Page your cloud provider's support alongside your own engineers for SLO-impacting events.** [SRW ch. 8]

## 5. Communication and records

- **One command post** (bridge for decisions, chat as the ledger) and a **live incident document** once three or more people are involved: summary, status, roles, working theories, eliminated causes, exit criteria, TODOs, timeline in UTC. Move dense debugging to the doc; keep chat for decisions. → `templates/incident-doc.md` [SRE ch. 14, App. C; SRW ch. 9]
- **Updates at a known cadence** to leaders, dependent teams and customers, tailored per audience; a liaison shields the call from interruptions. [SRW ch. 9; DOH ch. 19]
- **Close on explicit exit criteria** (fix deployed and within SLO for 30+ minutes) and call off the response explicitly; the IC confirms recovery with each on-call and assigns the postmortem owner. [SRE App. C; SRW ch. 9]
- **Public status page and transparent uptime** reduce support load and build trust. [DOH ch. 14, App. 10]
- **For security events affecting user data, notify users** with enough context to act; rehearse user notifications. [SDO ch. 8]

## 6. Generic mitigations and playbooks

- **Order of preference:** toggle off → drain/shift traffic away → roll back the binary/config → add capacity → degrade features → shed load → fix forward. *Why:* draining or flag-off acts in seconds; rollbacks take minutes. [SRW ch. 8–9; DOH ch. 16; KBP ch. 7]
- **Keep an ordered, written rollback checklist with expected output for each step and drill it.** "Write down every step, no matter how obvious it might seem." [KBP ch. 7]
- **Executable playbooks beat stale wiki pages.** [FDSD ch. 11] → `templates/runbook.md`
- **Keep a release ticket / PR per production deploy** (what, by whom, what to roll back to); in GitOps the deploy repo history is the deploy log. [GOK ch. 1, 4, 8]
- **Break-glass access for on-call, with an alert and later review.** [CDep N26]

## 7. Cascading failures and data corruption

- **A crash-looping service won't recover from a small load cut:** healthy at 10,000 QPS and cascading at 11,000 won't stabilize at 9,000; if 10% of servers are healthy, admit ~1,000. Fix the trigger, admit ~1% of traffic, let servers become healthy, ramp up gradually; drop batch and low-priority traffic first. [SRE ch. 22, App. D]
- **Distinguish process health (scheduler restarts) from service health (load balancer routing); temporarily disable health-check kills if they keep a recovering fleet down.** [SRE ch. 22]
- **Retries can sustain an outage:** graph retry rates; cut load dramatically until retries stop. Retry design → **distributed-systems** `resilience-patterns.md`. [SRE ch. 22; SRW ch. 11]
- **Isolate the noisy tenant or query of death** (separate LB pool, rate-limit override, block the query). [SRW ch. 11; SRE ch. 22]
- **Corrupt data:** 1) stop more corruption entering, 2) restore known-good data or reprocess selectively; "Stale data is almost always better than incorrect data." Don't blindly restart non-checkpointed pipelines. [SRW ch. 13; SRE ch. 25] → `backups-and-disaster-recovery.md`
- **StatefulSet pod stuck on a dead node:** delete the Node or recover kubelet; force-delete the pod only as a last resort and make sure the old node never returns, or two pods share one identity. [KBP ch. 16]

## 8. Security incidents (process)

- **Follow the six phases:** preparation, identification, containment, eradication, recovery, lessons learned. [SDO ch. 1, 10]
- **Identify fast with a checklist** (metrics, logs, security systems, recent commits) and a live-state dump script; with automated deploys, "any login is an anomaly". [SDO ch. 10]
- **Contain without powering off:** isolate with firewall/ACLs, cut connections, snapshot disk and memory first, war room on need-to-know. In a serious cluster breach, cut the cluster off, checkpoint malicious pods and capture process memory. [SDO ch. 10; HK ch. 9]
- **Eradicate by rebuilding from tagged releases through the pipeline, restoring known-good data and rotating all credentials;** deep compromise of LDAP, repos or deploy systems needs full replacement. [SDO ch. 10]
- **Recover by business priority with a rehearsed restart order.** *Why:* without a dependency map, restoring order processing took until 11 p.m., "a gigantic Lego that didn’t have a construction plan". [SDO ch. 10]
- **Detection content, IOC formats and forensics depth → security-audit.**

## 9. Postmortems: when and how

- **Define triggers in advance:** user-visible downtime or degradation beyond a threshold, any data loss, on-call intervention (rollback, rerouting), resolution time over a threshold, monitoring failure (found manually), any security issue, and any stakeholder's request. One incident > 20% of the four-week error budget → mandatory postmortem with at least one P0 action item. [SRE ch. 15; SRW App. B; DOH ch. 22]
- **Also review incidents that didn't page and near misses.** *Why:* unpaged incidents "likely point to clear monitoring gaps"; near misses are "Latent error, plus an enabling condition". [SRE ch. 1, 33; DOH ch. 4]
- **Write it within a week, quantified, with one owner and all participants as co-authors.** *Why:* later, people "fill the gap with the products of their imagination". Include specific numbers internally. [SRW ch. 10]
- **Build the timeline from evidence** (chat logs, metrics, deploy logs), multi-perspective, in UTC; capture detection time and method, mitigation and recovery time. [DOH ch. 19; SDO ch. 10; SRE App. D]
- **List contributing factors, not a single root cause; include process factors** (review, testing, deploy planning). *Why:* "multiple factors, each of which individually is not the cause, but which taken jointly are causes". [SRE ch. 12; DOH App. 8; SRW ch. 8]
- **Ban counterfactuals:** "we should explicitly disallow the phrases “would have” or “could have,”"; ask why the action made sense at the time. [DOH ch. 19]
- **Record "where we got lucky".** [SRE App. D; SRW ch. 10]
- **Review every postmortem with senior engineers before publishing:** key data captured, impact complete, root cause deep enough, action plan and priorities right, outcome shared. "An unreviewed postmortem might as well never have existed." [SRE ch. 15]
- **Template:** `templates/postmortem.md`; checklist: `checklists/postmortem-review.md`.

## 10. Action items

- **Every action item has an owner, priority, tracking bug and a verifiable end state; group by theme; mix prevent, detect, mitigate and repair.** Vague verbs ("Improve", "Make better") and a single catch-all bug are defects. [SRW ch. 10; DOH ch. 19]
- **Fix systems, not people.** "be more careful" is not a countermeasure; "Let’s plan for a future where we’re all as stupid as we are today." [SRW ch. 10; DOH ch. 19]
- **If a corrective action isn't worth top priority, it isn't a corrective action;** keep lower-priority ideas on a separate owned list. [DOH App. 8]
- **Never accept "revert the change" as the only action** ("Change the streaming timeout back to 60 seconds," instead of "Figure out why it sometimes takes 60 seconds to fetch"). [SRE ch. 30]
- **Add missing telemetry after every incident** and update runbooks. [DOH ch. 14; SWEG ch. 24]
- **Prefer systemic fixes over symptom scripts** and avoid knee-jerk items that over-fit the incident. [SRW ch. 6, 8; SRE App. D]
- **Track closure and reward it;** "a postmortem without subsequent action is indistinguishable from no postmortem." Consider keeping the incident open until the retrospective is done. [SRW ch. 10; DOH ch. 19]

## 11. Blameless culture

- **Assume good intent and reasonable decisions given the information available; investigate why the system allowed the error.** "You can’t “fix” people, but you can fix systems and processes"; human error "should, instead, be the start of the investigation". [SRE ch. 15; Acc ch. 3; DOH ch. 19]
- **Blameless ≠ unaccountable:** people own the follow-up; nobody is punished for the mistake. [DOH App. 8; SWEG ch. 24]
- **Use system-focused language.** Script: "Mistakes are inevitable in any system with multiple subtle interactions. You were on-call, and I trust you to make the right decisions with the right information. I’d like you to write down what you were thinking at each point in time, so that we can find out where the system misled you". Redirect blameful executive questions to warning signs. [SRE ch. 30; SRW ch. 10]
- **Reward fast, level-headed mitigation publicly** (a 4-minute outage thanks to an immediate rollback earned peer bonuses). [SRE ch. 15; FDSD ch. 10]
- **Blame drives silence and repeat outages** (Telstra after its COO blamed one engineer). [BM ch. 12; DOH ch. 4]
- **Optimize for recovery more than for zero failures** (MTTR over MTBF), while still preventing repeats. [SRW ch. 1; CDep ch. 2; BM ch. 9; DOH ch. 16]

## 12. Learning at scale

- **Publish widely in a searchable repository with metadata** (trigger, root-cause category, severity, detection, time to detect/resolve, blast radius); run reading clubs and monthly reviews; analyze trends. Google's data: binary pushes 37% and config pushes 31% of outage triggers. [SRE ch. 15–16; SRW ch. 10, App. C; DOH ch. 4, 19]
- **Track all alerts and incidents, not only postmortem-worthy ones,** to find small frequent problems. [SRE ch. 16]
- **Repeating incidents mean** action items close too slowly, features beat fixes, wrong actions, or Band-Aids; convene the owners of similar incidents. [SRW ch. 10]

## 13. Disagreements and Apply lines

| Debate | Positions | Apply |
|---|---|---|
| Root cause | SRE templates have a root-cause field; DOH and Allspaw reject single root causes | Keep the field, fill it with contributing factors and the trigger; never stop at "human error". |
| Every incident vs threshold | DOH: retrospective after every incident; SRE: defined triggers due to cost | Full postmortem on triggers; lightweight write-up (timeline + actions) for everything else. |
| SANS phases vs ICS roles | SDO: six security phases; SRE: ICS roles | Use ICS roles for every incident; add SANS phases (containment, eradication) when a breach is suspected. |
| Heads rolling | SDO: "may or may not be a good idea"; SRE/DOH: blameless | Blameless; accountability for repeated negligence is a management matter outside the postmortem. |
| Weekend/holiday rollouts | SRW ch. 9: avoid unless paid coverage | Pause or schedule rollouts for staffed hours; automation doesn't remove the need for responders. |
