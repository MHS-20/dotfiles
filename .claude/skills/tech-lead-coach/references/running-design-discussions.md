# Running design discussions and decisions

Contents: 1 Is a discussion needed · 2 Who decides · 3 Before the meeting · 4 A 45-minute design review · 5 Getting every view · 6 Disagreement · 7 Closing so that it holds · 8 After the decision · 9 Written proposals (RFC) · 10 Meetings in general · 11 Remote and mixed rooms · 12 When you are only a participant

Text in double quotes is quoted word for word. Text in *italics* is suggested wording. What to choose and what an ADR contains: **design-decisions**. This file covers how the group gets there.

## 1. Is a discussion needed

| Situation | Do |
|---|---|
| Local change without effects elsewhere | Implement it |
| Known problem, needs expertise | Two or three experts; share the result with everyone who builds it |
| Unknowns, many parties affected | Group session with the decider in the room |
| Already decided | Say so. Do not stage a discussion |
| Cheap to undo | Pick, try, look at it on a set date |
| Hard to undo | Spend the group's energy here |
| Details that code would settle | Stop talking and prototype |
| Two people in open conflict | Talk to each alone first |
| Earlier sessions led to nothing | Find out why before booking another |

- "The more you stand to lose, the more up-front analysis you should do when making a decision."
- **No decision is also a decision:** it keeps things as they are. Postponing is fine with a date and a reason.

## 2. Who decides

- **Sort every decision and say which it is:** mine, delegated to someone with more expertise, or the whole team's. Then announce the outcome.
- **Name one decider.** Not the brightest or the most senior by default: "when it comes down to the commitment, is he the guy? No? OK, who is?" The person with the most information is often best.
- **Publish rights by category.** Example for libraries: special-purpose, the developer decides; general-purpose, the developer proposes and the lead approves; frameworks, the lead decides with the team's input.
- **Match the method:**

| Method | When | Cost |
|---|---|---|
| One person decides | Small, urgent, or a deadlock | Loses knowledge and ownership |
| One decides after consulting | Most design decisions | Needs honest consulting |
| Vote | Equal stakes, low importance | "If 40% disagrees with what was chosen, we have a majority and a problem." |
| Consent: can everyone support it? | Large, long-lived, needs everyone | Slow; can be blocked |

- **Say what you are offering:** an *idea* (happy to drop it), a *suggestion* (I lean this way, other views welcome), a *proposal* (worked out; serious objections can change it), or a *command* (decided; here is what it means). Presenting a command as a suggestion costs more goodwill than the command.
  - A clean command: "I want to improve the homogeneity in the codebase. We’ll start using the formatter xyz. I want to avoid endless discussions on what the best settings are, so we’ll use the default settings." Then the review date, and "Is there anything you need to go along with this decision?"
- **Combine:** set the limits yourself, let the team choose inside them.

**Consensus or one decider?** Views run from facilitating until everyone agrees to one owner with final say. They agree on more than it seems: input wide, one named decider, commitment checked, objections recorded. **Apply:** aim for consent. Say at the start who decides if time runs out. "Attempting to achieve 100% consensus can also be harmful."

**Do not hide behind a vote.** If you know a teammate's project will be dropped, tell them yourself first.

## 3. Before the meeting

- **Write the problem, not the solution.** "“Should we use EventSourcing?” isn’t a good problem statement."
- **State the frame:** constraints, what must be decided today, what is out of scope, who decides.
- **At least two real alternatives plus doing nothing.** Three or more prevent two camps.
- **Agree on the criteria first:** which matters most, performance, cost, availability, time, maintainability? Rank them.
- **Design principles agreed in advance settle many arguments** without anyone's rank.
- **Ask who is absent:** support, operations, testers, and users unlike the people in the room, such as someone with a disability.
- **Find the missing fact.** If a clairvoyant would answer one question, which would you ask? Go and get that.
- **Talk to people one to one beforehand.** Ask who has a competing idea, who has been hurt by an earlier attempt, who can block. "Don't call for a vote until you know you have the votes". This is for hearing objections early and it must be able to change your proposal; otherwise it is only lobbying.
- **Invite those who build it, those affected and the decider.** About seven. Tell others they will get the notes.
- **Title with the outcome:** "Define delivery strategy for X", not "Talk about X".
- **Send the document days ahead** and give people who think slowly their question in advance.
- **Name a facilitator and a note-taker, two different people.** If you own the proposal, ask someone else to run it.
- **Interview an insider if you don't know the group:** any open conflict, why now, what happened last time?

## 4. A 45-minute design review

| Minutes | What |
|---|---|
| 0–5 | Outcome, who decides, how. Each person: one line on what matters most to them today |
| 5–12 | Read in silence, write comments |
| 12–20 | Clarifying questions only. "What do you mean by X?" |
| 20–35 | The two or three points with the most disagreement. Draw it |
| 35–40 | Decide, or name what is missing, who gets it, by when |
| 40–45 | Commitment round, actions read aloud |

- **The most senior person speaks last,** you included. "because you’re the leader, your team is going to be less likely to contradict your idea".
- **Go first only** to set the frame or launch a new idea, and label it as an idea.
- **Should a lead take a side?** One view: yes, with reasons, not as a "disinterested arbiter". Another: stay neutral while facilitating. **Apply:** collect the others' views, then give yours openly. *I'll step out of the facilitator role for a minute. I prefer B, because of on-call load.*
- **Visualize.** "This technique also shifts the focus from the person to the model." Name options A and B, not after their authors.
- **Same words, different meanings** are the most common block. Keep a small glossary.
- **Park side topics visibly.** Bring drift back: "How is this helping us reach our goal?"
- **Five minutes of confusion is the signal to draw.**
- **A name takes twenty minutes and the failure mode none?** Say it and go to the hard topic. Sometimes the name does hide two concepts.
- **Useful questions:**
  - "What potential negative effects might arise elsewhere in the system as a result of this decision?"
  - "What happens if we don't change this?"
  - *What will support or on-call feel first?*
- **Finished early? Give the time back.** Out of reach? Stop and plan how to finish.

## 5. Getting every view

- **Write first, talk second.** Everyone notes their view before anyone speaks. This also blocks anchoring on the first idea and following the majority.
- **Ask for the disagreement, never for agreement.** After "So, we can all agree these are the most logical boundaries, right?" people went and built something else. Ask instead:
  - "What concerns do you have about this approach?"
  - "If you had to argue against this, what would you say?"
  - "Would anyone like to offer a different perspective?"
- **Protect a lone view with two questions:** "Who can somewhat relate to this?" and "Who sees it differently?" "Partly" is the word that lets others join.
- **Quiet people.** One view: ask them by name, since some speak only when asked. Another: "Whatever you do, never put the spotlight on an individual." **Apply:** ask the group, use writing, and talk to them before or after. Call on someone by name only if you agreed it beforehand, or to return an interrupted turn: "Maria, I think you were saying something on this topic before?"
- **Loud people.** "Let's listen to everyone's ideas." Then speak with them alone, and ask for their help.
- **An idea ignored from one person and praised from another:** give it back to its owner by name.
- **Ask the basic question yourself:** "Can you explain that concept again? I’m not following."
- **Never call an idea stupid.** After that "none of the other developers will dare say anything."
- **Silence.** "When everyone always agrees or, worse, no one speaks up at all, that's when you should worry."
- **Hesitation to decide** can mean it is not safe to speak or that deciding always brings more work. Ask about it.

**Say what you see, to the group:** a neutral fact, a pause of up to a minute, no solution. "I notice some of you have already started enforcing the timeline, while others in the group are still in the process of writing." If nothing comes: "Does what I just said resonate with you?"

**Biases and what to change**

| Sign | Change |
|---|---|
| First number or design pulls all others | Write alone first |
| All follow the majority | Collect votes at the same time |
| Proof is gathered only for one side | Ask which evidence would change their mind |
| The first design wins because it was easy | Sketch a second before judging |
| Attachment to what we built | Name what people fear losing; "it’s okay to throw your model away when needed." |
| Only additions are proposed | Ask what can be removed |
| The rumour everyone has heard | Ask for the source |

## 6. Disagreement

- **Treat it as normal and keep it on the work.** The turn to watch for is who is right rather than what is right.
- **Restate before you answer:** "So your concern is that this approach won’t scale beyond 10,000 users; is that right?"
- **Ask why someone hates an option.** Often it is one bad project years ago.
- **Agree on the need before the solution.** "Does everyone agree on the problem and why it’s valuable?"

**A repeated argument between two people**
1. Facts: "how much change is there to those assignment algorithms?"
2. Walk through a failure case for each option.
3. State what both accept: "Can we all agree that…"
4. Ask which quality matters more here, and ask the product owner in their terms.
5. Give the losing side what it really needs, if that is cheap.
6. Write it down.

**More tools**
- One shared page with both views, and two questions: “what convinced you?” and “why does it matter that we do that?”
- Swap sides: each argues for the other's option.
- Prototype both for a day and measure. "demonstration defeats discussion."
- Let the doubter test their option against the blocking criterion.
- Return after a break or the next day.

**It gets heated:** "OK, pause! I see we all care deeply about this. How could we move forward from here?" Do not decide angry. If it turned personal, step in at once; afterwards see each person alone. → `team-health.md`

**Still no agreement**
1. Say what is agreed and what is not.
2. The named decider decides, with reasons: "We’re choosing this approach because speed to market is more important than perfect scalability right now."
3. If the decider is outside, bring both options, the trade-off and your recommendation together, with the other person present.
4. Never settle it with the title: "Given that I’m the tech lead for this application, I want you to split that functionality" started a worse argument.

**When you are the one who should yield:** "is their direction wrong, or is it just different?" "be wary of fighting for a marginally better path at the cost of not making a decision at all". Hold out for real danger: security, data loss, law, safety.

**The argument has no end because both sides are right** (speed and stability, freedom and uniformity)? It is a tension to manage and not a choice. Draw both poles, list what each gives and what too much of it costs, and agree the early sign that you have gone too far to one side.

**A tempting new technology:** ask for the business reason and full cost (training, second pipeline, hiring, on-call). Let the written process test it rather than your veto. Say yes if the case is good.

## 7. Closing so that it holds

- **Ask what people need, not if they agree:** "We’re going with this decision, so what do you need to go along with it?" Needs are usually practical: a check-in, documentation, the concern written down.
- **For a large group:** "Can anyone not live with choice A?"
- **Commitment round.** Each says it in their own words: "What did we decide, and what does it mean for my team’s work this quarter?" If the answers differ, you are not finished.
- **Record the objection and the trigger:** "Sarah has raised concerns about scalability. We’re proceeding with this approach because we need to ship quickly, but we’ll revisit if user growth exceeds projections." Put a number on the trigger. → `templates/decision-log.md`
- **Read the actions aloud:** "Ana will work on X. John will review Y." Misunderstandings surface there.
- **The holdout:** "I see your concerns, and the team is aware of them too… what would it take for you to get on board?" Mean it as a question.
- **Disagree and commit needs the first half.** It is misused "when someone forces a commitment in the absence of agreement."
- **Before you announce, list the consequences,** and find a fix for each drawback you can. Some you accept.
- **After a big plan everyone likes, run a premortem.** → `leading-projects.md` §4

## 8. After the decision

- **Send notes the same day** to those present and those affected: what, why, rejected options, objections, who does what. People fill a gap with the worst version.
- **Explain how it was decided,** not only what.
- **Walk the important absentees through it.** They find errors, too.
- **Hallway reversals:** first ask why they did not say it in the meeting. Then: "If you have new information that changes it, let’s discuss it with the whole team."
- **A topic that keeps returning** means missing support or understanding, not bad will.
- **Passive disagreement** shows as slow work or late objections. Ask directly.
- **Hold it long enough to see results.** Reopen on new information or the trigger, not for every doubt.
- **Judge the decision by what was known,** not by how it turned out.
- **If it was wrong, say so:** "This approach didn't work as I hoped, and it's caused these delays. Here's what we've learned, and this is how we're addressing it."
- **Say when someone's input changed the plan.** Nothing brings more input.

## 9. Written proposals (RFC)

- **When:** a new service, a public interface, a new language, framework or store, a change that affects others. Not feature details.
- **The main gain is a named owner:** "“This idea belongs to Ana,” or “Jamal owns this decision.”"
- **Rules that work:** two pages plus appendix; a comment deadline in the calendar; comment or say you have read it; no voting; the author answers every comment, including those that "will not be addressed according to their judgment"; one named approver; short track for urgent cases.
- **Reviewers live with the result.** Not a fixed board: "There’s nothing more demoralizing than having someone from a completely unrelated area veto a project."
- **An advice forum, not a gate.**
- **Bring juniors in:** one who "must ask at least one question".
- **A rejected internal option:** send the document to its owners before they find it.
- **Review the process after three months.** Stalled, too long, people afraid? Change it.
- **Limit early work to what can be undone,** or the review becomes a formality.

## 10. Meetings in general

→ `templates/team-meeting-agenda.md`

- **Needed only if people must think together.** If they take turns talking to you, "this is not a meeting at all; it’s a ceremony". Milestones, welcomes and thanks are fine reasons for a ceremony.
- **No agenda, no meeting.** Outcome and organizer in the invite.
- **Around seven people.** Others read the notes.
- **Runner and note-taker are two roles.** Taking notes is open to anyone, and it should rotate. It must not always fall to the same junior or the same woman.
- **A team meeting** has a few numbers the team owns, topics from the team, and ten minutes for rumours and questions. If nobody adds topics for three months, stop it.
- **Watch the room.** If half are on their laptops, end it or change it.
- **Come prepared, start on time, stay.**
- **"What are you talking about in that meeting that can’t be shared?"** Share the notes with affected teams after removing personal matters.
- **Brainstorm** with six people at most, many ideas, no judging until later.
- **Rotate the facilitator.** It is one of the cheapest leadership exercises.

## 11. Remote and mixed rooms

- **One remote, all remote:** everybody on their own laptop, or the room excludes the others.
- If a mixed room is unavoidable: set it up five minutes early, check sound, name one person in the room who watches for remote people, and close the call last.
- **After "anything to add?" wait several seconds.** The delay eats every gap.
- Not in the corridor: "casual office discussion and decision-making that excludes remote workers."
- **Shorter, with a break each hour.** Start with something on the board; an empty one paralyses.
- Rotate the time when zones differ, and leave time for written comments.
- Cameras: agree as a team and accept exceptions without reasons.

## 12. When you are only a participant

- **Say your need, not their fault:** "Hey, I feel a bit hesitant to start because I don’t know who’s who and what everyone’s expectation is from today. Does anyone else feel similarly?"
- **Draw what you hear** and ask what the picture raises. "people might start noticing you as the person who always asks the most insightful questions".
- **Support someone alone:** "Is there anyone who can relate to what person X just said?"
- **Offer to take notes, and end with the decisions read back.**
- **Give a view as a view.** "I think we should use the latest version of the framework.", not a question that hides it. If unsure, say how sure you are.
- **Contradict someone senior** by first showing you understand their reasons, then where yours lead elsewhere.
- **Offer to facilitate.** "anyone in any organization can step into the role of a facilitator if they choose to".
