# Postmortem review

Use before publishing a postmortem. Based on SRE ch. 15 (review criteria), SRW ch. 10 (good vs bad postmortem), DOH ch. 18–19, SRE App. D. Rules → `references/incident-response-and-postmortems.md` §9–11. Template → `templates/postmortem.md`.

## Facts

- [ ] "Was key incident data collected for posterity?" Timeline in UTC, graphs, logs, links to the incident doc.
- [ ] "Are the impact assessments complete?" Users, requests, revenue (with error bars), budget burned, other teams' pager load — with specific numbers.
- [ ] Detection and resolution times stated; how it was detected (alert vs customer).
- [ ] No user-identifying information.

## Analysis

- [ ] "Was the root cause sufficiently deep?" The trigger, the latent condition and why it was latent; several root causes where they exist.
- [ ] Blameless: names systems and decisions, not people; no "should have" counterfactuals; "human error" is never the root cause — what let the action do harm?
- [ ] Near misses ("where we got lucky") recorded.
- [ ] Response itself examined: detection gaps, missing telemetry, tooling that depended on the failing system, comms.

## Action items

- [ ] "Is the action plan appropriate and are resulting bug fixes at appropriate priority?"
- [ ] Each item has a type (prevent / mitigate / detect / repair / investigate), owner, priority and tracking bug.
- [ ] Systemic fixes preferred (automation, guardrails, tests, rate limits) over one-off monitoring; no "knee-jerk" items too costly to finish.
- [ ] Missing telemetry that would have sped detection is an item.
- [ ] Items that need another team's work are agreed with that team.

## Sharing

- [ ] "Did we share the outcome with relevant stakeholders?"
- [ ] Reviewed by people outside the team; published to a searchable archive; tagged for trend analysis.
- [ ] Follow-up date set to check action items closed.
