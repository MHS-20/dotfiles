# Technical direction

Contents: 1 Do you need a direction document · 2 Vision, strategy, roadmap · 3 Standards and quality · 4 Technical debt · 5 New technology, build or buy · 6 Leading a change · 7 Introducing AI tools · 8 Large refactors, migrations, removals · 9 Metrics · 10 Incidents: the lead's part · 11 Staying technical

Text in double quotes is quoted word for word. Text in *italics* is suggested wording. The choice itself, ADRs, architecture: **design-decisions**. Refactoring steps: **refactoring**. Incident process and delivery metrics: **devops-sre**. Working with coding agents: **agentic-engineering**. This file: how a lead gets a group to choose, adopt and hold a direction.

## 1. Do you need a direction document

- **The job is that decisions** "get made, that they get made well, and that they get written down", not that they are yours.
- **Not needed** when people already agree, or when one decision blocks you: take that one. "Create what your organization needs and no more."
- **Signs that it is missing:** designs built on contradicting assumptions; every debate starts at zero; people wait.
- **Someone is already working on it?** Join, support or step aside. "is their direction wrong, or is it just different?"
- **Nothing comes from above?** Make a small one: "one outcome, one not-doing list, and six weeks." Show it to your manager and PM first.
- **If leaders disagree about the goal, a target diagram will not fix it.** Get the goal settled.

## 2. Vision, strategy, roadmap

| | Answers | Example |
|---|---|---|
| Vision | Where to? Can be checked: hit or missed | "We want a resilient and maintainable architecture that allows any developer to safely deploy to production in under 10 minutes." |
| Strategy | How, and what not? | "We'll break our monolith into services starting with billing, adopt feature flags for safer deployments, and implement observability dashboards to surface errors faster." |
| Tactics | What next? | Tickets |

**How to make one**
1. **Ask widely:** engineers for pain, product and business for where growth comes, users if you can. End with "What else should I have asked you? Is there anything important I missed?"
2. **Diagnose** in a few sentences. The real problem may be another one: a team feared traffic spikes, while its outages came from fixes that took three hours to deploy.
3. **Two to four people write,** with time set aside, opponents included. Others give interviews and read drafts.
4. **Choose.** "If everyone gets their wish, it's unlikely that you made any real decisions." Write what you will not do, what was rejected and why.
5. **Make it buildable.** By these people, with this time. "A strategy that can't get staffed in your organization is a waste of your time."
6. **A sponsor** with power over staffing, whose problem it solves.
7. **Agreement before announcement:** "the agreement is the work".
8. **Tell it as a story,** again and again, long after you are bored. It works when "people continue to stay on course when you're not in the room".
9. **Expect it to be boring.** Good ideas exist already; the agreement is missing.

- **Principles that decide:** few, short, ranked. "We will optimize for ease of use even over performance". Write them with the team in an hour from today's pain, then use them in reviews and ADRs.
- **Roadmap with less detail further out:** this quarter in detail, the next two roughly, then only direction. Look at it monthly. Late? Cut the step, keep the strategy.
- **Tie each technical item to a result:** not *improve performance* but "Reduce customer onboarding time by 20%."
- **Explain the goal to the team in terms they can touch:** "Enable the first 1,000 merchants in Brazil to accept payments".
- **Do not promise exciting work "later".**
- **Weak drafts:** only architecture, nothing on business, horizon of six months.

## 3. Standards and quality

- **Your worst code is the standard.** "if the staff+ engineer can get away with it, why not everyone else?"
- **Decide together, with one person who has the last word.** Learn the company's standards first.
- **A machine enforces what a machine can check.** Then reviews are about design, and you aren't the police.
- **Standard comes last:** show it, provide the tool, use it in review, then write it. "You can’t really declare something a standard until it has already become a de facto standard."
- **Short.** Ten pages that people must read is the upper end.
- **Definition of done:** each says what it means to them, agree on the bare minimum, write it down. Different for a trial and for long-lived code.
- **Checklists** for independent steps that are often forgotten, obvious ones included. Automate an item and remove it. Too many and no one uses them.
- **Few exceptions.** "we don’t have the time right now" is not one. If you grant one: who accepts the risk, until when.
- **Agree the release bar with the PM before the crunch.**
- **Quality slips?** Find the cause: too many reviews per person, nobody dares criticize the strong one, the same pair always, embarrassed not to understand. Each needs another fix.
- **Good enough is a decision,** made with the business: how much error can we afford, how fast must we move? "quality doesn’t always mean perfection."
- **Praise the person who fixes small things.**
- **Too careful is also a cost.** Weeks of manual testing can be "almost as bad as moving too fast and releasing unstable code."

## 4. Technical debt

- **It is not zero you want.** "Tech debt is not the enemy. Poorly managed tech debt is." Old, hardened code that nobody touches may be the safest thing you have.
- **One list with features,** by the same criteria. A separate list is never chosen.
- **Each item:** what it costs now, whom, how often; size; what gets better.
- **Order:** what blocks the next features and hurts most. Rarely changed and nothing enabled: leave it.
- **How much?** A common figure is about 20% of capacity for tests, cleanup, upgrades. It does not cover a rewrite; plan that as a project. Alternatives: alongside the feature that touches it, a themed sprint, lighter weeks after milestones.
- **A person who looks after it,** in turns. Good for someone without a title.
- **Long debt work:** swap people every two sprints.
- **Shortcut before launch?** Say so, and agree the repayment date then.
- **On-call load rises:** treat it as a warning and buy time. One team gave a quarter to service health and got its capacity back.
- **Show the result:** *deploys take 12 minutes instead of 50, and we ship twice as often.*
- **Before a rewrite:** "What happens if we don't change this?" "Why is this change necessary now?" Can one part move first?
- **Respect the builders:** "The team did the best they could with the resources and time they had."

Winning the time for it: `stakeholders-and-pushback.md` §11.

## 5. New technology, build or buy

- **Innovation is a small budget.** Spend it where the product is special, and take the proven choice elsewhere.
- **Questions for the person proposing:**
  - Which problem that we have today does it solve?
  - "How many people on the team are comfortable using this new system/writing this new language?"
  - "Can we maintain this when the person who championed it inevitably leaves?"
  - Production readiness, on-call, training, second pipeline?
  - What would we stop using?
- **Easy to undo? Let them try.** "Sure, give it a shot." To be supported for ten years? Think longer.
- **Know your own default.** Too much new gives a zoo; too little drives ambitious people away. A risky experiment can work with one owner, regular check-ins and a stop date.
- **Hold / Assess / Trial / Adopt:** sort your technologies with the team twice a year. "the exercise is more important than the outcome."
- **Build only your edge.** Engineers lean toward building, and promotions reward it. Count operation and maintenance: a homemade pipeline ate a fifth of two seniors' time.
- **A platform starts with the thinnest thing that works,** perhaps a wiki page.
- **Not** *we should do it like Netflix*. Same market, size, skills?
- **Miracle claims:** which part of the work does it touch? If coding is a third of it, doubling its speed cannot double delivery.

## 6. Leading a change

For a process, practice, tool or standard. → `templates/change-rollout.md`

- **One change.** "If you try more, you will just diffuse your efforts." At least a month before the next.
- **Ask first.** Joe reviewed everybody's code unasked in week one and ended in the director's office. Better: "discussing the idea with the team in advance and asking team members to try it out for a few weeks."
- **Start where it hurts and people are willing.** A team missing its goals listens. Don't begin with the opponents.
- **Three steps:** respected volunteers; then the open majority; only then the influential opponents, with a sponsor.
- **Your best allies are questioners.** *Show me* and *what's in it for me* are fair. The blindly loyal leave for the next fashion.
- **Emotion before argument.** Experts become beginners. "The fundamental response to change is not logical, but emotional." They may also be right; ask.
- **Honor the old:** what it achieved, who built it, why it is no longer enough.
- **Announce the dip.** Slower at first, by about how much, for how long. Make it safe to be bad at it.
- **Five needs in turn:** know why · want it · know how · be able to (time, a mentor) · see it valued.
- **Change the tool, not just the advice.** The new way must be the easy way.
- **Let people change or discard the practice.** Hold the outcome, give up the label: "We don’t have to use brand-name Agile if we don’t want to".
- **Fix the friction it causes,** such as false alarms, quickly.
- **Gains in the first weeks may be novelty.** Measure again later.
- **After three months:** does it run without you? If not, find out why or drop it.
- **Helpers have an end date** and plan to be unnecessary.
- **Say that it takes time.** One company planned twelve months and needed three years more.

**Without a title:** find two people who want the same. Solve one real problem with it. Write a page, help the next person, collect results. A volunteer group with no budget or authority changed how a very large company tests, with a weekly one-page sheet, volunteer mentors, one-day fix events and simple levels to climb. Funding came after the results.

**Mandate or volunteers?** One view: orders fail. Another: with full, constant support from the top they can work. **Apply:** volunteers first. Make it compulsory only for security, law or shared interfaces, when it is easy to do and someone can enforce it.

## 7. Introducing AI tools

- **Buying licenses is not adoption.** "Scaling AI-native engineering is not a tooling problem–it's a people-and-standards problem."
- **Use it yourself first** on low-risk work. Its output is advice "from an over-confident junior developer: useful but never unquestioned".
- **Agree as a team:**
  - what it may do alone, with review, never;
  - which data and code may go in;
  - who answers for the result: the person who submits it;
  - shared rules and context in the repository; editor and prompt style stay free.
- **Pilot** one small project, one or two teams. Compare speed *and* quality. Expect a dip.
- **Pair in the first weeks,** senior with junior: one drives, one questions.
- **The bottleneck moves to specification and review.** Plan people there, and limit how much one person reviews.
- **Seniors who resist are giving information:** not good enough for this system; fear of losing skill; loss of what they love in the work. Answer each. *Just use it* answers none.
- **Protect learning.** Some work by hand, since "judgment is forged by wrestling with problems, not bypassing them".
- **Management expects 50% more:** share the pilot's numbers, including rework and debugging time, and say what else limits delivery. *Coding is about a third of our lead time. Review is where work waits now, so that is where I'd invest.*
- **To save on people:** argue with quality, risk, edge cases and skill, and propose phases.
- **Do not count** licenses, generated lines or acceptance rate. Look at defects, stability, waiting for review, whether shared rules are used.
- **It amplifies.** Weak tests and unclear specs break faster.

## 8. Large refactors, migrations, removals

- **Go through the plan step by step:** where can we not judge the effect? There you need a contributor (writes code) or an expert (answers and reviews, little time). Prefer experts; they cost less coordination.
- **Ask for a person** with facts, what they gain, and something in return. Ask their manager to choose.
- **Who migrates?** Central teams learn with each case; owners know their code. **Apply:** the driving team does the hard and important ones, automates the simple ones, writes the guide, then other teams get it into their quarterly goals. Without that commitment it is the first thing to be pushed aside.
- **A permanent cleanup team** teaches everyone else not to clean.
- **Alone?** Reconsider. If you must: public progress and one person you report to.
- **One place for everything;** a living plan; a message at each milestone; questions to a channel, not to a person.
- **One number that shows progress,** measured weekly.
- **Removal needs a named owner whose main task it is.** "without explicit owners, a deprecation process is unlikely to make meaningful progress".
- **Announce removals early,** before the plan is complete. Celebrate intermediate steps: nobody outside notices the end.
- **Can one critical team refuse?** Then it is not compulsory, and you need a sponsor.

## 9. Metrics

- **Before measuring:** what question? What do we expect? What will we do if yes, and if no? Who decides, and what evidence convinces them? If nothing would change, don't measure.
- **Goal, then signal, then metric.** Goal: the result, without a number. Signal: how we would notice. Metric: what we can count. This stops you measuring what is easy.
- **Cover all five:** quality, attention, intellectual complexity, tempo, satisfaction. "I can make your review velocity very fast: just remove code reviews entirely."
- **For each target a counter-metric.** "How can this measurement – or measurement target – be gamed?" Told to cut 500 errors, a team returned 200 with the error inside.
- **Four to six weeks of baseline,** five or six metrics at most, and drop those nobody uses.
- **The four delivery metrics alone can mislead.** They say nothing on whether the right thing is built.
- **Survey and logs disagree?** Suspect the logs first.
- **Rough is fine** if it is better than nothing.
- **Did it come true?** After the project check the reason you gave for it, and whether the feature is used.

## 10. Incidents: the lead's part

- **Calm, aloud, first.** "If you panic, they will panic." Silence makes people duplicate work.
- **Say who does what.** Lead the coordination or the investigation, not both.
- **Restore first,** cause later, blame never.
- **Protect those who solve it:** you or the PM send the updates, at a fixed rhythm.
- **Ask for input:** "without it, I may overlook something that they have expertise in."
- **Nobody alone** on a risky change or a long night. Send tired people home.
- **Afterwards:** "Who is in trouble? (No one.)" One or two actions that matter, with owners, in the normal list. Track how many get finished; one organization found 14%.
- **Speak to the person who made the change** the same day, alone.

## 11. Staying technical

- **Stay close:** reviews with real questions, design talks, small tasks, on-call where possible. Slow builds hurt only those who use them.
- **Off the critical path.** Choose work with reach: the first example of a new pattern, the test setup, a tool that removes a tedious step.
- **Have an engineer teach you** an area at the board, then pair on something small.
- **Warning signs:** no time for the people who build your designs; vague on the business problem; surprised by consequences.
- **Look two steps ahead:** read product plans, ask what may come.
- **Second opinion** from a lead who isn't involved.
- **An hour a day** to build or think. Half of them will survive the calendar.

How much to code: `becoming-a-lead.md`.
