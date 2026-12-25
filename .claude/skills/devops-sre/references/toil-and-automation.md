# Toil and automation

Defining and measuring toil, budgets for operational work, choosing what to automate, safe automation (blast radius, idempotence, rate limits), self-service, and overload recovery. Interrupt handling inside a rotation → `alerting-and-on-call.md`. Team overload as a people issue → **work-coach** / **tech-lead-coach**.

Format: **Rule** → *Why* →. Quotes are verbatim from the book.

Contents: 1. What toil is · 2. Budgets and measurement · 3. Strategies in order of preference · 4. Deciding what to automate · 5. Safe automation · 6. Automation ladder and ownership · 7. Self-service and platforms · 8. Overload recovery · 9. Disagreements and Apply lines

## 1. What toil is

- **Toil = work tied to running a service that is "manual, repetitive, automatable, tactical, devoid of enduring value, and that scales linearly as a service grows."** Not toil: overhead (meetings, HR), and grungy work with lasting value (cleaning up all alert config). Running a script by hand is still toil.
- **"Needs human judgment" isn't an excuse.** A service that pages several times a day, each needing judgment, is badly designed; until redesigned, that judgment is toil.
- **Know where toil hides:** tickets and business processes (the most common, spread thinly across people), interrupts, release shepherding, migrations treated as one-offs, capacity/cost work, troubleshooting opaque systems.
- **Toil in small doses is fine; in quantity it causes stagnation, attrition and "Sets precedent"** (teams learn to hand you more ops).
- **Remediation docs that say *log in, run X, restart Y if…* are pseudocode — automate them.** "Failure to implement automated failure recovery when possible is runbook abuse".

## 2. Budgets and measurement

- **Cap operational work at 50% per engineer, averaged over a quarter; aim lower (~1/3 ops, < 20% toil is achievable).** *Why:* "toil tends to expand if left unchecked and can quickly fill 100% of everyone’s time"; the cap is a guarantee of engineering time. On-call alone sets a floor: 2 of 6 weeks in a 6-person rotation = 33%.
- **Reserve explicit improvement capacity:** at least 20% of Dev and Ops time for automation, refactoring and NFRs (30%+ when in bad shape), plus ~10% for simplification.
- **Measure toil in an objective unit** (hours incl. context switching, tickets, manual prod changes) before, during and after reduction, with tooling so measuring isn't toil. Track per person (outliers at 80% need rebalancing).
- **Overflow goes back to the developers** (tickets to dev managers, devs into the pager). *Why:* a team without engineering time "scales linearly with service size" and "needs to code or it will drown".
- **Team size must not scale with service growth;** "more tickets should not require more SREs".

## 3. Strategies in order of preference

1. **Refuse or delete the work** ("rejecting a toil-intensive task should be the first option you consider"), or batch it.
2. **Use the SLO to ignore work that doesn't threaten the budget.**
3. **Engineer it out at the source** (fix the bug, simplify, make the system autonomous). *Why:* truncating logs on 1,000 machines would have removed any incentive to fix the kernel.
4. **Self-service** (form, API, config PR) degrading gracefully to a ticket; "Moving 80–90% of requests to self-service is still a huge reduction in workload!"
5. **Automate** with the safety rules in §5.
6. **Increase uniformity first** ("Automation craves conformity"; melt snowflakes, cattle not pets).
- **Policy is a tool:** "Your team sets the level of service provided by your service"; push effort back to requesters (they prepare the config change, you review).
- **Run improvement blitzes** (fixit weeks, ticket-queue inversion) with no feature work; demo results.

## 4. Deciding what to automate

- **Do a cost/benefit that counts indirect gains:** consistency ("the value of consistency is in many ways the primary value of automation"), fewer human-error outages, faster MTTR, morale, security, and everyone's time, not just yours.
- **Automate when humans are too slow for the SLO.** Manual MySQL failover (30–90 min) capped availability at 99%; automated failover under 30 s freed 95% of ops time and 60% of hardware. Rule of thumb from nuclear plants: a response needed in under 30 minutes must be automated.
- **Prefer a platform over scripted copies of manual steps;** "A platform also centralizes mistakes" so a fix lands once.
- **Don't overthink:** three years analyzing 650+ memory errors before learning *reboot, then replace on second failure* was enough. Start with a proof of concept; imperfect automation can be good enough.
- **Don't transcribe human workflows literally; build composable components and keep humans understanding what's going on.**
- **Default response to a trigger is automation (autoheal, autoscale); page only when it can't be automated.**
- **Not everything:** prototypes and rare tasks may not merit automation; "It isn’t appropriate to automate every component of every system".

## 5. Safe automation

- **Make every operation idempotent or fail-safe on repeat.** "All commands should be idempotent, or at least fail-safe on repeat invocations." *Why:* `nohup node app.js &` fails on rerun; a retried decommission re-sent machines to disk erase.
- **Guard against empty and implausible input; an empty set must never mean "all".** *Why:* "the empty set was used as a special value, interpreted to mean “everything.”" and Diskerase wiped the whole CDN; a config file of just `/` marked the whole web as malware. Validate input "even if that input is flowing from upstream systems".
- **Never rely on implicit safety signals.** *Why:* automation assumed "that if a machine’s first disk wasn’t being used, that machine didn’t have any storage configured" and wiped a Bigtable cluster.
- **Cap blast radius and rate:** limit nodes per operation, forbid one operation from spanning namespace/class boundaries, rate-limit destructive workflows, cross-check against planned changes, ask a safety service to approve, alert when > X% of machines disappear.
- **Halt on unknown state and hand to a human.** "Automation should default to human operators if it runs into an unsafe condition." Push automation that can't tell staged from running from verified must stop.
- **Tools that detect anomalies report them; they don't remediate destructively** (half-parsed /etc/passwd must not trigger home-directory deletion).
- **Provide a big red button and manual override** for every workflow and autoscaler, documented and known to on-call.
- **Even reads can hurt:** naive automation can spike device load and cause outages.
- **Give anti-toil automation its own error budget and a secondary check with upper limits that opens a bug when exceeded.**
- **Annotate the triggering event when automation acts** so cause and effect are visible later; log that a runbook step ran.
- **Exercise rarely run automation** (failover every few months rots); practice manual fallbacks because automation erodes operator skill. → `capacity-and-load-testing.md` §7
- **All production changes should come from automation driven by human-written intent (config).** *Why:* human error was the second most common outage cause.

## 6. Automation ladder and ownership

- **Climb the ladder:** none → script in someone's home directory → shared generic script → system ships its own automation → autonomous (needs none). "better than either option is a higher-level system design requiring neither of them—an autonomous system."
- **The team that runs the system owns its automation.** *Why:* "Automation code, like unit test code, dies when the maintaining team isn’t obsessive about keeping the code in sync"; "The most functional tools are usually written by those who use them."
- **Hold internal tools to the production bar** (review, tests, a readiness review): "if this product were created by a separate dev team, would you onboard the product?"
- **Operators for complex stateful systems:** prefer vendor operators; write one only when you need custom reconciliation (else Helm/Kustomize/Terraform); grow through capability levels (install → upgrades → lifecycle/backup → insights → autopilot).
- **Replace SSH-based scripts with audited, ACL'd APIs** so every change has a trail.

## 7. Self-service and platforms

- **Ops is a platform product:** environments, pipelines, test tools and telemetry on demand without tickets. "Without these self-service Operations platforms, the cloud is just Expensive Hosting 2.0."
- **Self-service via config PRs is cheaper than a portal; a ticket can be "a quick and dirty GUI for automation" with a human fallback queue.**
- **Developer self-service provisioning multiplies throughput** (REA went from 2 services in 3 months to 70+ in 18 months once tooling existed).
- **Remove yourself from the critical path:** per-team config repos, standard CI/CD, teams submit their own changes, office hours for reviews.
- **ChatOps** makes automation visible and teachable (deploy, mute alerts, drain servers from chat).
- **Centralize secrets and certificates with automated rotation and renewal** (90-day Let's Encrypt certs expire; renew automatically). Secret handling → **security-audit**.
- → `platform-and-cluster-operations.md` §1 for platform-as-product.

## 8. Overload recovery

- **Quantify first:** pages, tickets, time to close, a snapshot of everyone's task list; perceived overload is real overload.
- **Triage the whole backlog in one sitting:** list every responsibility, drop or hand off, close stale tickets ("When in doubt, we dropped a task, but marked it for a second phase of triage" — almost none came back). Keep ≤ 10 open tickets per person; triage interrupts every two weeks.
- **Silence non-user-facing alerts with tickets, hand one service back, confine ops work to the on-call, prioritize project work that pays down repetitive toil.**
- **Analyze ticket and page sources and silence a class until its fix ships** (relief plus a deadline).
- **Sort fires into toil vs. part of the job and explain each.**
- **Escalate rote pages:** a team that won't automate them "lacks confidence that they can clean up their technical debt. This is a major problem worth escalating."

## 9. Disagreements and Apply lines

| Debate | Positions | Apply |
|---|---|---|
| Toil cap | SRE: 50%; SRW: a guarantee, ~1/3 ideal; FDSD: < 20% achievable; DOH: ≥ 20% improvement time | Hard cap 50%, target ≤ 33%, track per person; non-SRE teams reserve ≥ 20% for improvement. |
| Humans vs automation speed | Nuclear Navy: humans and interlocks; trading: fast automation makes "irreparable" mistakes; SRE: automate | Automate with blast-radius caps and a halt-to-human path; keep humans for irreversible, low-frequency, high-impact actions. |
| Automation vs expertise | BM: "Automation can’t handle surprise"; SRE: autonomous systems | Automate the expected; keep trained people and drills for surprises. |
| Custom operator vs packaging | KBP: operator only for custom reconciliation | Helm/Kustomize/Terraform first; operator when lifecycle logic (backup, failover, upgrade) is the hard part. |
