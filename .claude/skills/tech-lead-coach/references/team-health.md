# Team health

Contents: 1 Reading the team · 2 Safety · 3 Working agreement and process · 4 Focus and load · 5 Shared knowledge and unseen work · 6 Conflict · 7 Brilliant jerks and harmful behavior · 8 A team that works together · 9 Overtime and burnout · 10 Team shape · 11 Leaving, reorganizations, surprises · 12 Hiring input · 13 Remote · 14 Measuring

Text in double quotes is quoted word for word. Text in *italics* is suggested wording. Your own burnout or conflict with your manager: **work-coach**. Mental-health or legal matters: point to professionals and the manager.

## 1. Reading the team

Observe before you fix. Have a guess, look for evidence, then ask.

**Ask each person the same questions**
- What are our goals, and why these? Different answers mean unclear direction.
- "Do you know what you need to know?"
- "Do you feel like you're effective and able to respond in a timely fashion to the work you are asked to do?"
- Who fills the gaps? Who never asks for help?

**Look at:** time from start to release, tickets that never end, tone in reviews, incidents, calendars, who speaks in meetings, when the scope was last cut.

| Sign | Often means | First step |
|---|---|---|
| Busy, little finished | Hidden support work, too much at once | Make all work visible, limit open work |
| Everyone polite, no debate | Fear, or no interest | §2 |
| Silent, hollow agreement, quality falls | Exhaustion | Cut scope, recovery. More drive makes it worse |
| Loud objections | Unclear purpose, not heard | Explain, listen, adjust |
| All time goes on keeping things running | Neglected causes | Pause features briefly for the root cause |
| Each person works on their own thing | Load too high, too many areas | §4, §10 |
| A lively person goes quiet | Personal matter or leaving | An honest talk this week |
| "only Carol works on that, I have no clue how it works." | One point of failure | §5 |
| Someone keeps starting with new tools and finishes little | Avoidance, boredom | Talk about finishing |
| Tasks spill over every sprint | Coordination, not weak people | Look at overlaps, review time, absences |

- **Stabilize first.** One annoyance removed this week does more than a grand plan: "What’s slowing you down?"
- **When the cause is above you, say so.** Pretending costs trust.
- **Your own team might not need your last team's cure.**

## 2. Safety

A safe team is one "whose members are willing to take risks and make mistakes in front of one another." It is not comfort, and not a lower standard.

- **Go first.** "I'm sorry, I made a mistake." "Can you please explain this again?" "I’ve been here two weeks, and I still can’t figure this out."
- **Reaction to the first mistake sets the rule.** "It's always interesting to see how new people handle their first screw-up. We've all been there."
- **Ask what we can learn, not who did it.** In private speak about prevention; in front of the team say that failure is allowed. Failing at the same thing repeatedly is another matter.
- **No surprise at gaps** ("You've seriously never used Linux?").
- **Thank the bringer of bad news,** then deal with the news.
- **Check your debating style.** What was lively from a peer is frightening from a lead. "People are afraid to take risks or fail in front of you because they are scared of being publicly reprimanded in front of their peers."
- **Bad day?** Say so and take a break. "the leader is always on stage."
- **Apologize in one sentence.** "I’m sorry, I did not listen to you and I know I contributed to your frustration at this situation."
- **Test it:** at the start of a retrospective each writes 1–5, how comfortable they are speaking up. Low? That is today's topic.
- **It breaks fast.** One dismissal without explanation cost months. "intent doesn't erase impact".
- **Rank silences people.** Ask in the team: "Have you ever withheld opinions or ideas because you thought they weren’t good enough?"

## 3. Working agreement and process

→ `templates/working-agreement.md`

- **Write it with the team,** at the start and whenever someone joins or leaves: feedback, decisions, review time, what done means, focus hours, response times. Return to it: "Do we want to change this? Or recommit to it?"
- **Only rules you will uphold.** A rule nobody follows teaches that rules don't count.
- **Test a rule against people's lives.** Fixed core hours collided with family duties. The lead thanked the people who said so, redesigned them together, and used the flexibility too.
- **Spell out the unspoken:** how long to struggle before asking, when not to deploy, which safety steps nobody may skip.
- **The least process that ships.** Add when something real fails, and only there. Remove as well.
- **One question for each ritual:** "“Is this helping us get better, or is it slowing us down?” If it’s the latter, cut it."
- **Process does not repair missing leadership or talk.**
- **Signs of empty ritual:** forms filled in that nobody reads; a standup that is a report to you.
- **Keep the retrospective.** The other rituals change only through it. → `templates/retrospective.md`
- **Do not copy a famous company.** Its authors called one well-known model "only a snapshot of our current way of working".
- **No structure at all creates a hidden one,** where the loudest decide.

**Process or autonomy?** Views run from light structure for everyone to almost none. **Apply:** weight follows the cost of an error. Rare and dangerous gets a procedure; frequent and safe gets none.

## 4. Focus and load

- **An interruption costs its length plus the way back,** about fifteen minutes.
- **Two or three protected hours a day,** agreed by the whole team. In exchange, everyone is reachable at fixed times and one channel is for emergencies.
- **Before you interrupt:** "Can I continue to get work done while I wait for an answer?" Collect your questions. The lead is often the worst offender.
- **Support rotates by week.** Expect no design progress from that person. Design needs immersion, support "instant interruptibility".
- **One project per person** where you can. Say it as a goal; that alone reduces the splitting. Few will complain: "the people who suffer from this problem are all too likely to blame themselves."
- **The team has two products?** Count the switching in every estimate, pair when someone switches, put one product into maintenance, or hand it over. Raise it early if both keep growing.
- **Limit open work.** Finish or help finish before starting.
- **Too many areas?** Remove avoidable load first (manual deploys, configuration), then train, then ask for fewer areas. Believe the team about difficulty.
- **People who hide to work** (night commits, fake calendar entries) are showing you a broken day.
- **Overload is raised with numbers:** *We own four services and had 31 pages in October. Two of us did nothing else. Which can go, or what do we stop?*

## 5. Shared knowledge and unseen work

- **Two people for each critical part,** not everyone for everything. A first and a second owner, plus notes.
- **Ask per area:** "What if X got sick for a month—who could do X’s duties?"
- **How:** the second reviews each change there and shares on-call; an hour a week where the expert explains and the learners then do it; rotate the release.
- **To someone holding on to an area:** "You've done a great job owning this area, and now that it's more stable, I think it's a great opportunity to bring someone else in to take over. That way, you can focus on that new initiative we discussed."
- **A junior alone on a critical system** is a risk, not an opportunity.
- **Work that holds the team together** (notes, onboarding, chasing dependencies) lands on conscientious juniors and rarely counts. See who does it, rotate it, take some yourself, move juniors to technical work, and tell their manager.
- **List the thankless tasks and spread them evenly.** Nobody gets the old system for the fourth quarter in a row.
- **The people who build it, run it.** Splitting new work from maintenance removes the reason to build well.
- **Name prevention.** "No one celebrates when nothing happens."

## 6. Conflict

- **Normal while visible.** "as long as a conflict is visible, you don’t have too much to worry about." Danger starts when it goes underground.
- **On the work** it helps. On the person it harms. The turn comes when the talk is about who is right.
- **Look for three missing things: humility, respect, trust.** On whose side?
- **How far has it gone?** Tension nobody names → double messages → gossip → no direct talk → labels ("They are just an ivory tower architect!") → war. The later, the more help you need; some are beyond repair.

**What to do**
1. **Small and new:** ask each to speak to the other first. *Have you told them? What would you say?* Offer to rehearse.
2. **Asked for help, or it continues:** do not send them back alone. See each one alone, listen, take no side: what happened, how was it for you, what do you need?
3. **Together, with an open result.** Move each from the truth to how they experienced it. Agree one or two concrete behaviors.
4. **Look at the setup:** unclear ownership, competing goals, one promotion for two people.
5. **Follow up in two weeks.**
6. **To the manager:** discrimination, harassment, threats, power differences, no progress.

- **They cannot pair?** Change the method. Two people attacked the same bug from opposite ends and met with findings.
- **A private reason stays private.** Colleagues were angry about someone's absences; the lead did not disclose the illness, took the missing backup plan on themselves, and made one with the team.
- **The colleague whose ideas everyone jokes about** is also a conflict. Look at one of the ideas.
- **Joint tasks help more than talk** when two people distrust each other without a topic.

## 7. Brilliant jerks and harmful behavior

- **Nobody's output is worth it.** People route around the person, stop proposing, and leave.
- **First: has anyone told them?** One person whom all avoided had never heard it. "When a peer told this person, their behavior changed."
- **In the moment, calmly:** "Please do not speak to people that way; it is disrespectful." Bystander form: "Hey, that didn't sit right with me". Too late? "Look, I feel this hanging in the air and I wish I'd addressed it at the time, but I want to go back to it."
- **Then alone:** strength, exact behavior, effect, expectation. *Your designs are the best we have. In the last three reviews you called work stupid, and two people now ask others for review. I need questions instead of verdicts, starting this week.*
- **"Who complained?"** Stay with what you saw: *I was there, and I'm raising it myself.* Don't add that you can't speak for others: it tells them that someone did.
- **Show the cost to them:** it keeps them from the influence they want.
- **They may be right on the topic.** Take the idea; the behavior still changes.
- **Dates and examples to the manager early.** Consequences are the manager's. Expect several talks: up there one sees only someone who delivers.
- **Never make them lead or mentor to fix them** without asking the junior.
- **Don't hire them.** "The best way to avoid brilliant jerk syndrome is to simply not hire one."
- **Order of protection:** the team, each person, then you.
- **Quieter harm:** hiding work, taking others' tickets, undoing agreements in private. Ask first what they fear. If it is deliberate, more talk does not fix it: "accountability does."
- **Harassment or discrimination:** not yours to mediate. Report it by the company's route and stand by the person.

## 8. A team that works together

- **You cannot force it.** You can stop what prevents it: "defensive management", "bureaucracy", "physical separation", "fragmentation of people’s time", "quality reduction of the product", "phony deadlines", "clique control".
- **A good retrospective question:** *How would we make sure this team never works?*
- **An early, small, shared success,** a piece that needs everyone.
- **Work that people can be proud of.** A team made to ship something bad falls apart after it.
- **Many visible finishes,** each celebrated with all who contributed.
- **A shared purpose, not a common enemy.** Teams built on being better than others break when the leader goes.
- **Give the team a problem to own, not a tool.** "We are the team that provides version control to the company".
- **Get out of the way** for a defined block, and don't call.
- **Reasons, not slogans.** Posters and vague promises lower morale.
- **Meaning is close at hand:** forward the customer's thank-you.
- **Do not break up a team that works.** Offer it the next project.
- **Close teams can shut people out.** Check how the newest member and the one who is different are doing.
- **Eat or do something together,** at a time carers and remote people can join.

**Motivation, person by person:** in a rut, new challenge; distracted, smaller steps; neither, leave them alone. Autonomy, mastery and purpose, once pay is fair.

## 9. Overtime and burnout

- **Exceptional, short, with a date and time off after.** "Throughout the effort there will be more or less an hour of undertime for every hour of overtime."
- **It splits the team** into those who can and those who can't. → `examples/worked-scenarios.md` §4
- **If it happens:** be there, share the work, plan shifts, then find out why it was needed.
- **Never fund a bad plan with weekends.** "Your poor planning should not constitute an emergency for your team."
- **They do what you do.** Schedule late messages for the morning. Take real leave. "If you overwork, they overwork."
- **Stop the person who never stops.** They don't complain; they quit.
- **Signs:** fewer ideas, missed dates that used to be kept, short temper, tiredness. *You've been on every incident this month. What can I take off you?*
- **Treatment is less work, not a social event.** Name it, move dates, share the load, get the manager to act.
- **No contact with people on leave.**

## 10. Team shape

- **Size: five to nine.** Other views: six to eight, up to ten or twelve; four is small, and beyond that trust thins. For a working group, seven at most.
- **Ways of working break as you grow,** around 10, 30 and 100 people. Expect it.
- **Mix of experience.** All seniors compete and debate; all juniors lean on you alone. Ask what is not getting done because of the mix before you ask for two seniors.
- **All the skills to deliver** in the team, and no skill in only one person.
- **Four kinds of team:** one that delivers a stream of value (the normal case), one that builds others' skill for a while, one for a specialist part, one that provides a platform.
- **Tell the manager when you see:** others waiting on you; work planned by who knows it, not by priority; releases getting slower over a year; nobody able to see the whole. Bring symptoms, waiting times and options.
- **Awkward contact is a signal.** Hours of chat to use a service means a bad boundary.
- **New people slow you first.** Say so to stakeholders.

## 11. Leaving, reorganizations, surprises

- **Someone wants to leave:** talk about the cause. Overload you can change. Say honestly what you can't.
- **After someone leaves,** see each remaining person within days; departures follow departures. Renegotiate what the team can deliver.
- **Sudden change or layoffs:** say what you know and what you don't. More 1:1s. Promise only what you control: never that jobs are safe.
- **Leads agree on the principles before anyone speaks,** or people compare stories.
- **People react differently:**

| You see | Do |
|---|---|
| A flat no | Let it out; heard now, they help later |
| Attack | Tell them first and alone next time; ask what matters most to them |
| Silence | Go to them first |
| Many questions | Answer; it brings the room to facts |
| "I’ve got this" | Check later. They may fall hardest |
| "It's my fault" | Explain the real cause |
| Despair | Something small to build |
| "I quit" | The same day: why close so many doors at once? Then listen |

- **A strong person dealing with loss or illness:** time and room first; ask what may be shared; redistribute; move the date.
- **A new manager above you:** ask for expectations and style, introduce the team, tell the team yourself.

## 12. Hiring input

- **Know why:** which outcome is missing? Look for someone inside first.
- **Criteria before candidates,** written, per rating. "Fit" means named behaviors: "What are the values of this team, and where have you noticed any match or mismatch?" Liking someone is not evidence.
- **Hold the bar.** Not the best of today's group, but good enough by the criteria.
- **A sample of real work,** short, in a language they know, with a choice of format. Not everyone has free time or public code.
- **Ask what they did,** not how big the project was. "What could you have done differently to achieve a different outcome?"
- **Warning signs:** blames former colleagues, no examples, cannot say *I don't know*.
- **Watch the pull to people like you.** Ask for a wider group of candidates.
- **Each interviewer writes notes before the discussion.**
- **Tell the team's story well,** and honestly. Two engineers should give the same answer about what the team does and where it goes.
- **Keep contact after the yes:** first projects, why they matter, why this person.

## 13. Remote

- **People elsewhere pay a tax** in context and influence. Your job is to lower it.
- **Decisions in writing, in the open channel.** Corridor decisions don't count until posted.
- **Emotion and conflict by voice or video.** More than ten messages back and forth: call.
- **Agree hours, overlap and response times.** No duty to answer outside them.
- **Create the casual contact on purpose,** and meet in person at the start and a few times a year.
- **Second-language colleagues:** plain words, few idioms, a glossary.
- **Contractors are teammates:** same standups, same design talks.

## 14. Measuring

- **Teams, never persons.** "A team doesn’t have “performance”; a team has productivity." A published list of review times made the slowest reviewer approve unread; that person had been catching most bugs.
- **Lines, commits, tickets and points per person mislead.** "That’s like asking which musician in a band played the most notes."
- **Velocity is for your own capacity.** No targets, no comparison.
- **Asked for individual numbers:** offer team flow and quality, and say why. Data used once against a person will never be honest again.
- **Conversation finds the individual problem** earlier than numbers.
- **A two-minute anonymous pulse:** how often two free hours, what do you wait for, "“If I could change one thing about how we work, I would…”" Fix one thing in two weeks, ask again.
- **Health check:** goals known; work finishes; people help each other; open disagreement; juniors speak; few leave; others want to join.
