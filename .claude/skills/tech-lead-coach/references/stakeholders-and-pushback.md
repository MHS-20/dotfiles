# Stakeholders and pushback

Contents: 1 Who they are · 2 Keeping everyone on the same page · 3 Speaking their language · 4 Saying no · 5 Dates, scope and people · 6 Sudden changes from above · 7 Getting agreement without authority · 8 Difficult people · 9 Bad news · 10 Other teams · 11 Engineering work and tech debt

Text in double quotes is quoted word for word. Text in *italics* is suggested wording. Refusing extra work for yourself: **work-coach**. This file is about the team's commitments.

## 1. Who they are

- **The aim** is one shared picture of the project. Being liked or sending many updates does not guarantee it. One lead sent pages every week and people still pulled in different directions. Another talked more, wrote less, and the launch was celebrated together.
- **Find them early.** The worst moment is ready to ship, when someone important sees it for the first time. Legal once cancelled a month of work that way.
- **Four ways to find them:** ask those you know who else ("Just ask!"); ask the PM for the business side; ask a lead who did something similar; look at which code and services you will change.
- **Then go down the list:** design, data, security and compliance, infrastructure, legal, support, operations, marketing, sales, finance.
- **By direction:** *upstream*, you depend on them, so confirm early that their part stays stable; *downstream*, they depend on you, so tell them before you change anything; *strategic*, they can unblock you.
- **By influence and support:** work closely with influential opponents, keep supporters informed, check on the rest now and then. Ask: "Who might block our work, intentionally or not, if we don't engage them early?"
- **Look past the org chart:** whom do others defer to?

**First contact:** "I've recently joined [Org] and would love to meet you to understand more about your area of the business. I'd really appreciate 15 minutes of your time if you can spare it." Then "What's the biggest challenge you have right now?"

**If your PM is strong,** go through them, so you don't add a second channel. In a low-trust company ask your manager before you book senior people.

## 2. Keeping everyone on the same page

- **Report before they ask,** weekly, even with no progress. When all is well too: "When a stakeholder sees general progress all the time, it’s much easier to negotiate when a smaller set of items is off track." → `templates/status-update.md`
- **Writing by default, a meeting when you need input.** Contact by severity: 15–30 minutes daily when it goes badly, weekly otherwise.
- **Trouble that touches the date goes out at once, before you have the fix:** "We hit an unexpected issue with the integration that might affect the release date. We're working on a mitigation plan and will update you tomorrow".
- **Inform, don't ask, about what is yours.** Three lines: the problem; the options with trade-offs; "The approach the team has chosen, which you support".
- **Repeat every request in your own words** before you act on it.
- **Never a number without its story.** People will read something you don't expect.
- **Say important things three times.**
- **Bring news back to the team** after each meeting you attend for them: "What happened? What’d we learn? What’s happening next?"
- **Do not be the only contact.** Send others, too, and brief a stand-in on people and expectations, not only on facts.
- **Report progress to your manager in the same form:** what is happening, what you are doing, what you need.

## 3. Speaking their language

- **Start from the result they need.** Which: users, revenue, cost, risk, reputation?
- **Problem first, technology last.** Then approach, benefit, risks, next step. No jargon, one analogy.
- **Neither assume expertise nor ignorance.** "I don't assume that anyone is technical, and I don't assume that anyone isn't technical."
- **Explain basics privately** to a senior person who may be too embarrassed to ask.
- **Trade-offs in units they feel.** Three nines is about 86 seconds of downtime a day.
- **Ask for a ranking:** "Which is more important based on our business needs"? "Just saying 'Everything is important' is the same as saying 'Nothing is prioritized.'"
- **Bring a recommendation.** Several options with no pick look like homework for the reader.
- **A document they read, or slides you talk over.** One deck rarely does both.
- **You don't know?** "I don't know, but we can find out". Then do.
- **Asked who the most productive engineer is:** find the question behind it. "What decisions will these answers help you make?" Offer predictability, quality and bottlenecks for the team. Never individual counts.

## 4. Saying no

| Situation | Words |
|---|---|
| Your boss or a peer wants more | "“Yes, we can do that project, and all we will need to do is delay the start of this other project that is currently on the roadmap.”" |
| A doubtful idea | Help me say yes: ask about exactly the parts that worry you |
| The same request again and again | Write a policy: the hard requirements for a yes |
| Direct message with a small favor | "Added this to our intake board for Monday planning. If it’s blocking you before then, let me know and we can discuss trade-offs." |
| A stakeholder wants theirs first | Show the ranked list. Where does it go, and what moves down? Let them settle it with the owner of that item |
| Not now, really later | "“not today”" plus the reason and when |
| Never | Say never. "Not now" is a promise |
| Your manager, team is full | Three options: rank it against current work; other people; new dates for the rest |

- **Quickly.** "When you know that you need to say no, it’s better to say it quickly than to delay and drag out the process."
- **The reason is the same for everybody.** Pleasing each person separately ends in contradiction.
- **Offer another way:** a smaller version, another person, another date.
- **Move the no into a process:** one intake, one ranked list, a planning day. Then nobody on the team has to refuse alone.
- **Use the no because it is right.** "Saying no because you can rather than because it’s right slowly transforms you into a power-hungry jerk".
- **A soft yes is worse than a no.** Do not say *interesting, let's see how we can fit it in* if you can't.
- **Say no together with the PM,** openly. Do not stage a nice one and a nasty one.
- **Expect displeasure.** You are refusing "someone’s project, someone’s promise, someone’s bet on what matters." Check for new information, then hold.

## 5. Dates, scope and people

Three things can move: **date, scope, people**. If one changes, another must. If none can, quality will give without anyone deciding it. Quality is not on the table. Overtime is not the fourth option.

- **A specific trade beats the principle:** "Two weeks isn’t enough. Can we cut this one feature in half that we haven’t started and no one cares about?"
- **Scope for date:** "Instead of a functional chat, we could ship a button that captures a message and opens a Zendesk ticket, using basic automation. Then we can meet the deadline."
- **The full price of the date:** list what must pause, who must join, and for how long; then the alternatives, a later date or a smaller scope.
- **A late addition:** "If we add Feature Y now, it will push out our timeline by X days or reduce the quality of Z." Tell everyone affected, so it is "a conscious decision with input from engineering, rather than an edict that engineering silently absorbs."
- **Two lists settle most fights:** all requests ranked and sized, and real capacity after holidays, on-call, meetings and a buffer.
- **Before heroics, say it:** teams often overwork on something "that their product manager would have been willing to compromise on."
- **More people late slows you down.** When offered them, propose fixing the way of working first. If you do need someone, give your manager the effect of not having them.
- **A fixed date:** ask who set it and what depends on it. Regulatory and announced dates are real, so scope moves.
- **Inherited promises:** renegotiate early, with your manager and PM. "Who made this commitment?" "Was the team involved?" Waiting until you miss it looks like failure.
- **An honest on-time plan must not be punished with an earlier date.** Next time nobody will say they are on track.
- **Good argument on overtime:** "People under time pressure don’t work better; they just work faster."

Estimates and slipping projects: `leading-projects.md`.

## 6. Sudden changes from above

In this order:
1. **Impact.** Is it worth more than the current top priority?
2. **Something written:** why, what, expected effect. Offer to write it together. Work starts after that.
3. **Feasibility:** a short plan. Days can turn into months.
4. **Cost of the switch:** days to wind down and start up, plus morale.
5. **Alternatives:** one person who is finishing something; a start after the current milestone.

- **Real emergencies skip the list:** outage, security, legal.
- **Turn a vague wish into a specific one.** A vice president wanted better search next quarter while search was being rewritten. The lead offered an early API so that product could run its tests, and explained that upward.
- **Asked why you are not on the top priority:** was it said, and was something cut for it? Bring what the change will delay.
- **A small rule helps:** a major change needs a short meeting; new ideas wait for the end of the sprint.
- **If it stands,** support it. Tell the team the same day what stays, what changes, why, what waits.

*Happy to move to this. It pushes the invoice work from 12 May to 2 June, and two people lose about three days switching. Shall I tell finance, or would you rather keep May and start this on the 13th?*

## 7. Getting agreement without authority

- **Understand first:** "What are they trying to do? What do they value? What do they want and need?"
- **Trust has sources you can build now:** expertise, a record of delivery, visible work. Trust is "the sum of credibility, reliability, and authenticity; divided by the perception of self-interest."
- **Allies before the proposal.** Speak to each person alone, collect objections, change the plan, then hold the meeting.
- **Pilot in your own team, show numbers, give the other side the credit.**
- **Make joining cheap:** a small tool, a guide, the first migration done for them. Fewer than six engineers got over 50 products to add data export with no executive order.
- **Your own data beats *the experts say*.**
- **Ask, don't tell:** *Can you help with X?* works where *do X* does not.
- **Say your motive** before others guess it.
- **For off-plan help, ask for a favor and own your part.** *I'm in a bind and I started this too late. Could you squeeze it in this week? I know it costs you.*
- **Told no:** ask why, shrink it to the riskiest part, agree when to look again, and collect cases until then.
- **Know when to stop.** If it neither harms users nor blocks the team, record it and commit.

## 8. Difficult people

- **Go toward them.** Avoidance makes it worse. A fixed weekly talk, visible progress and risks, and an honest question about the pressure they are under.
- **Order:** speak in person or on video; be open about what is left and why; then your management chain.
- **Someone who asks about the date every day:** walk them through it, say that the constant asking slows the work, and agree a rhythm.
- **Unhappy without details:** "Could you provide examples of specific project features, functionalities, or aspects that don't meet your requirements or expectations?"
- **Exaggeration points to a concern.** "I needed it yesterday" is time to market; "zero downtime" is availability. Ask which part really needs it, acknowledge it, and leave cost for last.
- **Resistance:** "when resistance shows up, your first job is to understand". A client leader refused a handover against every argument. A listening call brought out past bad handovers and fear of his own team's reaction. Each worry was answered, a two-week trial agreed, and he became a supporter.

| Behind it | Answer |
|---|---|
| Fear of blame | Make it blameless, visibly |
| "It will slow us down" | Smaller start, other method |
| Not enough knowledge | Bring someone who shows it |
| Too many other demands | Remove or postpone something |
| You left them out | "What can we do to bring you on board" and mean it. Apologize first |

- **Pressed for an answer:** *I don't want to give you a wrong number. You'll have it by four.*
- **Abuse is not a communication problem.** End the meeting, tell your manager, ask for another contact.
- **Same promise, new demand:** *This is what we agreed on. What changed?*

## 9. Bad news

→ `templates/change-rollout.md`

- **At once and in full.** Being caught in a lie "is the worst thing that can happen."
- **What you know, what you don't, how you will find out, when they will hear again.**
- **To stakeholders:** effect in their terms, options, your recommendation.
- **To the team, the most affected first and alone,** by you. Then the group. No mass mail, no Friday evening.
- **Explain how it was decided.** "Your job as a leader is to clearly explain how you made the hard call".
- **Let people react and decide nothing in that meeting.** Afterwards see each person alone.
- **Do not hide behind those above you.** "When you’re negative, the entire team is entitled to be negative." Say who decided and why, and what you think of the work ahead.
- **Not an order but a request:** "I know this isn't ideal, and I need your help to figure it out". Get scope relief before you ask.
- **Do not deliver what you can't stand behind.** Ask your manager to do it.
- **What you may not say:** "I won't lie to you, but I will tell you when I can't tell you something or if I just don't know."
- **Unfinished reorganizations, layoffs, health, performance, pay: never pass on.**

**A rumor:** do not hunt for the source. Ask which question it is trying to answer, and answer that. If it is about you, wait until the anger has passed.

## 10. Other teams

- **Meet the other lead before you need them.** When something goes wrong, call.
- **Agree the kind of work at the start:**

| Mode | When | Limit |
|---|---|---|
| Work closely together | Unknown interface, discovery | One team at a time, with an end date |
| Use as a service | Stable, predictable | Little change at the boundary |
| Help them learn | One side lacks a skill | A few weeks, then leave |

- **Collaboration that never ends** points to a wrong boundary.
- **Write a page on your team:** what you own, how to ask, response time, current work, how you version. → `templates/team-api.md`
- **To get on their roadmap,** find what they already plan and attach your need. Offer an engineer. Ask for a trimmed first step.
- **They cannot do it? You do it in their code, by agreement.** → `templates/away-team-agreement.md`
- **They underdeliver:** ask what is in the way, offer help, then agree goals with their manager.
- **Two priorities collide:** the stakeholders decide together, not your team.
- **Escalate for a decision, never to blame.** Tell the other side first, or go together.
- **Never complain about them in front of your team.**
- **No unfunded orders to others.** If your change makes work for them, bring the tool or do the migration.
- **A provider listens to all and builds what helps most,** not each thing "just because a team has asked for them."

## 11. Engineering work and tech debt

What to do about debt: `technical-direction.md` §4. How to sell it:

1. **Reframe:** the effect, not the cleanup. "We need to refactor" becomes *each new payment type takes three weeks instead of one*.
2. **Relate:** their pain. Their late feature, support load, outage.
3. **Reinforce:** afterwards show the measured result.

- **Answer four questions:** "How big is that project? How important is it? Can you articulate the value of that project to anyone who asks? What would successful completion of the project mean for the team?"
- **A loan with interest, and sometimes a good one.**
- **Put it into the plan while the plan is being made,** with its price.
- **Two or three startling facts** beat a long list.
- **A document people can pass on.**
- **Pick the moment.** While customers leave over missing features, a cleanup push fails. After an incident or during planning it has a chance.
- **Weak case:** a system rarely changed, nothing enabled. "it probably isn’t worth the effort."
- **Never "stop everything and rewrite".** Repeated failure of small fixes does not prove that a big one will work.
