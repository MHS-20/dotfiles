# Ownership and working independently

## Getting a task
Before coding, confirm in writing (ticket comment or Slack):
- The customer/problem and why now.
- What done means: "the biggest root cause is failing to accurately define the end state at the beginning." Include tests, deploy, alarms, docs.
- Constraints, dependencies, and who else is affected.
- Your rough plan and an honest estimate; for anything over ~3 days, a short design note reviewed by a senior.
"Here's my understanding: … Plan: … ETA Fri. Anything I'm missing?" is the highest-leverage message a junior sends.

## Ask or dig?
| Signal | Do |
|---|---|
| Reversible, local, in your code | Decide, note the decision in the CR/ticket |
| Team convention you can't infer | Ask (team channel) |
| Prod data, deploy outside the normal pipeline, permissions, security, cost, public API or schema, another team's system | Ask first, always |
| Stuck 30–60 min with no new hypothesis | Ask with homework |
| Someone is blocked on you | Ask sooner |
| Requirement ambiguity | Ask the requester and propose a default ("I'll assume X unless you say otherwise by EOD") |

The "propose a default" pattern is Bias for Action and Earn Trust together: you move, and they can still steer.

## Two-way and one-way doors
- "Some decisions are consequential and irreversible or nearly irreversible—one-way doors—and these decisions must be made methodically, carefully, slowly, with great deliberation and consultation. … But most decisions aren't like that—they are changeable, reversible—they're two-way doors."
- "A two-way door, you walk through and can see what you find, and if you don't like it, you can walk right back through the door" / "Why would we need anything more than the lightest weight approval process for those two-way doors?"
- Don't over-process: using the heavy process on reversible choices leads to "slowness, unthoughtful risk aversion, failure to experiment sufficiently". And "junior executives modeling senior executives in their decision making … may not take into account the fact that there are different types of decisions."
- For one-way doors: "analyze it five different ways. Be careful, because that is where slow is smooth and smooth is fast."
- How much information: "most decisions should probably be made with somewhere around 70 percent of the information you wish you had. If you wait for 90 percent, in most cases, you're probably being slow." Note what would change your mind.
- Make being wrong cheap (feature flags, canaries, easy rollback): "If you're good at course correcting, being wrong may be less costly than you think, whereas being slow is going to be expensive for sure."
- Prefer a small experiment to long debate: "A month of development and quick testing that results in fact-based feedback is typically worth months of analysis and executive hunches."
- Some reversible defaults: a library choice, internal naming, a config default behind a flag. Usually one-way: schema changes, public APIs, data deletion, security boundaries.

## Working independently without going dark
- Break the task into milestones you can show (CR, doc, demo).
- Share a draft at ~30% (design note or skeleton CR) so direction errors are caught early.
- Update without being asked: standup daily, plus a thread update at each milestone or every 2–3 days on longer work.
- Track your own commitments (a list of "I said I'd…"). Close each one explicitly.
- Add metrics and alarms in the first CRs of a feature: "You must embed real-time metrics from the very start of a program because they are nearly impossible to retrofit." Emit fine-grained data: "You can always summarize and aggregate data, but you can't go back and derive more detail from a data set." Aim for a dashboard that answers "Did my customers have a good day today?"
- Set goals in inputs you control: "Focus on input metrics—metrics more within the control of the team, than output metrics, like revenue." "Input metrics measure things that, done right, bring about the desired results in your output metrics."
- If you build something others use, make it self-service: "Someone using or wanting to use your process should be able to discover, contract, implement, manage, and optimize utilizing your service without talking to you."
- "Don't let simple things be hard things."

## Dependencies
"It is not OK to fail because of a breakdown of dependencies." When something slips because of one, "you must be able to say, "I did these things to manage my dependencies. I went above and beyond the reasonable in my efforts to manage them.""

The playbook:
"1. Whenever possible, take over the dependencies so you don't have to rely on someone else. 2. If that is impossible, negotiate and manage unambiguous and clear commitments from others. 3. Create hedges wherever possible. For every dependency, devise a fallback plan".
CAVEAT for an SDE-I: "take over" means work you're allowed to do (a script, a mock, a change in your own service), never patching another team's system or data behind their back.

Blocked by another team:
1. Read their wiki/runbook/FAQ; search their ticket queue for duplicates.
2. Cut a ticket to their queue with what you need, why, impact, by when, and what you tried. Link it in their channel with a short note.
3. Get the commitment in writing, with a date ("trust and verify").
4. Follow up after the stated SLA or ~2 business days.
5. If they can't commit and it threatens a date → your manager, with the ticket link. Meanwhile, work on another part (mock the dependency).

"Somewhere between the janitor and the CEO, reasons stop mattering." CAVEAT: as an SDE-I, reasons still matter, but bring them early with options, not at the deadline as an excuse.

## Mistakes and root causes
1. Mitigate first (rollback is a two-way door: take it; tell on-call/your lead immediately if prod).
2. Tell people early and plainly: "I caused X by Y. Impact: Z. Mitigated at T. Following up with root cause."
3. Don't announce a root cause too early: "the probability you're actually looking at the actual root cause of the problem in the initial 24 hours is pretty close to zero". Say "suspected".
4. Five Whys, including your own part: ask "Why did this happen" or "Why did I allow this to affect my business" five times. When the chain stops at another team ("The service we were calling did not meet their service SLA"), keep going: "this leads us to simply put accountability on someone else. What is our accountability?" until you reach something like "I need to engineer my technology service to gracefully handle any condition that it might be required to address. Now, how do we build that?"
5. Fix the class, not the instance: "when you fix it, you're not just fixing it for that one customer. You're fixing it for every customer". And remove the source: "why are you cleaning? Why don't you eliminate the source of dirt?"
6. Bigger incidents get a formal COE/postmortem (see **devops-sre**): blameless, but you own your part.

Hiding or downplaying a mistake costs far more trust than the mistake. What leaders want to hear when something isn't working: "We don't think it's going to work; let's try something else." But "fail fast" is no excuse for bugs you should have caught: "Your job is to make sure your team understands the difference between a failure that drives learning and a failure of execution."

## Process and mechanisms
- "Good intentions don't work. Mechanisms do." "people already had good intentions when the problems cropped up in the first place." When something keeps going wrong, propose a mechanism: an alarm, a lint, a checklist in the CR template, a script.
- Never defend a bad outcome with process: "It's not that rare to hear a junior leader defend a bad outcome with something like, 'Well, we followed the process.' A more experienced leader will use it as an opportunity to investigate and improve the process. The process is not the thing." Fix the runbook.
- "It's always worth asking, do we own the process or does the process own us?"
- Signs of bureaucracy, worth raising: "When the rules can't be explained; when they don't favor the customer; … when you can't get an answer to a reasonable question; when there is no service-level agreement or guaranteed response time built into the process; or when the rules simply don't make sense".

## Security is yours
"As a business leader, you don't get to pass the hot potato to someone else. You own it." "Security is not a role." "think about a security problem as just another defect." → triage, fix, root-cause like any bug; AppSec advises, you own (see **security-audit**).

## On-call and tickets as a new SDE
- Shadow first; ask for the runbook; follow it; improve it when it's wrong.
- Acknowledge pages fast; when out of your depth, escalate per the escalation policy without hesitation. That is expected, not weakness.
- Update the ticket as you go (what you checked, what you found) so the next person doesn't repeat work.
