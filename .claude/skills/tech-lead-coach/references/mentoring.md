# Mentoring

Contents: 1 Which help is needed · 2 Setting it up · 3 Questions first, answers when needed · 4 Pairing and teaching · 5 Interns and new hires · 6 Growing someone toward the next level · 7 Sponsoring · 8 A struggling engineer · 9 Senior peers · 10 Reaching more people · 11 Mistakes

Text in double quotes is quoted word for word. Text in *italics* is suggested wording. Finding a mentor for yourself: **work-coach**. Written review comments: **code-review**.

You can start now. "there is always someone who is less skilled than you in a particular area."

## 1. Which help is needed

| Help | You do | Fits |
|---|---|---|
| Advice | Say what you would do | They lack a fact, or time is short |
| Teaching | Transfer one skill, with an exit goal | New tool, new area |
| Coaching | Ask until they find it | They have the knowledge, not the path |
| Mentoring | Ongoing guidance on work and career | Someone a step behind you |
| Sponsoring | Use your standing for them | They are ready and nobody sees it |

- **Ask before advising:** "Can I offer some advice?" or "Do you need space to vent or are you looking for advice?" Offer it unasked only when they miss a fact they need.
- **Your path may not suit them.** What worked for you can cost someone more junior or from an underrepresented group.

## 2. Setting it up

→ `templates/mentoring-plan.md`

- **Agree in the first meeting:** goals, how often, how long, how to prepare, what stays private, how you both judge it. Every two weeks for 30–60 minutes is common; a fixed term such as "once a week for six weeks" is easier to start and to end.
- **They drive.** One experienced mentor puts "90%+ of the ownership" on the mentee. An intern or a new hire needs you to drive at first.
- **Ask how they learn:** "What has worked for them in the past?" Ignore "learning styles"; ask how much structure they want.
- **Decline if you cannot do it well.** "Whatever you do, don’t say yes and then fail to actually do the mentoring work."
- **Prefer mentoring that grows from shared work** over matched programs without a goal.
- **Do not match people by gender or background by default.** Match by the skill they want.
- **Keep confidences,** and say the limit: safety or legal risk.

## 3. Questions first, answers when needed

- **Open with:** "what's on your mind?", "what are you struggling with?"
- **Pull out questions.** You have power in their eyes, so they hide confusion. Silence is not progress.
- **Answer a question with a question:**
  - "What options have you considered? What do you think might work best and why?"
  - "Did you think about this perspective?"
  - What have you ruled out, and how?
- **Say what you are doing,** or it feels like mockery: "I’m going to ask you some questions to get you thinking in the right direction, and I’m right here with you."
- **Offer a way out:** "Let's explore this together, and if by the end you still feel stuck, I'll share my take."
- **Wait.** Count to five, then longer.
- **Give two or more workable answers** and let them argue for one.
- **Answer the question behind the question.** Someone asks for a path in the API; the real problem is which user record to trust.
- **Tell your own failures,** with what you would do today: "When I faced a similar issue, I found that breaking it down like this helped. Would you like me to walk you through it?"
- **Too many questions?** State the expectation: "If you expect him to do research on his own before asking you a question, tell him so!" Teach the form: "Hey, I'm trying to do an X, here are the three things that I've already tried. Can you help?"

**Give the answer straight when** there is an outage or a near date, a fact is missing, they are exhausted, or there is nothing left to discover. Teach afterwards: "go back and teach the person how to do what you did."

**The two views.** One says hold back solutions as long as possible; another says beginners need direction. **Apply:** direct with a newcomer on an unknown task, questions as soon as they have something to reason with.

## 4. Pairing and teaching

- **Hands off their keyboard.** "make them do it. It’ll take longer to solve the problem, but they’ll learn the solution."
- **Order:** they state the problem → how urgent is it → they talk and type → open questions → praise what was done well.
- **Do not point at the line, even when you see it.** Show the method that finds it.
- **Shadow → pair → reverse shadow.** You do, together, they do.
- **Teach with an exit goal:** they draw the system, ship a first change, handle three to five scenarios. Leave something behind that the next person can use.
- **Give the big picture first, then each warning just before it matters.**
- **Allow a safe failure,** then explain. "Human brains love problem-solution; they do not love solution-no-problem as much."
- **Take an analogy from their background, say where it stops, then drop it.**
- **Let them watch you be stuck.** It shows that searching is normal.
- **Second chair:** they lead, you support, "alert and ready to support but not grabbing the wheel unless absolutely necessary".

## 5. Interns and new hires

→ `templates/onboarding-plan.md`

**Before day one:** access, machine, desk or remote kit, a buddy whose own load is reduced, a first task.

**First days**
- Never show them a desk and leave. A strong engineer left alone was "afraid that I would be seen as a fool if I did" ask, and quit.
- Mission and users first, then architecture, path to production, setup.
- A tiny change shipped, then a toy build they can break. One view wants code shipped on day one; another says that "speed is more important than integrating" is the wrong message. **Apply:** early safe change, no race.
- **Say the unspoken rules,** above all how long to be stuck before asking: "For some teams this might be an hour, and for others it might be a week." Give your team's number.
- They correct the setup docs as they go.
- Introduce them to people outside the team.

**First 90 days**
- Write the 30/60/90 plan together: know the services and people → own something small → ready for on-call or a small launch.
- Ask for their list of odd things, and answer each: will fix, won't fix and why, don't know yet. Answering an item does not mean fixing it.
- Do not judge too early. For moderate concerns under two months: "If it’s not heinous behavior, give it another month."
- Watch veterans' reflexes: "We already solved for that three months ago." and "Sink or swim!"

**An intern**
- The project is specific, useful, not urgent, and about half the stay: "if he’ll be there for 10 weeks, give him a project you think would probably take a new hire about 5 weeks."
- Milestones, a check-in at least weekly and often daily, a presentation at the end that you help rehearse.
- "The odds of you spending all of your time answering questions are slim compared to the odds that your intern will go off in the absolute wrong direction because he didn’t ask enough questions."

## 6. Growing someone toward the next level

- **Give the next role's work before the role:** run the meeting, write the plan, talk to the other team.
- **Work back from where they want to be,** then pick one thing for this quarter that the team also needs.
- **Replace "learn React" with a result:** a small page in production, reviewed. Keep one ambitious goal for direction and measure the near ones.
- **Useful questions:**
  - "What are your strengths? How do you know that?"
  - "What do you need to work on? How do you know that?"
  - "What was your last major failure at work? What’d you learn?"
  - "What was the last piece of feedback you received (from anyone) that substantially changed your working style?"
- **Make them choose:** "Lopp, pick the most important thing."
- **Collect evidence in a table:** skill, situation, what they did, effect, still to show. It helps their manager.
- **"What do I need to do to get to the next level?" needs the written criteria and examples.** You can describe gaps; the manager decides promotion. Never promise it.
- **Teach estimating and planning** by sending a plan back with questions until it holds.
- **Growth shows in small signs:** review comments move from syntax to design, they ask before being stuck a day, others go to them.
- **Name a strength you see.** "We think these things, but we never say them."
- **Go year round.** Review season is too late for growth.
- **If there is no way up here, help them find one elsewhere.** Being outgrown is success.

## 7. Sponsoring

Mentoring is talking with someone; sponsoring is spending your standing on them. **Amplify, boost, connect, defend.**

- **Let them present the work they did,** also to the director. Prepare them, sit at the side, leave a gap when a question comes.
- **Give away work you could shine with.** "make sure you're not taking all of the opportunities to be publicly competent".
- **Tell their manager:** "Hey, I think Maria is doing senior-level work on that module—maybe consider her for promotion if she keeps it up."
- **Repair credit in the room:** *As Lena just explained…*, and ask that person to go on.
- **Propose them as lead** and offer to stay involved if someone hesitates.
- **Introduce people with context:** what each does and why they can help each other.
- **Vouch only for people who will prepare.** Your word is what they borrow.
- **Watch the mirror bias.** Over a year, who got the visible work? "is the distribution of opportunities equitable?"
- **Without power** you still have shout-outs, a note to their manager, peer reviews, and passing on an invitation.
- **Do not disappear.** So much support that nobody knows what you do hurts you too.

## 8. A struggling engineer

1. **Notice early:** repeated heavy rework, no questions, much slower on similar tasks, cannot explain the work, days on one problem in standup.
2. **Ask before concluding:** "How can I help you be more effective?" rather than a remark on numbers.
3. **Look for the cause:** unclear expectations (most common), missing skill, missing confidence, no tie to the team, tools, health or family, wrong fit. Check your briefing and the onboarding first.
4. **Agree a small plan:** one or two things, weekly goals, a pairing partner, a channel for quick questions, a date to look back.
5. **Praise real progress,** and say plainly when there is none.
6. **Involve the manager early** when the pattern lasts. Plans with consequences belong to the manager and HR.

- "support doesn't mean taking over".
- Someone promoted, moved or given work outside their skill may simply need a different task. One engineer who had drifted to delivery work moved to that role and did well.
- **Correct false guilt.** Separate their mistake from a bad setup.
- Personal trouble: listen, reduce load with the manager, point to professional help. Do not ask for details.

## 9. Senior peers

- **They gain from it too,** and often nobody offers. Seniors paired with staff engineers reported large benefit.
- **Trade:** their design depth for your knowledge of the business, an area for an area.
- **Offer a view, not a lesson.** "Senior engineers can develop bad habits, and one of the worst is the tendency to lecture and debate".
- **Give them real criticism.** Strong people are often left alone because they seem self-sufficient.
- **Newly senior?** Help them hand over the old work.
- **Ask them to mentor,** and give it time in the plan. Pick someone who wants it and is not on the critical path.

## 10. Reaching more people

- Weekly office hours, a group of three or four, a talk on one real problem, a recorded walkthrough.
- **Two hours a week, one piece of knowledge:** the expert explains until juniors can operate the system themselves.
- **Turn a repeated question into a page.** "They ask the same question because they may not understand the answer or there is no documentation."
- Pair other people with each other.
- Make the right way easy: a template, a linter, an example.
- **Make coaching visible and safe:** ask to be taught in public. "The act of coaching simply cannot take place if people don’t feel safe."
- Join an existing program before starting one.

## 11. Mistakes

| Mistake | Result |
|---|---|
| Giving full answers at once | They stop thinking, or drown |
| Fixing their code quietly | They don't learn, and find out |
| Pairing junior with senior and assuming learning | The junior says nothing and "learn absolutely nothing" |
| Trivial projects, or being ignored | Good people leave |
| Showing off knowledge | People stop asking |
| Remarks on pace | Shame. Say how you learned it instead |
| Sharing what they told you | The relationship ends |
| Tough love as style | "ends up creating a culture of fear" |
