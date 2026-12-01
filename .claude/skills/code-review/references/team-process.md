# Team review process

Use this when the question is about how the team reviews: setting up or fixing a process, delays, approvals, emergencies, metrics, style guides, and pairing or mobbing. Most of it matters more to a tech lead (see tech-lead-coach once it exists), but a junior can spot and raise these problems.

**Contents:** Setting up a process · Roles and their contracts · Team working agreement · How reviews go wrong · Delays and their fixes · Loopholes and metrics · Emergencies · Approvals at scale · Style guides and readability · Pairing and mobbing

*Scope caveat:* none of this is one-size-fits-all; adapt to the team. Solo developers have no use for most of it. [LGTM ch. 1]

## Setting up a process [LGTM ch. 1, 3]

- **Start with a conversation, not a mandate.** Teams aren't against review; they're against its annoyances, such as delays, unfairness, manual steps and unkind feedback. Invite everyone: developers, leads, and managers who enforce the process. [LGTM ch. 1]
- **Human review complements CI; it doesn't replace it, and CI doesn't replace review.** CI checks what machines can. Reviewers check what needs context and domain knowledge. [LGTM ch. 1; SE@Google ch. 8]
- **Review and testing find different defects; do both.** Reviewers catch unclear error messages, hard-coded values, missing comments and duplicated patterns that tests never will, and people check their work harder when they know it will be read. In the data McConnell cites, inspections found ~55–60% of defects versus ~30–35% for unit or integration testing alone; review of one-line maintenance changes cut their error rate from 55% to 2%. [CCo ch. 21]
- **Watch the two ways defects get through:** low *coverage* (changes skip review) and low *participation* (reviews happen but are lax). [LGTM ch. 1]
- **Pick explicit goals.** Start with codebase stability and maintainability; add recordkeeping (clear PRs) second. [LGTM ch. 3]
  - *Finding bugs* is a contested goal. Most review comments aren't about defects, but review does catch bugs that tests miss. It is redundant only when every line is already reviewed live (strict pairing or mobbing) or when automation already catches most bugs.
  - *Mentoring* fails when one senior is the only mentor.
  - *Knowledge sharing:* document the why, not the how. Have people who know an area review newcomers' changes in it. Add newcomers as informational (optional) reviewers for 2–4 months before giving them approval rights.
- **Grow a team checklist from your own defect data.** Record what kinds of problems reviews find; put the frequent ones on a checklist of at most one page; add new kinds and drop ones that stop occurring. [CCo ch. 21]
- **Review rate and session length.** Reading too fast misses defects: start around 150–200 non-comment lines per hour for application code (slower for systems code), keep sessions under about two hours, and track your own rates rather than trusting these numbers. Most defects (~90% in one AT&T study) are found by individual reading before any meeting, so asynchronous reading by two or more reviewers is efficient; a meeting adds little unless it is structured. [CCo ch. 21]
- **Formal inspections for the high-stakes code.** For critical modules, a structured inspection (prepared reviewers with a checklist, a moderator who isn't the author, a scribe, defect-finding only with no solution debates, a written defect list, verified follow-up) finds more than an informal walk-through. Informal walk-throughs are cheapest to run but weakest; if a work product doesn't justify a structured review, it doesn't justify a meeting: use asynchronous reading. Optionally give reviewers perspectives (maintainer, tester, security) or scenarios ("which requirement does this not meet?"). [CCo ch. 21]
- **Use a hybrid system.** A review tool keeps the record and runs automation. Synchronous review (in person, pairing) is faster for mentoring but leaves no record unless someone writes it down. A tool is required once the team has more than one location, more than about five people, several codebases, or several teams in one codebase. [LGTM ch. 2]
- **Write down four guidelines,** then pilot them on small changes: [LGTM ch. 3]
  1. **Workflow:** what starts a review → how it's requested → what reviewers do → how feedback is addressed → the sign-off condition → the end point (merge, deploy to QA).
  2. **Review focus:** complexity, consistency, conventions, cross-platform needs, documentation (blocking?), error handling, naming, resource management, scalability, security, tests (are coverage-only tests accepted?).
  3. **Blocking vs. non-blocking** (defaults in `writing-comments.md`). Reserve blocking for problems that truly affect functionality or security. Settle new cases at the retro.
  4. **Approval policy:** who may approve (ideally everyone; an informational reviewer who approves is "on the hook to fix it"), and how many approvals (next item).
- **Require at least two approvals.** Changes that affect the whole team (the working agreement, an API version migration) need every core member to approve. [LGTM ch. 3]
  - *Special case:* reviewers from other teams added only to make up the number lack context and buy-in, and tend to pass the review on to someone else. Add outsiders for their knowledge, not as headcount. [LGTM ch. 3]
- **Match the strictness to the team.** A long-stable team with trust and strong CI can loosen the process. High turnover, mixed skill levels, a regulated industry or repeated production fires call for a stricter one. [LGTM ch. 2]
- **Refine: Discussion → Decision → Dissemination,** "discussed by all, decided by all, and disseminated to all". [LGTM ch. 3]
  - Checkpoints: end of a sprint, a feature or a project; end of the year (required); after a production outage ("should the review have caught part of the root cause?").
  - Dissemination: update the working agreement → reconfigure the tools → update the automation → announce it → remind people kindly.
  - Remove a manual check only when the automation fully covers it.

## Roles and their contracts [LGTM ch. 2]

**Reviewer**
- Leave your ego at the door, and focus on the code.
- Use comments for small feedback; talk directly for complex feedback.
- Don't abuse your influence: the reviewer decides how long a review takes and how much extra work it creates.
- Don't skim. What passes your review is your responsibility, even near a deadline or a vacation ("How did I miss that?").

**Author**
- Be your own first reviewer.
- Keep PRs small and complete.
- Don't take feedback personally.

**Team**
- Enforce the process for everyone, automatically where tools allow.
- Agree on emergency procedures together, and use them rarely.
- Say publicly whenever someone bypasses the process; every bypass documents what was done and why.
- Revisit the process often.

**Leads**
- Make time for reviews (build it into sprints).
- Stop bottlenecks early.
- Treat review as part of development, not extra work.

## Team working agreement [LGTM ch. 4]

A team working agreement (TWA) "transforms implicit social expectations into explicit enforceable ones". Template: `templates/team-working-agreement.md`.
- **Automate first; the TWA covers what tools can't enforce.**
- **Keep it in its own repo,** as the first thing that goes through the review process. Changes to it come as PRs that every member approves.
- **It must answer:**
  - *Author:* how much detail before opening a PR? Must every comment be addressed? When should I follow up? New commits or a new PR? What are my options when I disagree?
  - *Reviewer:* what is in scope? When should I go offline? How many rounds are normal? Does my job end at approval?
- **Response times, calibrated to the team:** about 12 h for one office, 24–36 h across two time zones, about 2 days for a global team. Start from the DORA numbers (deployment frequency, lead time, change failure rate). Tighten only once the metrics are steady.
- **For a team in a far time zone,** "bookend your day": overlap at your morning and their afternoon. This only works with less than about 7 h offset. Otherwise, answer their questions first thing each morning.
- **PR size:** atomic, relevant files only, fewer than 500 lines, fewer than 20 files, reviewable in 10–20 minutes. Point to example PRs.
- **Make uneven reviewer diligence explicit.** An "easy" reviewer on one PR and a nitpicker on the next breeds mistrust. Agree on the expected depth of review.
- **Comments marked resolved without being addressed:** decide whether reviewers may reopen them (they should be able to).
- **Self-approval:** forbidden, with exactly one exception: an emergency, documented and pre-agreed, configured in the tool and listed in the emergency playbook. It must never become the norm.
- **Nitpicks:** labeled, never blocking. With perfectionists, try a one-month no-nitpick experiment: the signal-to-noise ratio improves. *Why:* four nitpicks next to one critical problem bury the critical one.
- **Withholding approval:** list what justifies it, such as waiting for a planned maintenance window. Distinguish "withholding approval" from "rejecting the PR".
- **Naming stalemates:** if both names meet the conventions, a ranking of naming attributes (clarity first) decides.
- **Code of conduct:** "make the review about the code, not your colleague".
- **Consequences next to each policy, and actually enforced.** Self-approval outside an emergency → approval rights revoked. Harsh comments → a documented record. Repeatedly missed response times → reminders, then escalation.

## How reviews go wrong [LGTM ch. 7]

| Problem | Looks like | Fix |
|---|---|---|
| **Lazy** | LGTM on huge PRs, "it's an emergency" bypasses (even a justified 3 a.m. bypass sets a precedent), buddy approvals, chat-driven rubber stamps | Small PRs, process enforced in tooling, a tedious emergency procedure |
| **Mean** | Insults, a barrage of subjective comments on a newcomer's first PR | Tone rules, signals, a team working agreement |
| **Shape-shifting** | Stacked PRs, new commits pushed mid-review | Atomic PRs, Draft state until done |
| **Stringent** | Manual gates, one person must approve everything, too many steps ("people will work around the process") | Automate checks, spread approval rights |

## Delays and their fixes [LGTM ch. 4, 8]

- **Only one senior can review.**
  - Let anyone on the team approve, backed by CI, tests, easy rollback and a blameless culture.
  - Route trivial PRs to others: config changes, added tests, doc typos.
  - Spread the senior's knowledge over time.
  - Treat unfamiliar code as a chance to learn: review it, write down questions, then talk to the author.
- **"I don't understand the PR."** Use PR templates and title validation; author effort sets review time.
- **Too many files or too big a feature.** Split it during planning; a big feature PR points to a gap in planning or acceptance criteria. If it's too late:
  - the author guides the reviewer (what's critical, what's low-risk, the order to read in), or
  - the team holds an impromptu mob review, which at least means everyone knows the code when it breaks.
- **Endless back-and-forth.** After a few days stalled, or more than about 10 comments on one point, move to a direct conversation or a short pairing session, then bookend it on the PR. [LGTM ch. 4, 8, 11]
- **Repeated rework.** Clarify the design and acceptance criteria before coding, and use review milestones for newcomers.
- **Too much discussion during review in general.** Hold earlier design discussions and write clearer tickets. The more that's settled before the PR, the less review becomes the bottleneck. [LGTM ch. 4]

## Loopholes and metrics [LGTM ch. 5, 9]

- **Undefined process.** Write down the actual workflow:
  - Who reviews?
  - Who approves?
  - What conditions apply to approving and to merging?

  Then collect notes for a few sprints and fix the weak spots together.
- **"No time for reviews."** Make PRs smaller and budget review time in planning. The usual cause is incentives tied to deployment counts or new features.
- **Tool misconfiguration.** Check that settings (no self-approval, minimum approvers, required checks) match what the team believes is enforced. Every process change gets a separate task to update the tool configuration.
- **Gate checks** before human review: lint, formatting, static analysis, security scans, secrets and sensitive-data scans, and a coverage threshold. A failing gate marks the PR "broken" and reviewers can ignore it. Add gates one at a time and keep only those that help. [LGTM ch. 5]
- **Reminders:** a new PR, a PR not reviewed after 24 h (then daily), new comments. [LGTM ch. 5]
- **No feedback culture.** Leads model being open to feedback; developers ask for feedback on their own work.
- **Approval-driven metrics.** "If there's a metric, there's almost certainly a way to abuse it."
  - Use metrics as signals and team-level trends, never as individual targets. Reward team results.
  - Read each metric both ways. High *churn* means either over-strict reviews or unclear code. Slow *review time* means bottlenecks, big PRs or unclear requirements. Low *participation* means uneven workload or disengagement. Big *PR size* means unclear tickets.
  - Check the context before judging a person (sick days, unusually small PRs that week).
- **Never use review findings in performance appraisals,** and keep managers out of technical reviews (they get the summary). Once people feel they are being evaluated, reviews turn political and defects get hidden. [CCo ch. 21]

## Emergencies [LGTM ch. 2, 9, 10]

An emergency playbook is a strategy for bypassing the process. A runbook is a step list for one task; the playbook is not that. Make the playbook **deliberately tedious**: worth it in a real emergency, unappealing otherwise.
- **Strict decision tree** with few "yes" paths:
  - Not emergencies: the boss's deadline; deploying before someone's time off (that's a planning problem).
  - Emergencies: a regulatory deadline (then find out why it happened); a security incident with data or users at risk; revenue being lost.
- **A small authorized list** of people who may invoke it, agreed with security and SRE. They invoke it through a ticket with a justification.
- **Bypass mechanisms, from least to most risky:**
  1. a single approver;
  2. a manager or other stakeholder approves;
  3. self-approval, with a required reason and an automatic notice to the lead;
  4. no approver: not recommended.

  Each is time-boxed, and the playbook names who performs it.
- **Afterwards:**
  - Write an execution record: who was involved, what was done (including deviations), what access was granted, when, and a link to the justification.
  - Tell the team at the next meeting, and file a report with security or compliance if they need one.
  - Analyze how well the procedure itself worked.
- Template section: `templates/team-working-agreement.md` → *Emergency playbook*.

## Approvals at scale [SE@Google ch. 3, 9]

- Separate the questions:
  - Is the code correct and understandable? (any peer)
  - Does it belong in this part of the codebase? (an owner)
  - Does it follow the language's style? (readability)

  One person can cover all three.
- **Readability approval** at Google: a language-certified reviewer approves idiomatic use. Certified authors approve their own code for this check.
  - *Costs:* teams without a certified member need outside reviewers, authors face extra rounds, and the process scales only linearly with headcount. The trade is short-term review latency for long-term consistency and expertise.
  - Code that is short-lived and can't reach production is exempt. [SE@Google ch. 3]
- Keep a CODEOWNERS/OWNERS file so the right reviewer is found automatically.
- Expect a first response within about one working day.

## Style guides and readability [SE@Google ch. 8]

- **Each rule must advance a stated goal.** Ask "why does this go in the guide?", not "what rules should we have?".
- **Rules must pull their weight.** Leave out the self-evident. Don't add a rule because one or two people get something wrong. A tool-enforced rule costs almost nothing to follow; a memorized one does.
- **Three kinds of rules:** avoiding dangers, enforcing best practices, ensuring consistency. For the consistency kind, "the important bit ... is not what we've chosen ... so much as the fact that we have chosen". That ends bikeshedding.
- **Prefer the community's standard** once code lives long or may be open-sourced. Internal consistency wins only for small, self-contained, short-lived efforts.
- **Record the reasoning with each rule.** Revisit a rule when the language changes, when people work to get around it, or when enforcing it gets burdensome.
- **Fence in new language features first, then widen** as real use cases come in.
- **Change rules with evidence:** a proposal names a problem shown in existing code, not a hypothetical one. Owners decide by trade-off consensus; "nothing is 'because I think it should be this way'".
- **Waivers:** grant one when breaking the rule clearly beats keeping it. Reject waivers that rest on preference.
- **Automate enforcement wherever feasible.** Tools don't forget, don't vary in interpretation, and scale; warnings that come with suggested fixes stop new violations almost overnight. Leave judgment rules ("prefer composition") and social rules (change size) to people.
  - Don't auto-reject PRs on a line count. A one-line change across hundreds of files can be easy to review, while a 20-line change can be hard.
- **Formatter in presubmit:** submission is rejected if the formatter would change anything. Formatting then disappears from review.

## Pairing and mobbing [LGTM ch. 11, 12]

- **Do both: pairing and mobbing don't replace review.** Pairing finds the best solution; review tells the whole team what changed. Pairs and mobs miss four things:
  - **No record.** Context stays in the heads of the people in the room, and fades.
  - **Bias.** Pair partners tend to agree with each other. Mobs drift into groupthink and defer to the most senior voice.
  - **Narrow scope.** They miss how the change fits the rest of the codebase.
  - **Shallow technical checks** when non-developers are in the mob.

  The follow-up review can be shorter and targeted: key decisions seen with fresh eyes, fit with the codebase, standards, and the written "why".
- **Use pairing inside review** to break a stalled feedback loop. Pairing also catches "this needs a rewrite" before a deadline forces a bad merge.
- **Make pairing work:** settle the coding standard first so pairs don't argue style; the navigator stays active (thinking ahead, testing, design), not watching; match pace; don't force pairs who don't get along; don't pair two people new to pairing; rotate pairs and tasks to spread knowledge. Pairing costs roughly 10–25% more effort but shortened schedules by about 45% in the reports McConnell cites; quality is comparable to inspections. [CCo ch. 21]
- **Pair on** critical systems and core libraries, unclear complex problems, new architecture, complex refactors and experiments. **Don't pair on** routine or boilerplate work, where it is "too expensive".
- **Mob on the unfamiliar:**
  - a new service
  - an architecture decision
  - core-logic refactors
  - major incidents
  - migrations
  - cross-team contracts
  - fuzzy or changing acceptance criteria

  Or "agree and then split": mob on the direction, then do the work individually with normal reviews.
- **Introduce it as a trial, never a mandate:** one sprint, then a retro; or pair only when someone is stuck, capped at 30 min; volunteers first. Forcing it on unwilling people has no benefit.
- **Session length:** start with 30–60 min. More than 3–4 h a day is exhausting. Leave time for solo work.
- **Pairing styles:**
  - *Driver–navigator* is the default; start with partners of similar skill.
  - *Ping-pong* goes with TDD and works across skill levels.
  - *Tour guide* is for onboarding only.
  - *Strong style* only when both partners agreed to it.
  - Senior with junior risks the junior turning passive ("steamrolled"). Junior + junior or senior + senior, followed by a review, often works better. Rotate pairs.
- **Credit:** add `Co-authored-by:` trailers.
- **Mobs:** at least 3 people; fewer if some go passive. Take breaks. Remote mobs:
  - everyone joins remotely, even those in the office;
  - video on;
  - rotate every ~10 min;
  - hand over with WIP commits on a temporary branch, squashed before merge.
- **Chronicle while mobbing:** fill in the PR as you go with the why/context, the solutions skipped and why, and considerations (impact on other teams, deploy order, feature flags).
- **Mob review:** reviewing as a group suits complex or multi-step changes, newcomers' PRs, and "emergency" giant PRs, which the group splits up or at least learns.
