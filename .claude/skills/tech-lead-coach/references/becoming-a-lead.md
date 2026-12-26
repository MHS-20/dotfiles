# Becoming a lead

Contents: 1 What the role is · 2 Leading without the title · 3 When the role is offered · 4 First week to first 90 days · 5 Leading former peers and stronger engineers · 6 Coding vs leading · 7 Where your time goes · 8 First-time failures · 9 Doubt and the missing sense of progress · 10 The manager fork, staff, and stepping back

Text in double quotes is quoted word for word. Text in *italics* is suggested wording.

## 1. What the role is

- **A tech lead is answerable for one team's or one project's technical result, and gets there through other people.** Three jobs: build a strong team, lead the technical topics, connect the technology to the business. "No matter how technical the tech lead role may look on paper, it is fundamentally about leading people."
- **It is a set of responsibilities, not a level.** "The tech lead role is not a point on the ladder, but a set of responsibilities that any engineer may take on once they reach the senior level." It may last one project and pass between engineers. At many large companies, Amazon included, engineers below senior level lead projects that fit them in complexity.
- **Ask what it means here.** The title has no common definition. Ask about people, dates, hiring, design approval and how long it lasts.
- **Get the decision rights published.** Without them it is "a throwaway title that managers use to placate cranky engineers". Agree on the areas you decide, what happens when you leave, and who chooses the next lead, then let everyone see the list.
- **Neighbours of the role:**

| Role | Owns |
|---|---|
| Tech lead | Technical direction, plan, quality and delivery of one team or project; mentoring; no pay or performance decisions |
| Engineering manager | People: growth, performance, hiring, compensation, team health; shares strategy and alignment with the lead |
| Product manager | What gets built and why, and in which order |
| Lead or staff engineer across teams | Problems no single team owns |

- **Write your own role description and agree it with your manager.** Cover people, mission, plan, process and product: the current state, the wanted state, and what you will do. On people you usually own mentoring and onboarding, and the manager owns performance. "Better now than at performance review time." → `templates/role-description.md`

## 2. Leading without the title

Everything here is open to an engineer in their first or second year.

- **Do next-level work before the title.** Leads are usually chosen from people already doing part of the job: writing clearly, explaining technical things to non-engineers, running a meeting, mentoring, coordinating.
- **Climb in small steps:** mentor an intern → be an onboarding buddy → lead a small feature → fix a shared pain in the process → run a project that touches another team → stand in for the lead during a vacation.
- **Pick up a stalled project.** Organize one design session to close the open decisions, offer to write the doc, ask who wants which piece, open a channel or a regular check-in, and pair for an hour with whoever is struggling. "You didn’t need a title for this; you led through action."
- **Claim one unowned thing you can finish.** "No ownership? Claim whatever you’re brave enough to own." One finished fix beats four claimed areas.
- **Do the coordination others avoid** because it is "not coding": who does what, what blocks whom, which two people are building the same thing. Make sure it is visible and shared, because this work is often left out of promotion cases. (Own promotion case: **work-coach**.)
- **Document the setup you suffered through.** One lead wrote down every step and error of a two-week environment setup, and new hires then took one day.
- **Shadow a lead with a goal.** Agree what you want to learn, compare what you would have done at each decision, and ask for feedback afterwards.
- **Offer your manager to take part of their load:** a dependency to unblock, a small project, a meeting.
- **Help before you ask for help.** "Offer to do the dirty work. That's how you build trust."

## 3. When the role is offered

- **Answer with a question, not a reflex yes:** "How does this opportunity fit into my broader career plan?" and "What is it about this opportunity that will allow you to grow?"
- **Know the price.** "It’s generally a pure increase in responsibility and scope of work", usually without a raise.
- **Check yourself:** "Are you comfortable spending some of your time outside of the code?" "Do you feel like enough of an expert in your code base to successfully lead others as they work in it?" "Will I miss coding daily?"
- **Decline, or ask for a smaller project, when you still want technical depth.** "There’s nothing wrong with staying deep in the technology". Say yes when solo work no longer stretches you.
- **Question the motive** if it is control, status, pay or escape from code.
- **Ask for support.** Learning on the job "only works if they are given the support they need": a mentor who has done it, a regular check-in, a clear scope.
- **The best coder is not the default choice.** Giving the role to the person "who writes the best code, is a common misconception that even experienced managers fall for." When you help choose a lead, look for clear writing, prioritizing and talking across roles, and propose a trial (90 days, no penalty for stepping back).

## 4. First week to first 90 days

**Week 1: listen and draw**
- Tell the team you came to learn, not to overhaul.
- Meet everyone one to one, including design, product, QA and recent hires. Ask what works well and what hurts, then "ask them to give you the names of at least three people you should talk to."
- Sketch the system and mark on it the owner and the expert of each part, single points of failure, weak tests and missing docs.
- Ask your manager what they expect of you, in writing.

**Days 8–30: understand**
- Read the real work: every ticket in flight, one deploy, one person's week. "“The team missed a deadline,” versus “We were given a date without a chance to agree to it.”" are two readings of one fact.
- Do the developer onboarding yourself, ship something small, have your code reviewed, take a turn of support.
- Keep a private list of everything that feels wrong. Wait about a month, then go through every item: "many items that seemed urgent at the time now seem entirely irrelevant."
- Learn the map behind the org chart: who leads without being asked, who carries more than their share, who avoids whom, "Who never asks for help?"
- Listen to the stories people retell. "These stories are the culture. Not the words on the wall."
- "The trick is not to focus on what’s broken, but to identify existing strengths and cultivate them."

**Early win, any time after you have listened**
- Ask "What’s slowing you down?" and fix one annoyance within a week: a flaky check, a useless meeting, a missing permission. "It’s not about the size of the fix; it’s about the message it sends."

**Days 31–90: change one thing at a time**
- Introduce one change, keep it at least a month, check whether it survives without your energy, then add the next.
- If the team is struggling: "Focus first on stabilization, not optimization."
- Do not reverse the direction to prove yourself. An architect who turned a redesign round halfway left a mess and lost standing.
- Do not replay your last team. "One of the fastest ways to lose a team is leading them as if they’re somewhere else."
- Check inherited promises: meet the previous lead and each person together, and never promise what you do not control.
- Expect a dip in the second month. Ninety days is about the time it takes to understand a new job.

**The two views on speed.** One says observe for up to 90 days; another says fix something in week one. **Apply:** small annoyances the team itself names, at once; anything that changes how people work or the architecture, after you understand why it is like that. An outage, a security hole or a harmed person never waits.

## 5. Leading former peers and stronger engineers

- **Name the change and ask for help.** "acknowledge the weirdness of the transition. Be honest and transparent with this person that you’re going to do the best job you can, but you’ll need his help to do it."
  - *This is a bit odd for both of us. You know the payment service better than I do and that doesn't change. My job is to keep the project moving and clear the way. Will you tell me when I get in it?*
- **Do not use the role to override their technical decisions. Give away work you used to own.** "Your new role isn’t taking anything away from the rest of the team".
- **Listen to the feedback of people you were promoted above.** One lead read it as jealousy and says: "I became a better leader once I started listening to them".
- **Stay friendly, with clear expectations and no favourites.** If feedback stops being taken seriously, restate expectations in a 1:1.
- **With people who know more than you, make their success your job.** "We talked about how everyone had a job to do, and mine was to help them succeed however I could."
- **Work you do not understand: ask to be taught, and give it more attention, not less.**
- **Own the role openly.** Pretending to be just another peer leaves everyone unsure who leads. "Not owning your rank can also be condescending and disrespectful to the participants."

## 6. Coding vs leading

Positions: at least 30% of your time; "you should continue writing code, but not too much"; at least 50% in a hybrid lead-manager role with at most three reports; staff engineers in short bursts at the start of a project; off the critical path.

**Apply:**
- Keep coding, but never be the person everyone waits for. "Be an exemplar, but not a bottleneck".
- Vary it by phase: more near a tight deadline or when a prototype sets the pattern, less during planning and discovery.
- Good lead code: the first pull request that shows a new pattern, tests and tooling, small bugs that let you feel slow builds, an ugly job nobody wants, pairing.
- Bad lead code: the hardest feature, anything another person waits for, a two-week branch.
- *Too much:* you are first on every PR, planning gets skipped, decisions wait. *Too little:* you cannot follow the technical talk.
- **Your habits become the norm.** "if the most senior engineers don't write tests, you'll never convince everyone else to do it." This also holds for late-night messages and skipped vacations.
- **Do not hide in code.** Ask whether you are coding because it is needed or because a priority or a conversation is unclear. "The main reason we tend to focus on the technical rather than the human side of the work is not because it’s more crucial, but because it’s easier to do."

## 7. Where your time goes

- **Two questions each morning:** "What can I do that nobody else on my team can do?" and what happens if I don't do this at all?
- **Sort by importance and urgency.** Do outages, alignment and 1:1s; schedule the important work that is not urgent; delegate the operations report and demo preparation; drop the rest. A first box that is always full has a root cause.
- **Use a cap as a test:** "If you were only allowed to work 45 hours this week, what would you do with those 45 hours?"
- **Do not say yes on the spot.** "Let me think about it," then check the calendar.
- **Group meetings and block your own work.** Before accepting: “Am I needed in this meeting?” If it only informs you, read the notes. Take some meetings so that the team does not have to, but send an engineer when the exposure helps them.
- **Give your availability a limit** people can rely on, such as an answer within an hour, so that you get focus and nobody stays blocked.
- **Ask "Is this problem mine to solve?"** Listening is part of the job, and becoming everyone's therapist is not.
- **When you must drop something, say so.** Silent dropped commitments cost trust.
- **Read your overload signs:** garbled messages, forgetting who said what, waking up still solving it. Then remove one big item. A lead who is working all the time has probably not handed over the old job. (Rest and burnout: **work-coach** `references/sustainable-pace.md`.)

## 8. First-time failures

| Failure | What it looks like | Instead |
|---|---|---|
| Doing it all yourself | "I can do it all myself. I’m the Boss."; quality drops, then half-delegation, then people "stop talking to you and start talking to each other" | Delegate fully, with context → `delegation.md` |
| Deciding everything | People wait; you are the only approver | Publish decision rights; the person with the most information decides |
| Being absent | People "go off independently to find the information they need" | Be reachable, keep a playbook, answer |
| Hiding in the code | The PM commits the team to a bad plan while you refactor | Be in the room when dates are set |
| Being liked too much | The team "did not trust me to make the hard calls because I was afraid of hurting my relationship with the team." | Kind and clear → `one-on-ones-and-feedback.md` |
| Acting superior, hunting for mistakes | People stop asking you for help | Admit others' good ideas; let go of being the smartest person in the room |
| Being the hero | Pride in rescues; the same crisis returns | Ask who missed or did not decide what; fix that |
| Copying the last team | Practices that nobody asked for | Diagnose first |
| Avoiding conflict | "which I learned only leads to more conflict" | Raise it this week |
| Making a big technical choice alone | Delay, then rework | "never make an important decision like that alone." |
| Making things complicated to stay needed | Everyone needs you to explain it | Make yourself replaceable |

**Test yourself with absence.** "how is your team doing when you are not there?" "If your absence breaks the system, you haven’t built a system—you’ve built dependency."

## 9. Doubt and the missing sense of progress

- **Expect nerves and early exhaustion.** "if you don’t feel a little bit overwhelmed, you’re likely missing something." Starting as a lead is an entry-level position in a new job.
- **Stop trying to be right.** "my role was to help the team make the best possible decisions and help them implement them in a sustainable and efficient way."
- **Say what you don't know and connect people to someone who does.** Acting as if you knew costs respect faster than the gap itself.
- **Look outward:** "What can I do for the team?"
- **Change what you count.** Days will end with "I didn't do a damned thing today." Count people unblocked, decisions closed, a teammate leading something for the first time.
- **Do not fill the gap with busywork.** Clearing small items gives a false high. One blocked hour a day to build or think helps.
- **Not everyone will be happy with you at any time.** Check whether the objection is right, then move on.
- **Introverts lead well,** as long as they do not stop at listening and building context.
- **Practise one habit for about three months** rather than adopting a list like this one whole.
- **Each quarter ask two or three people:** "Is there anything I could do to make collaboration easier?" and "What are the areas where you feel I didn't contribute as much as I could have?"

## 10. The manager fork, staff, and stepping back

- **Management is a different job, not a promotion.** "Your first role in management is a career restart." You help others decide, code slips away and results are slow. "authority requires more than a title".
- **Do not move too early.** "stay technical until you feel that you have truly mastered what you want to learn for writing code and designing systems". Later credibility rests on it.
- **Compare real lives, not imagined ones.** A senior IC sells ideas, lobbies for adoption and finds their own big projects. A manager gets less building and more people.
- **Try it in small, reversible steps:** mentor, a very small team, acting manager during a leave. "Nothing about this choice has to be permanent, but go in with your eyes wide open."
- **Avoid doing lead and manager together for a large team.** It is workable with about three reports.
- **Staff and beyond:** the work turns from solving problems to finding the ones worth solving, usually as an unannounced partner of the manager and the PM. A common entry is a record of finished, long-running, cross-team work.
- **Stepping back is a normal result of a trial.** Signs: you still feel closer to the code than to people after some months, or you do not enjoy success through others. Say it early and hand over properly. When a colleague steps back, "celebrate as they become an engineer again".
