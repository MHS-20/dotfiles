# Starting a task and estimating

Contents: 1 Understand why · 2 Clarify requirements · 3 Definition of done · 4 Break it down · 5 Estimate · 6 Padding (disagreement) · 7 Hold the estimate, trade scope · 8 Saying no and adding work · 9 Iterate and ship · 10 When behind

## 1. Understand why before how

- **Ask what problem the work solves and how success will be measured.** Before: "Is this the right problem to solve? What evidence suggests this problem matters…?" During: "What's the minimum viable approach that will provide meaningful feedback?" After: "How will I know this work was successful? What metrics or user behaviors should change?"
- **Let the "why" set the rigor.** An experiment can be scrappy, while core business logic needs robustness.
- **Question the request, not the person.** "Make padding 4px wider" might really be an app-wide accessibility problem. A PM asking for a drop-off report might be better served by fixing the drop-off.
- **Look for a "minimum lovable product"** and edge cases you can handle without engineering work.
- **Special case: when you're new, understand before you rewrite.** Chesterton's fence applies: find out why something exists before removing it.

## 2. Clarify requirements

- **Treat the first statement of need as "an invitation to explore", not a spec.** The mistake new developers make is to "take this statement of need and implement a solution for it."
- **Ask edge-case questions.** For "free shipping on orders ≥ $50": does the $50 include tax or shipping? Does it cover ebooks? Which shipping types? International? How often will $50 change? Then show consequences, such as overnight shipping on a $25 book. **"Deliver facts, and let the client make the decisions."**
- **Get feedback with mockups:** "is this what you meant?" → "so more like this?"
- **Write a short spec if there isn't one.** Cover behavior, edge cases, and what's out of scope, in 1–2 pages of bullets, then confirm it with the PM. "This hour-long exercise could save days of work." **Push back on starting until you understand how it should work.**
- **State assumptions explicitly** and validate them early rather than last. Unvalidated assumptions cause late rework. Record them in the ticket.
- **Use the PM's words.** Keep a glossary of domain terms.
- **Bring engineering facts to product discussions:** "We can implement variant A in two days, but variant B will take two weeks due to backend complexity." / "We have an existing service that almost does this… 10% of the effort."

## 3. Definition of done

- **Write done-criteria before starting, and stick to them.** *Why:* this prevents gold-plating and "just one more feature".
- **"When it's done, it's properly done."** Check yourself: do bugs appear after you ship? Did you write a test plan? Did you list unsupported edge cases? Did you add tests, monitoring and alerting?
- **Write the test plan at planning time** and share it with the PM, QA or a peer. They'll find edge cases you missed. Test design itself belongs to the **testing** skill.
- **Say what "done" means when you report it:** "Done pending function testing, production testing, and final documentation review."
- **Good enough isn't sloppy.** It must meet requirements, performance, privacy and security. Involve users in quality/scope trade-offs. Stricter domains such as pacemakers or widely used libraries leave less room.
- **Quality shortcuts are fine for prototypes and time-critical fixes, not for core logic or code that changes often.**

## 4. Break it down

- **Break work down into epics, then tasks, then subtasks. Stop when each piece is clear to you.** Split by scaffolding / logic / UI, or golden path first with edge cases as separate tasks. "Challenge yourself to make them even smaller!"
- **If you can't break it down, you're missing information.** Go get it now.
- **Order the work so you reach something testable end-to-end soonest.**
- **Change, add and remove tasks freely.** "The goal is to build software that solves customers' problems, not to close tasks."
- **Pseudocode or sketch before coding non-trivial pieces, and try more than one approach.** "Don't settle for the first design you think of."
- **Before an elaborate solution, stop and think like your manager:** "What else is everyone working on? Who else will benefit…? Does anyone else need to benefit from this solution?" Ask reviewers outright: "Am I over-engineering this?"

## 5. Estimate

- **Estimate. It's a learnable skill.** Reliable engineers "give accurate estimates and are clear about 'unknowns' and delays." Not being able to estimate a year in "is a big sign of problems."
- **Estimate from the breakdown and sum the pieces.** Example login page: 12 + 4 + 4 + 1 + 0.5 + 1 = 22.5 h, so say "3 days".
- **Write down assumptions and dependencies next to the number,** such as "backend auth endpoint works" or "design final by Tuesday". *Why:* most developers "silently assume the best scenario".
- **Match the method to the kind of work:**

| Work | Estimate by |
|---|---|
| Like something you've done | your past actuals |
| Like a teammate's past work | their breakdown, plus extra since it's your first time |
| Refactoring | past baseline, ask around, or timebox |
| Greenfield in a known stack | breakdown; the main risk is unclear requirements |
| Integrating an unknown system | prototype first; else give an ideal and a worst-case number |
| Mature tech you don't know | ask someone experienced (with "a pinch of salt"), pair, or timebox the learning |
| New, immature tech | prototype before giving any number |
| Several unknowns | split until each task has only one unknown |

- **Include testing, monitoring and alerting in the estimate.** *Why:* if they're separate line items, stakeholders want to skip them. "Don't negotiate over this part; just do it."
- **Measure how long you actually take** with a time catalog or pomodoro counts, and calibrate against it. *Why:* people overcommit because they never measured.
- **Allow time for the estimate itself, use more than one method, and re-estimate as you learn.**

## 6. Padding (disagreement)

| Position |
|---|
| Add time for first-time work; under pressure give the worst case to win a prototype timebox |
| Developers are 20–30% optimistic. Fix it with low-level detail, several methods, and re-estimation |
| "Estimates aren't negotiable"; never lowball to get approval |
| Round 22.5 h up to 3 days (small buffer) and list assumptions |
| Plan with slack (9 of 10 pomodori), based on measured capacity |
| Under-promise, over-deliver |

**Apply:** don't add a hidden fudge factor. Give a range or a confidence level ("3 days if the auth API behaves, up to 5 if not"), name the assumptions that drive the high end, and round up to the natural unit. Use the worst-case number only when you need a prototype timebox. Re-estimate openly as soon as an assumption breaks.

## 7. Hold the estimate, trade scope

- **When pressed for a shorter date, change scope, not the number.** Script: "I can't 'negotiate' how long it will take; that's like negotiating how many feet are in a mile… We can, however, negotiate other aspects of the project… eliminate features, reduce performance, develop the project in increments, or use fewer people and a longer schedule." *Why:* Bert caved from 8 people/6 months to 6/4 and lost credibility.
- **Never underestimate to get a project approved.** That is "covertly stealing management's authority." If you believe in the project, argue its other benefits.
- **Use real levers,** such as "cut this one feature in half that we haven't started", rather than the time/quality/features triangle.
- **For an impossible-looking request,** ask whether it's insane or merely hard, whether there's a glimpse of a plan, what the asker has at stake, and whether you respect them.

## 8. Saying no and taking on extra work

- **Say "Yes, I'd like to help, BUT…"** "Yes, I'd like to help, BUT I'm working on implementing the Zeno feature, which is my #1 priority. I can either look at this when I've finished my pull request, or I will have to push back on my commitment to get the Zeno feature done on time because I can't do both."
- **Make trade-offs explicit when your boss adds work:** "I can get this extra coding done this week, like you asked, but it means I'll have to set aside the unit tests I was writing. Is that still okay?"
- **Respond to scope creep with questions:** "I can add that feature, but it will require two additional weeks. Should we adjust the deadline or remove something else from the current scope?"
- **Never promise what you can't deliver.** Say yes only with "a definite, workable, practical, realistic plan".
- **Keep requests taken on no greater than requests completed.** *Why:* every dropped small request gets judged as "Didn't follow up. Doesn't care."
- **When signed up for something you can't succeed at, ask for help:** "Hey, I have no idea how to be successful here. I care about being successful, and so should you. Help."
- **Push back on quality cuts that cross your bar.** Ask for scope or time instead. With security: "If we launch this way, we risk a security breach that could cost us users and compliance fines. How about we take two extra weeks to do it safely?"
- **Challenge low-value assignments with data, politely:** "This feature is projected to be used by less than 2% of users—meanwhile, 30% of users are complaining about load times…"
- **Use an effort-vs-impact view:** do high-impact/low-effort first, plan high/high, drop low-impact/high-effort.

## 9. Iterate and ship

- **Ship something almost daily, in small standalone chunks and small PRs.** "If the answer is weeks and not hours or a day or two… 'slow and steady.' In the worst case, delete '…and steady'."
- **When not to:** research, tooling or infra work, some big refactors and prototypes need longer stretches. Share the outline of each step anyway, so feedback still arrives.
- **Timebox research, then start** (e.g. two days), and share a proof of concept within a week. Two-way-door decisions are cheap to reverse.
- **Prototype to beat a blank page or to settle a debate,** then throw the prototype away.
- **"Worse is better" has limits:** ship less functionality first, but "Worse is not better from a qualitative perspective."
- **Don't reinvent the wheel on project time.** Use a vetted library and learn its internals on your own time. Custom code needs a reason: a core dependency risk, a roadmap mismatch, or security. Build vs buy at design level (total cost of ownership, library checklist) → **design-decisions** `references/tradeoff-analysis.md` §8.

## 10. When you're behind

- **Don't hope to catch up.** Overruns grow toward the end of a project.
- **Report early and bring options:** cut scope (must-have / nice-to-have / optional), ship a cheaper version, accept a deliberate hack plus a planned fix, or ask another team.
- Script: "I can't deliver what we originally agreed to, but I've come up with three scenarios I feel we can achieve, given where we are right now." More in `status-and-standups.md`.
