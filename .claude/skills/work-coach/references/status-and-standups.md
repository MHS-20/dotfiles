# Status updates and standups

Contents: 1 Why it matters · 2 What a good update contains · 3 Standups · 4 Weekly updates to your manager · 5 Bad news and being late · 6 Channels · 7 Remote and async · 8 Commitments and reliability

## 1. Why it matters

- **Perception counts as much as reality.** Being seen as someone who "gets things done" needs both pragmatic delivery and communicating "progress, roadblocks faced, solutions to roadblocks, and the complexity of the work." [SWEG ch. 11]
- **If your manager keeps asking "how's it going?", you aren't updating them.** "If you only focus on your code… you render them effectively blind." Their options are to assume (wrong), ask everyone (interrupts flow), or read the tracker (right). [SSSE ch. 7–8]
- **"No surprises."** Keep your manager in the loop before they hear it elsewhere. [SDCH ch. 10; SWEG ch. 2]
- You're judged "by the amount, accuracy, and timeliness of your information." [SDCH ch. 12]

## 2. What a good update contains

**What happened, why it matters, what's next, and what you need,** with the outcome and the evidence. [SDCH ch. 10; SWEG ch. 11; OYTC ch. 12]

Weak: "Last week, I came across a challenging edge case for our planned backend migration. I worked with another team to fix it. It took a bit longer than expected, but it's now done."

Strong (adapted from SWEG ch. 11): "While validating the migration script, shadow outputs differed for ~2% of payment requests. Cause: the new currency service was missing Brazil and a few other countries, so we'd have overcharged those customers. I worked with the currency team to add them plus an alert for unknown currencies, reviewed their change, and added two integration tests. Shadow and prod have matched 100% for 4 days; we're ready to migrate."

- **Answer the reader's next questions.** For an outage: "The build server is down. The cause is under investigation, and we hope to have it online in an hour. In the meantime, you can continue checking in code, and builds will resume when the server is online." [OYTC ch. 12]
- **Inform, don't boast, when you over-deliver.** Not "I also created a utility", but why you built it, how it generalizes, and a link to the docs. [SWEG ch. 11]
- **Distill and give your opinion,** not raw data. "What exactly are you doing other than moving data from point A to point B?" [SDCH ch. 10]
- **Never write "swamped".** It tells the reader nothing. Say what you're doing and what slips. [SDCH ch. 12]
- **Be honest about percent-done.** "90 percent complete" during the last 50% is "scandalous duplicity". [CC ch. 33]

## 3. Standups

- **Say yesterday, today, and blockers in one breath, and prepare it.** The best engineer "always had a written version of exactly what he was going to say." [SSSE ch. 7; SDLM ch. 10]
- **Say "I'm stuck on X" explicitly.** A blocker you hide in standup becomes a missed date. [ESE ch. 11; SWEG ch. 11]
- **Take details offline** and offer to: "Happy to go deeper after standup." [SSSE ch. 7]
- **Keep the tracker current.** Move the card and comment when blocked. "It takes you a minute to do, and your manager will love you for it." [SSSE ch. 7]

## 4. Weekly updates to your manager

- **Before each 1:1, send what you accomplished this week and what problems you hit.** [CTC ch. 16]
- **Or send an unsolicited Friday report built from a daily log.** Frame the first one as making your manager's job easier. It doubles as brag-doc material. [SDLM ch. 9]
- **Adapt to your manager's style.** "Mechanic" managers want an agenda and predictable order: "You tell them what to expect, deliver, and then confirm the delivery." "Organic" managers want discussion. Some want daily detail, others only major events. [SDCH ch. 10; ESE ch. 4]
- **Write a factual note when you finish something significant:** "Deployed the new caching mechanism today—seeing approximately 40% reduction in load on the database." [ESE ch. 5]

## 5. Bad news and being late

- **Tell people as soon as you know a date is at risk, with a mitigation plan.** Being reliable means "who doesn't need chasing up on commitments". [SWEG ch. 2; ESE ch. 4]
- **Offer trade-offs, not just the delay:** cut scope, a short-term hack with a planned proper fix, or ask another team or vendor. [SWEG ch. 11]
- **Rehearse the bad news first:** "Does your excuse sound reasonable, or stupid?… Before you go and tell them the bad news, is there anything else you can try?" Then "provide options, don't make lame excuses." [PP Tip 4]
- **Never give an excuse or blame someone else,** even when it's true ("it's Antonio's fault" reads as spin). Know why it slipped and say that. [SDCH ch. 12; PP Topic 2]
- **When you don't know:** "I don't know, but I will know tomorrow." / "I don't know—but I'll find out." [SDCH ch. 12; PP Topic 2]
- **When blindsided in a meeting:** acknowledge it, admit you don't know, state concrete steps to find out, and give a reasonable deadline. Don't spin. [SDCH ch. 38]
- **Script for missing a commitment:** "I can't deliver what we originally agreed to, but I've come up with three scenarios I feel we can achieve, given where we are right now." [OYTC ch. 10]
- **Use time data for trade-offs:** "I know the meeting ran long, but that means I'm either going to have to cut coding time back by half an hour, or skip the standup this afternoon. What works best for you?" [OYTC ch. 7]
- **Say up front when you can't take part,** not after everyone's on the hook. [OYTC ch. 16]
- **Raise slow drift you notice:** scope added without re-estimating, assumptions left until last, "most project overruns happen a day at a time". [PP Tip 7; SSSE ch. 8]

## 6. Channels

| Message | Channel |
|---|---|
| Urgent blocker, build broken | direct message [SSSE ch. 8] |
| Delay or question on a task | comment in the tracker, where context lives [SSSE ch. 8] |
| Improvement idea | email or doc, maybe a short presentation [SSSE ch. 8] |
| Decision made in chat | write it down somewhere persistent [ESE ch. 11] |
| Sensitive or conflict | video call or in person [ESE ch. 11; SWEG ch. 2] |

- **Acknowledge every request, even with "I'll get back to you later."** [PP Topic 7]

## 7. Remote and async

- **Over-communicate.** "In an office, a manager might see you struggling… remotely, they won't unless you tell them." Post short status lines ("Finished API integration, starting on UI now"). [ESE ch. 11]
- **Do async standups** (did / will do / blockers) and publish your working and overlap hours. [ESE ch. 11]
- **Announce when you're away:** "I'll be offline this afternoon for personal reasons, but I'll catch up tonight." [ESE ch. 11]
- **Be reachable during working hours.** Reply promptly on sync teams, and within your working day on async ones. [SSSE ch. 7; OYTC ch. 2, 8]

## 8. Commitments and reliability

- **Deliver what you agree on, by the date, or say so in advance.** It can be better to not make commitments you're unsure you can deliver. [SWEG ch. 2; OYTC ch. 6]
- **Under-promise, over-deliver, over-communicate.** [SWEG ch. 11]
- **A reputation "takes years of work to develop and a single missed key responsibility to destroy."** Track every small commitment. [SDCH ch. 2]
