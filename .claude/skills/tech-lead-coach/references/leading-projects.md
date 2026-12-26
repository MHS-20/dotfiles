# Leading projects

Contents: 1 Before you say yes · 2 Kickoff · 3 Scope, milestones, estimates · 4 Risks and dependencies · 5 Week to week · 6 Status and slips · 7 Stuck projects · 8 Changing direction and cancelling · 9 Finishing · 10 Retrospectives · 11 Deadlines and overtime

Text in double quotes is quoted word for word. Text in *italics* is suggested wording. Your own estimates and status updates: **work-coach**. Release mechanics and incidents: **devops-sre**.

## 1. Before you say yes

- **Ask whether it should be done at all:** "Ought this thing to be done at all?"
- **Refuse a goal without a measure.** *Fix customer sentiment* with no metric is not startable. Define success first, then the smallest set of teams.
- **Match the process to the coordination needed.** Alone with no dependencies you need almost none of this file. Beyond a sprint or two, with several people, a fixed date or many unknowns, plan properly. "But the alternative is the project failing slower, not faster."
- **Feeling lost at the start is normal.** "If it wasn't messy and difficult, they wouldn't need you." Keep a private notes page, write the goal in your own words and check it with the sponsor, and get one small win. Say it while you are new: "I'm new to this, so tell me if I have this wrong, but here's what I think we're doing". Take your worries to your manager or a peer lead, not to the juniors.

## 2. Kickoff

Three separate steps: why and what (project), how (engineering), then when (milestones and dates). Dates set before the engineering plan produce shortcuts. → `templates/project-kickoff.md`

1. **Collect the context:** goal, users, metric, sponsor, fixed constraints, history (who tried before, and why it stopped), teams involved. Ask the requester:
   - "What challenges are you currently facing that this project will solve?"
   - "What are your expectations for the development process, and how can we ensure that those expectations are met?"
   - Check with end users as well: "I often found a disconnect between what the client requested and what the user needed."
2. **Find every stakeholder now.** Ask those you know who else, ask the PM, ask who led something similar, and list the owners of every service you will change. Then go through legal, security, support, data, finance. → `stakeholders-and-pushback.md`
3. **Fill a roles table on day one:** who sets scope, timeline, design, the final technical decision, status. One name per row. As lead you fill any empty role yourself. A sub-lead can ask: "Here's what I think I'm responsible for. Do you agree? Am I taking the right amount of ownership?"
   - Separate who decides what to build, who decides how, and who reports the true state. One person holding two of these gets two votes. In a tiny team, say openly when you change hats.
   - A RACI (does / answers / is asked before / is told after) helps when people argue about ownership. Exactly one person answers per row.
4. **Walk the whole path to production when you divide work.** Two teams once split a model and its APIs, and halfway through nobody owned putting the model in production.
5. **Write what is out of scope, and why.** Also write assumptions: "Are you assuming that we'll have access to all the necessary resources?" "Are you assuming that the requirements won't change during the project?"
6. **Define "done" across roles.** For an engineer it may mean merged, for the PM ready to test, for support ready to use.
7. **Circulate the document, then meet.** Product, engineering and QA together, before work starts. Spend the first ten minutes reading. Close with: "are there any questions about what the project is, why we're doing it, or how we are approaching it?" Many questions is a good kickoff.
8. **Say plainly what you want each person to do next** and how to ask for help.

If a kickoff question feels like an attack, move the detail to a separate session and look for the concern in it. "Remember that the situation isn’t about you."

**A new team** should start with a small slice that needs everyone and ships in days. Keep the early group small: if you cannot say what someone will do in week one, they join later.

## 3. Scope, milestones, estimates

- **Break down the biggest pieces first,** ask whoever knows the parts you don't, and keep going past "irritation, boredom, and pain" until more time adds nothing.
- **Do critical and risky parts early.** Agree on the interface first so that people can work in parallel against dummy data.
- **Milestones: a few weeks at most, usable or demonstrable, always one in sight.** "all estimates will be off by some degree, and the only way to really know by how much, is to hit a milestone."
- **Each deliverable should be worth something if the rest is cancelled.**
- **Estimate with the people who will do the work, and question the estimate, not the person:** "Are there any dependencies or prerequisites that must be completed before this task begins?" "When might we see some progress toward our goal(s)?" For an important date, ask an experienced engineer who will not do the work for a second estimate.
- **Give a range and what it depends on.** Early on, ±25% to ±50% is honest. An off-the-cuff guess should be doubled, and beyond a couple of weeks you also ask for planning time.
- **Pad openly.** Hidden padding destroys trust when it is found. Show integration, review, on-call and holidays as lines in the plan.
- **Count real capacity:** about 10 productive weeks per engineer per quarter out of 13, about 20% of that for sustaining work (tests, upgrades, cleanup), and a load below 100%. These are experienced leads' rules of thumb, not measurements.
- **New people cost capacity first.** Expect months, not days, before someone fully adds. *We have five people again, but not five people's capacity until about March.*
- **Story points are for capacity inside the team.** "velocity is a capacity planning tool, not a productivity metric." Never convert them to hours, compare teams or rank people with them.
- **Prioritize on impact, urgency, effort, people and dependencies.** For 10–15 competing items, plot impact against effort with a colleague; where you disagree is the useful part.
- **Linear work (audit, cutover, compliance) is run linearly:** a clear end, one owner per task, checkpoints, a shared plan. "If a task needs multiple owners, decompose it further."
- **Working back from a fixed launch:** three months before, spikes, design and sign-off; two months, coding with QA from the start; one month, end-to-end and security tests, fixes, launch and rollback plans; after, results and retrospective.

## 4. Risks and dependencies

- **Write a risk as fact, size, action, owner, date.** *Only one engineer understands payment processing; if they are away in March we slip two weeks; weekly recorded walkthroughs, two more people able to support it by 30 June, owner Sam.*
- **Run a premortem when everyone has just agreed.** *It is six months later and this failed badly, although everyone did their best. What went wrong?* Write alone first, share, rank, assign mitigations. Ask what did go wrong, not what might.

| Risk | First move |
|---|---|
| New technology | One- or two-day prototype; check maintenance; compare with a boring option |
| Another engineering team | Talk engineer to engineer; offer to do the change; mock it; take it off the critical path; escalate last |
| Non-engineering team | Say what, why and the effect of no action; use a placeholder |
| Missing decision or context | Say exactly what you need and by when; do not start the part that depends on it |
| Unrealistic date | Rough breakdown first, so there is something to discuss → `stakeholders-and-pushback.md` |
| Too few people | How many projects the team can carry; which one to drop, and its cost |
| No idea how long | Separate known from unknown; timebox a spike |

- **Track dependencies in the same place as features, as dated handoffs:** "Team A must deliver a new API by February for Team B to switch in March." Get one contact per team.
- **If the owning team has no time, offer to do the work in their code under a written agreement.** → `templates/away-team-agreement.md`
- **Agree with each team how you will work together and until when:** building together, using their service, or being taught by them.
- **Agree the escalation path before you need it,** with response times.

## 5. Week to week

- **"you put your foot on the gas and you just go straight" is the wrong picture of driving.** Watch the road: what moves, what takes longer than expected, what nobody mentioned.
- **Vary your attention:** close during goals and design, light in the middle, close again near delivery.
- **Read tickets, code and dashboards before asking people.** "The worst micromanagers are those who constantly ask for information they could easily get themselves."
- **A small rhythm is enough:** Monday, where are we, what will we do about it this week, what needs a deeper change; Friday, "Did we do what we said we were going to do?" with something shown.
- **Test understanding:** ask each person what the project's goal is and why. Different answers mean the goal is unclear.
- **Repeat one filter question,** such as whether this helps ship the current goal. "When you’re tired of repeating yourself, your team is just starting to believe you."
- **Watch slow scope growth.** Count requests that were not in the original plan and say the number aloud. "The team needn’t reject changes out of hand—you simply need to be aware that they’re happening."
- **Raise an obstacle before you try heroics.** "Teams often fail because they overworked themselves on a feature that their product manager would have been willing to compromise on."
- **For a multi-team effort without reports:** one contact per team, the whole map shown to everyone, weekly review of key designs as an adviser. "Think consultant more than boss." On a slip: "I see we’re behind here—how can we adjust? Do you need help or can another milestone move?"
- **Pass credit down and take responsibility up:** "We underestimated the effort here—that’s on me; we have a plan to get back on track."

## 6. Status and slips

→ `templates/status-update.md`

- **Lead with the headline and what it means for the reader.** Leave out details that change nothing for them.
- **Send updates before anyone asks,** weekly, even when little moved: goal in one line, state, what changed, risks and actions, dates with your confidence. "When a stakeholder sees general progress all the time, it’s much easier to negotiate when a smaller set of items is off track."
- **Test:** "can someone outside your team explain what you’re working on and why?"
- **Beware the watermelon project,** green outside and red inside. Report "at risk" on the trend. "You have missed a communication opportunity if you wait until a project is way off track or at the missed date."
- **Say it the moment dates are affected, before you have the fix:** "We hit an unexpected issue with the integration that might affect the release date. We're working on a mitigation plan and will update you tomorrow".
- **When the cause is unknown,** say what you know, what you don't, your theories, and how you will test each.
- **Automated messages do not replace you.** "You should never expect an automated process to communicate for you."
- **Never share a number without its story:** what it measures and why it moved.
- **Collect status in writing.** A status meeting where people take turns talking to you serves your reassurance. → `running-design-discussions.md`

**When it slips, in this order**
1. Tell dependents early.
2. Find the cause: scope, surprise, estimate, people, another team.
3. Bring options: cut scope, move the date, simplify the design, do one part by hand, borrow people.
4. Record the decision and who took it.

Example: a third-party API is late two weeks before a launch that sales has already sold. Options: automate the minimum set, launch on a reduced API, run one feature by hand for a month.

**Adding people late** helps only if onboarding is short, the work splits cleanly, they know the domain, and they are few. "doubling the number of engineers won't cut the time to completion in half."

## 7. Stuck projects

**First find out which kind of stuck.** Read the real work, then talk to people. "A missed ship date isn’t the diagnosis; it’s the symptom."

| Kind of stuck | What helps |
|---|---|
| Another team is late | Misunderstanding, bad luck, or your first priority is their third. Talk live, ask for something smaller, offer to do part. If their work truly matters more, re-plan |
| Waiting for a decision | Make it easy: "Do you want X or do you want Y?" Explain the effect on what they care about and what is hard to reverse. Or proceed on a documented guess and tell the decider |
| One approval | That team has hundreds of requests. Small complete request, a week's notice, thanks |
| One person not delivering | Ask before judging; they may be lost or intimidated. Break it down, say why it matters, pair, set a go/no-go date, then ask the manager for help. "Your colleague won't learn to drive if you take the wheel." |
| Nobody owns it | Stop designing around the gap. Write a rollup: the known facts plus the conclusion nobody has said ("We won't have authentication until at least Q3.") |
| Too many opinions | Announce that you will hear everyone and then decide. No talk of implementation until the problem is agreed |
| Drift | "“Let’s align on this,” “We’ll circle back,” or “We’re still figuring out the details”" often mean that nobody wants to own the decision. Name an owner and a date |
| Two whys behind one what | One page: why, what, who, how, when. Ask everyone if it describes the work |
| Too much scope | Ship what the core needs; the rest later, based on usage. "Every feature made sense for the Brazilian market. Together, they delayed the launch indefinitely." |
| Hidden support work | Make all work visible for two weeks, then protect capacity |
| Endless discussion or tuning | "Why does this matter?" "How will we know it worked?" Ship something small |
| Half-done migration | The pushing team does the extra work and automates it; make the new way the default; show a graph only if it moves. (Mechanics: **refactoring**) |
| You don't know how | State the problem, look for prior art, make it smaller, ask |

- **Asking for help is part of the job.** "if you're stuck and need help, the biggest failure is not asking for it".
- **Escalate without blame.** "It means holding a polite conversation with someone who has the power to help, and trying to solve a problem together." Use what you need, why, and what is not happening.
- **Restart with the smallest direction that works:** "one outcome, one not-doing list, and six weeks." Agree it with your manager and PM. For a team that lost the thread, run a 75–90 minute session: what are we solving, for whom, what is done, what are we not doing, who owns each open question.
- **Tired team, bad final stretch:** put the few worst problems on one visible board and work only on those.
- **Inheriting a troubled project:** do not blame the previous lead. Compare the written requirements with what people ask for now, ask the earlier team what they learned, and renegotiate dates early, with your manager, while people still expect changes from someone new. Contempt shows: "Your bedside manner signals to the patient that they will die."
- **Helping someone else's project:** no "seagull management", meaning a hack from above and a fast exit.

## 8. Changing direction and cancelling

- **Price the change.** Estimate the new work with the engineers, then ask what leaves the plan. "If the changes add significant risk to the project, necessitate a bunch of new planning, or simply require a lot of additional work, be clear about the cost of those changes."
- **Explain it the same day:** what stays, what changes, why, what waits. "Unexplained change erodes trust faster than bad news delivered clearly."
- **Give people a landing:** "time to get to a good stopping point, document where they left off, and then check it into a repository."
- **Decide with these questions:** "Are we going to stop or continue? What are the costs of each? How much do we risk if we continue? What do we forever lose if we stop? Is now the time to decide?"
- **Cancel when it cannot work or is done enough,** and write it up: "That didn't work. It's OK. Here's what we learned."
- **If it is cancelled above you:** tell the team yourself, reason first, before the general email. Allow anger. Ask for time to finish and stabilize. Make sure people's work is recorded, above all for someone near a promotion.
- **Do not know if it still lives? Ask the sponsor,** then relaunch it openly or close it.

## 9. Finishing

- **Launch is not the goal.** "Celebrate landings, not launches". Users must know it exists, find it and get the result.
- **Near the end return to detail:** missing pieces, testing, launch plan, rollback plan. Decide where "good enough" is, publish it, cut below it.
- **Watch for a false finish:** code complete but unusable, or on a temporary base. "there's no such thing as a temporary solution".
- **Final update, soon after:** why people should care, result or expected result, contributors by name, links. Ask the PM to check it for a missing name.
- **Hand over with a warranty period,** 30 to 90 days in which you still support it.
- **Celebrate during work hours,** in a form remote people and carers can join.
- **Check later whether the reason was true:** "Was it true that the team moved faster after you rewrote that system?"
- **Praise the disaster that did not happen.** "No one celebrates when nothing happens."

## 10. Retrospectives

→ `templates/retrospective.md`

- **Every few weeks and mid-project,** not only at the end. Never skip it because you are busy.
- **One to three actions, each specific, with an owner and a date, on the normal board.** "It’s better to fully solve one problem than half-solve five problems." Bad: "Communicate better". Good: "Set up a 15-minute daily sync between frontend and backend teams to share progress".
- **Open with the last one's actions:** done? If not, carry forward or drop.
- **For a cause outside the team, the action is who raises it, and where.**
- **End with something changed:** a template, a check, a practice. "In our fury to fix, we forgot to finish."
- **For a sensitive failure, collect views in private first.** Invert when the group is stuck: *How would we make sure this team never works?*

## 11. Deadlines and overtime

One view accepts a hard final push led from the front; the stronger evidence and most experience is against anything longer.

**Apply:**
- Cut scope first, then move the date. Cut features too: "If you give only on matters of technical quality, you’ll just slow down the team after the project is launched".
- "Overtime is like sprinting: It makes some sense for the last hundred yards of the marathon for those with any energy left, but if you start sprinting in the first mile, you’re just wasting time."
- Count overtime as added people and say so to stakeholders.
- Extended overtime splits a team into those who can and those who cannot. → `examples/worked-scenarios.md`
- If a short push is unavoidable: explain who depends on it, make it voluntary, share shifts, be there yourself, give time back.
- Give the real reason and owner of every date. "What’s never going to help, however, is a phony deadline."
