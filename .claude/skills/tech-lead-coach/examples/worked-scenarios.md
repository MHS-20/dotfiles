# Worked scenarios

Each shows the situation, the coached actions and the words. Names and messages are invented unless in double quotes.

Contents: 1 A project with no driver · 2 Leading a former peer who wanted the role · 3 Two people, two amounts of control · 4 Overtime splits the team · 5 Design deadlock · 6 A sold date and a late dependency · 7 The strong engineer everyone avoids · 8 A new top priority on Tuesday · 9 The holdout · 10 A struggling teammate · 11 A practice nobody asked for · 12 First intern

## 1. A project with no driver

**Situation:** five engineers, a shared goal, no lead. Three weeks of pleasant meetings and no decisions. You are the most junior.

**Coach:**
1. Don't claim the title. Take the job that is missing: write down what is known.
2. One page: goal, open decisions, who could own each, next date. Post it and ask for corrections.
3. Ask the manager to name one driver. Offer yourself for the coordination if you want it.
4. Until then, end each meeting by reading out decisions and names.

**Message to the group:**
> I tried to write down where we are, because I had lost track. Three decisions look open: storage, who owns the import, and the launch date. I put a name next to each as a guess, please correct them. Can we settle the first one tomorrow in 20 minutes?

**To the manager:**
> The migration has five contributors and no one who drives it. Two decisions have been open for three weeks. Could you name someone? I'm happy to do the coordination, with Lena deciding on the design.

→ `leading-projects.md` §7, `becoming-a-lead.md` §2

## 2. Leading a former peer who wanted the role

**Situation:** you became lead. Marco, more experienced, applied too. He now answers in one word.

**Coach:**
1. Make sure the manager has told him, with reasons, before you speak.
2. Talk in the first week, alone. Name it once, briefly. No apology for having the role.
3. Ask what he wants to own and give him real decision rights there.
4. Consult him before big technical choices, and decide yourself when it is yours.
5. If he works against decisions, speak about the behavior, soon.

**Words:**
> You applied as well, and I imagine this is not a great week. I don't need you to be happy about it. You know the payment code better than I do, and I'd like you to own its design, with the last word on it. What would make this work for you? And what should I not do?

→ `becoming-a-lead.md` §5

## 3. Two people, two amounts of control

**Situation:** Sanjay is new to the area and you ask for updates twice a day. Beth has shipped three such projects and hears nothing from you until the demo, which misses the point.

**Coach:**
1. The amount of control belongs to the task and the person's experience with it. Both got the wrong amount.
2. *Sanjay:* agree the goal, two checkpoints a week and what triggers a call. Stop the rest. Say why it changes.
3. *Beth:* freedom in the how still needs a clear what. Rewrite the goal together, show work in progress in the middle.
4. Ask both after a month whether it is too much or too little.

**To Sanjay:**
> I've been checking on you too often. From now on: Tuesday and Friday, ten minutes, you show me what runs. In between I stay away. Call me if you're stuck for more than two hours or if the interface has to change.

**To Beth:**
> I gave you too little: I assumed that you knew support was the user, and never said so. Can we spend 20 minutes on the goal, and look at a rough version on the 10th?

→ `delegation.md` §5, §6

## 4. Overtime splits the team

**Situation:** two months of long weeks before a launch. Allen, a single parent, leaves at 5:15 every day. Someone says: "I’m getting pretty sick of carrying Allen."

**Coach:**
1. The problem is the plan and not Allen. Working normal hours is not a failure.
2. Answer in the moment, without telling his private reasons.
3. Look at the overtime itself: what is it for, does it still produce anything, whom does it protect?
4. Go to the PM and the manager with a smaller scope or a later date.
5. Give time back. In the retrospective find out how it began.

**In the moment:**
> Allen works the hours we all agreed to. The rest of us have been working too many, and that is on the plan. I'm taking it up today.

**To the PM and manager:**
> We've worked about 55 hours a week since October. Bugs found in test doubled in the last two weeks, and the team is starting to turn on each other. I propose we launch on the 14th without bulk edit and the second language, and go back to normal hours from Monday. If both must be in, the honest date is 4 February. Which do you prefer?

→ `leading-projects.md` §11, `team-health.md` §9

## 5. Design deadlock

**Situation:** third meeting on whether to split a service. Two seniors repeat themselves, the others look at their laptops.

**Coach:**
1. Stop the round. See each of them alone: what are you afraid will happen?
2. Next session: one page, three options including *do nothing*, criteria ranked first with the PM.
3. Everyone writes before anyone speaks. You speak last.
4. Walk one failure through each option.
5. Announced at the start: if there is no agreement by 11:40, the owner of the service decides.
6. Record the objection with a number that reopens the topic.

**Opening:**
> We've had two rounds without a decision. Today we leave with one. If we don't agree by 11:40, Ravi decides, since his team runs it at night. First, five minutes in silence: write down which option you'd choose and what worries you most about it.

**Closing:**
> We keep one service. Lena's concern is deploy time. If a deploy takes longer than 20 minutes for two weeks running, we open this again. Lena, what do you need to go along with it?

→ `running-design-discussions.md` §4 to §7

## 6. A sold date and a late dependency

**Situation:** launch in two weeks, already announced. The partner team says their API needs four more.

**Coach:**
1. Tell the PM and your manager within the hour, before you have the solution.
2. With the team, find what customers need on day one. What can be reduced, or done by hand for a month?
3. Ask the partner for the smallest piece that unblocks you, and offer a person.
4. Bring options with a recommendation. No overtime as an option.
5. Update the risk list: this dependency had no early signal. Why?

**First message:**
> The partner API will be about four weeks late, so the full launch on the 15th won't happen as planned. I don't have the solution yet. We're looking at what can go live without it, and you'll have options by tomorrow 15:00.

**Next day:**
> A: launch on the 15th with orders and tracking; refunds handled by hand by support, about 20 a day, for four weeks. B: everything on 12 February. C: the partner ships only the read endpoint in 8 days, we lend Sam; that adds refund status but not refunds. I recommend A plus C. Support has agreed to the volume. I need a yes from you by Thursday.

→ `stakeholders-and-pushback.md` §5, `leading-projects.md` §6

## 7. The strong engineer everyone avoids

**Situation:** Chris writes the best code and calls others' work pathetic in review. Two people now ask you to review instead.

**Coach:**
1. Ask the manager whether anyone has ever told Chris. Often no one has.
2. The next time, name it there, in a calm sentence.
3. Same day, alone: strength, exact words, effect, expectation. Then listen.
4. Praise the first good review within a day.
5. No change after several talks: dates and examples to the manager. The consequences are theirs.

**There:**
> "Please do not speak to people that way; it is disrespectful." Let's go back to the query.

**Alone:**
> You see problems in a design faster than anyone here, and we need that. On Monday you wrote that Noor's change was pathetic. Noor has since asked for other reviewers, and so has Sam. So your best comments reach fewer people. Please write what breaks and ask why it was done that way. Can you do that from the next review on? How do you see it?

**You are not the lead?** The same words work from a peer. In the bug or review thread: *Could we keep it to the code?*

→ `team-health.md` §7

## 8. A new top priority on Tuesday

**Situation:** a director writes to you directly: drop everything, build a partner demo by next Friday.

**Coach:**
1. Outage, security or law? Then go. Otherwise ask before you move anyone.
2. Get the why, the audience and the smallest thing that would do.
3. Estimate for an hour, count the switch.
4. Take it to your manager and PM together, with what moves.
5. Decided? Support it, and tell the team the same day.

**Reply:**
> Happy to help with this. What should the partner be convinced of after the demo, and who will be in the room? I'll come back today with what we can do by Friday and what it would move. Our current top item is the billing fix, due on the 20th.

**To the team:**
> Change of plan for eight days. Stays: the billing fix, with Lena and Omar. New: a demo for a partner, Sam and I. Why: a contract depends on it. Waits: the search cleanup, back on the 23rd. Questions, or something I'm missing?

→ `stakeholders-and-pushback.md` §6

## 9. The holdout

**Situation:** the team decided on trunk-based work. Ivan keeps a branch open for three weeks and says in the corridor that it will fail.

**Coach:**
1. Ask before you judge. He might have seen a problem, or found it unsafe to say so.
2. Alone, open question. Restate his concern until he says yes.
3. A real concern goes in the log with a trigger.
4. Ask for a trial with an end date instead of belief.
5. If he still works against it, talk about that behavior and involve the manager.

**Words:**
> You weren't convinced when we decided, and your branch is three weeks old. What do you expect to go wrong? … So your worry is half-finished code reaching customers. That's fair. We'll add flags for anything over two days, and I'll write your concern in the log. "what would it take for you to get on board?" Would you try it for six weeks, and then we look at the failures together?

→ `running-design-discussions.md` §7, §8

## 10. A struggling teammate

**Situation:** Priya, a year in, is late for the third time, and the changes come back with the same kind of bug. Others quietly fix them.

**Coach:**
1. Look at your side first: was the task clear, was there someone to ask?
2. Tell her this week, with two examples. Ask before you explain.
3. Agree one skill, small weekly goals, a pairing partner, eight weeks.
4. Tell the manager now what you see and what you try. Ratings and formal steps are theirs.
5. Ask the others to stop the silent repairs and comment in review.
6. Look honestly at week four and week eight. Say what you see.

**Opening:**
> I'd like to talk about the last three changes. Two were about a week late, and each came back because error cases weren't tested. I may have missed something on my side. How has it looked from yours?

**Then:**
> Let's take one thing: error cases. This week, write the failure list before the code and show it to Omar. We look at it on Friday, fifteen minutes. In eight weeks I'd like to see changes pass review without that kind of finding. Does that seem fair to you?

→ `one-on-ones-and-feedback.md` §6, §7, `mentoring.md` §8

## 11. A practice nobody asked for

**Situation:** you, two years in, want design notes before big changes. No title, and the last person to try it was laughed at.

**Coach:**
1. Find the pain, with cases: which changes in the last quarter were redone?
2. Do it yourself on your next change, one page. Ask two people to comment.
3. Help one willing colleague with theirs.
4. After three: show what was caught. Propose a trial of six weeks for changes over three days, then keep, change or drop.
5. Let the team shorten the template.

**In the retrospective:**
> Three changes this quarter were rebuilt after review, about 12 days in all. I tried a one-page note on the last two of mine, and in both someone found a problem before I had written code. Would you try it for six weeks, only for work over three days? If it's a burden we stop.

→ `technical-direction.md` §6

## 12. First intern

**Situation:** Aiko starts on Monday for ten weeks, and you have never mentored anyone.

**Coach:**
1. Before Monday: accounts, a desk or an invite, a small first change, a project that stands alone and is useful if half done.
2. Day one: with you. Say how long to be stuck before asking, and that questions are part of the job.
3. Daily ten minutes in the first two weeks, then less. Review the same day.
4. Week five: honest feedback to each other. No surprise at the end.
5. Last week: a demo by Aiko. You say only what they did.

**Day one:**
> You will be lost for a while, everybody is. If you're stuck for thirty minutes, write to me with what you tried. I expect several of those a day this week. If there are none, I'll get worried.

→ `mentoring.md` §5, `templates/mentoring-plan.md`
