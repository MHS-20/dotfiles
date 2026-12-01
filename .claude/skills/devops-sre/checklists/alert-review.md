# Alert review

Use for every new or changed alert, and in the weekly ops review for alerts that fired. Based on SRE ch. 6, 10, 16, 29; SRW ch. 4–5, 8; DOH ch. 15. Rules → `references/alerting-and-on-call.md`.

## Should it page at all?

- [ ] "Does this rule detect an otherwise undetected condition that is urgent, actionable, and actively or imminently user-visible?"
- [ ] "Will I ever be able to ignore this alert, knowing it’s benign?" If yes, it isn't a page.
- [ ] "Could the action be safely automated?" If yes, automate and alert only when automation fails.
- [ ] "Are other people getting paged for this issue" — de-duplicate across teams.
- [ ] Symptom-based (user pain) rather than cause-based; causes only when very definite and very imminent (disk full in hours, N+0).
- [ ] Otherwise: ticket, dashboard or delete.

## Is it built right?

- [ ] Derived from an SLO: multiwindow burn rate (page 14.4× / 1 h with 5 min short window; 6× / 6 h with 30 min; ticket 1× / 3 days with 6 h). No `for:` on SLO alerts.
- [ ] For low-traffic services: synthetic traffic, aggregated SLOs or minimum-event thresholds, so one failed request doesn't page.
- [ ] Ratios, not raw error counts; drained or test traffic filtered.
- [ ] Thresholds from data, not σ rules on skewed data.
- [ ] Tested: rule fires on synthetic series; routing labels reach the right rotation; ran in non-paging mode for about a week.

## Is it usable at 3 a.m.?

- [ ] Title says what's wrong and where; payload has severity, impact, dashboard and runbook links.
- [ ] Runbook entry exists (`templates/runbook.md`) and was updated the last time it fired.
- [ ] Grouped and de-duplicated so one problem gives one page.

## After it fired

- [ ] Root cause found — never "transient" or "cause unknown"; add logging if unknown.
- [ ] Tagged (cause, actionable/bogus) for quarterly pager-load reports.
- [ ] Decision recorded: keep / retune (with a bug) / demote / delete / automate. With SLO alerts, relaxing thresholds after a real page is rarely right.
