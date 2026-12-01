# Starting a task and estimating

Contents: 1 Understand why · 2 Clarify requirements · 3 Definition of done · 4 Break it down · 5 Estimate · 6 Padding (disagreement) · 7 Hold the estimate, trade scope · 8 Saying no and adding work · 9 Iterate and ship · 10 When behind

## 1. Understand why before how

- **Ask what problem the work solves and how success will be measured.** Before: "Is this the right problem to solve? What evidence suggests this problem matters…?" During: "What's the minimum viable approach that will provide meaningful feedback?" After: "How will I know this work was successful? What metrics or user behaviors should change?" [ESE ch. 1, 8; PP Tip 96]
- **Let the "why" set the rigor.** An experiment can be scrappy, while core business logic needs robustness. [ESE ch. 1, 4]
- **Question the request, not the person.** "Make padding 4px wider" might really be an app-wide accessibility problem. [SWEG ch. 26] A PM asking for a drop-off report might be better served by fixing the drop-off. [ESE ch. 8]
- **Look for a "minimum lovable product"** and edge cases you can handle without engineering work. [SWEG ch. 5]
- **Special case: when you're new, understand before you rewrite.** Chesterton's fence applies: find out why something exists before removing it. [SEG ch. 3]

## 2. Clarify requirements

- **Treat the first statement of need as "an invitation to explore", not a spec.** The mistake new developers make is to "take this statement of need and implement a solution for it." [PP Tips 75–76]
- **Ask edge-case questions.** For "free shipping on orders ≥ $50": does the $50 include tax or shipping? Does it cover ebooks? Which shipping types? International? How often will $50 change? Then show consequences, such as overnight shipping on a $25 book. **"Deliver facts, and let the client make the decisions."** [PP Topic 45]
- **Get feedback with mockups:** "is this what you meant?" → "so more like this?" [PP Tip 77]
- **Write a short spec if there isn't one.** Cover behavior, edge cases, and what's out of scope, in 1–2 pages of bullets, then confirm it with the PM. "This hour-long exercise could save days of work." **Push back on starting until you understand how it should work.** [SWEG ch. 11]
- **State assumptions explicitly** and validate them early rather than last. Unvalidated assumptions cause late rework. Record them in the ticket. [SSSE ch. 7–8]
- **Use the PM's words.** Keep a glossary of domain terms. [PP Tip 80]
- **Bring engineering facts to product discussions:** "We can implement variant A in two days, but variant B will take two weeks due to backend complexity." / "We have an existing service that almost does this… 10% of the effort." [ESE ch. 4]

## 3. Definition of done

- **Write done-criteria before starting, and stick to them.** *Why:* this prevents gold-plating and "just one more feature". [ESE ch. 5; SDLM ch. 37]
- **"When it's done, it's properly done."** Check yourself: do bugs appear after you ship? Did you write a test plan? Did you list unsupported edge cases? Did you add tests, monitoring and alerting? [SWEG ch. 11]
- **Write the test plan at planning time** and share it with the PM, QA or a peer. They'll find edge cases you missed. Test design itself belongs to the **testing** skill. [SWEG ch. 11]
- **Say what "done" means when you report it:** "Done pending function testing, production testing, and final documentation review." [SDCH ch. 33]
- **Good enough isn't sloppy.** It must meet requirements, performance, privacy and security. Involve users in quality/scope trade-offs. Stricter domains such as pacemakers or widely used libraries leave less room. [PP Tip 8]
- **Quality shortcuts are fine for prototypes and time-critical fixes, not for core logic or code that changes often.** [ESE ch. 1]

## 4. Break it down

- **Break work down into epics, then tasks, then subtasks. Stop when each piece is clear to you.** Split by scaffolding / logic / UI, or golden path first with edge cases as separate tasks. "Challenge yourself to make them even smaller!" [SWEG ch. 7]
- **If you can't break it down, you're missing information.** Go get it now. [SDLM ch. 46]
- **Order the work so you reach something testable end-to-end soonest.** [SWEG ch. 7]
- **Change, add and remove tasks freely.** "The goal is to build software that solves customers' problems, not to close tasks." [SWEG ch. 7]
- **Pseudocode or sketch before coding non-trivial pieces, and try more than one approach.** "Don't settle for the first design you think of." [CC ch. 9; SSSE ch. 7]
- **Before an elaborate solution, stop and think like your manager:** "What else is everyone working on? Who else will benefit…? Does anyone else need to benefit from this solution?" Ask reviewers outright: "Am I over-engineering this?" [SSSE ch. 2; ESE ch. 5]

## 5. Estimate

- **Estimate. It's a learnable skill.** Reliable engineers "give accurate estimates and are clear about 'unknowns' and delays." Not being able to estimate a year in "is a big sign of problems." [SWEG ch. 7; SSSE ch. 7]
- **Estimate from the breakdown and sum the pieces.** Example login page: 12 + 4 + 4 + 1 + 0.5 + 1 = 22.5 h, so say "3 days". [SSSE ch. 7; CC ch. 28]
- **Write down assumptions and dependencies next to the number,** such as "backend auth endpoint works" or "design final by Tuesday". *Why:* most developers "silently assume the best scenario". [SSSE ch. 7]
- **Match the method to the kind of work:** [SWEG ch. 7]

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

- **Include testing, monitoring and alerting in the estimate.** *Why:* if they're separate line items, stakeholders want to skip them. "Don't negotiate over this part; just do it." [SWEG ch. 11]
- **Measure how long you actually take** with a time catalog or pomodoro counts, and calibrate against it. *Why:* people overcommit because they never measured. [OYTC ch. 6–7; SDLM ch. 38]
- **Allow time for the estimate itself, use more than one method, and re-estimate as you learn.** [CC ch. 28]

## 6. Padding (disagreement)

| Position | Source |
|---|---|
| Add time for first-time work; under pressure give the worst case to win a prototype timebox | SWEG ch. 7 |
| Developers are 20–30% optimistic. Fix it with low-level detail, several methods, and re-estimation | CC ch. 28 |
| "Estimates aren't negotiable"; never lowball to get approval | CC ch. 33 |
| Round 22.5 h up to 3 days (small buffer) and list assumptions | SSSE ch. 7 |
| Plan with slack (9 of 10 pomodori), based on measured capacity | SDLM ch. 37–38 |
| Under-promise, over-deliver | SWEG ch. 11 |

**Apply:** don't add a hidden fudge factor. Give a range or a confidence level ("3 days if the auth API behaves, up to 5 if not"), name the assumptions that drive the high end, and round up to the natural unit. Use the worst-case number only when you need a prototype timebox. Re-estimate openly as soon as an assumption breaks.

## 7. Hold the estimate, trade scope

- **When pressed for a shorter date, change scope, not the number.** Script: "I can't 'negotiate' how long it will take; that's like negotiating how many feet are in a mile… We can, however, negotiate other aspects of the project… eliminate features, reduce performance, develop the project in increments, or use fewer people and a longer schedule." *Why:* Bert caved from 8 people/6 months to 6/4 and lost credibility. [CC ch. 33]
- **Never underestimate to get a project approved.** That is "covertly stealing management's authority." If you believe in the project, argue its other benefits. [CC ch. 33]
- **Use real levers,** such as "cut this one feature in half that we haven't started", rather than the time/quality/features triangle. [SDCH ch. 33; OYTC ch. 11]
- **For an impossible-looking request,** ask whether it's insane or merely hard, whether there's a glimpse of a plan, what the asker has at stake, and whether you respect them. [SDCH ch. 14]

## 8. Saying no and taking on extra work

- **Say "Yes, I'd like to help, BUT…"** "Yes, I'd like to help, BUT I'm working on implementing the Zeno feature, which is my #1 priority. I can either look at this when I've finished my pull request, or I will have to push back on my commitment to get the Zeno feature done on time because I can't do both." [SWEG ch. 7]
- **Make trade-offs explicit when your boss adds work:** "I can get this extra coding done this week, like you asked, but it means I'll have to set aside the unit tests I was writing. Is that still okay?" [OYTC ch. 6]
- **Respond to scope creep with questions:** "I can add that feature, but it will require two additional weeks. Should we adjust the deadline or remove something else from the current scope?" [ESE ch. 5]
- **Never promise what you can't deliver.** Say yes only with "a definite, workable, practical, realistic plan". [OYTC ch. 6; SWEG ch. 2]
- **Keep requests taken on no greater than requests completed.** *Why:* every dropped small request gets judged as "Didn't follow up. Doesn't care." [SDCH ch. 2]
- **When signed up for something you can't succeed at, ask for help:** "Hey, I have no idea how to be successful here. I care about being successful, and so should you. Help." [SDCH ch. 2]
- **Push back on quality cuts that cross your bar.** Ask for scope or time instead. With security: "If we launch this way, we risk a security breach that could cost us users and compliance fines. How about we take two extra weeks to do it safely?" [ESE ch. 8; SDLM ch. 10]
- **Challenge low-value assignments with data, politely:** "This feature is projected to be used by less than 2% of users—meanwhile, 30% of users are complaining about load times…" [ESE ch. 8]
- **Use an effort-vs-impact view:** do high-impact/low-effort first, plan high/high, drop low-impact/high-effort. [ESE ch. 8; ACC ch. 2]

## 9. Iterate and ship

- **Ship something almost daily, in small standalone chunks and small PRs.** "If the answer is weeks and not hours or a day or two… 'slow and steady.' In the worst case, delete '…and steady'." [SWEG ch. 11; PP Tip 83]
- **When not to:** research, tooling or infra work, some big refactors and prototypes need longer stretches. Share the outline of each step anyway, so feedback still arrives. [SWEG ch. 11]
- **Timebox research, then start** (e.g. two days), and share a proof of concept within a week. Two-way-door decisions are cheap to reverse. [ESE ch. 5]
- **Prototype to beat a blank page or to settle a debate,** then throw the prototype away. [PP Tip 61; ACC ch. 7; OYTC ch. 14]
- **"Worse is better" has limits:** ship less functionality first, but "Worse is not better from a qualitative perspective." [ACC ch. 7]
- **Don't reinvent the wheel on project time.** Use a vetted library and learn its internals on your own time. Custom code needs a reason: a core dependency risk, a roadmap mismatch, or security. Build vs buy at design level (total cost of ownership, library checklist) → **design-decisions** `references/tradeoff-analysis.md` §8. [SSSE ch. 7; ESE ch. 5]

## 10. When you're behind

- **Don't hope to catch up.** Overruns grow toward the end of a project. [CC ch. 28]
- **Report early and bring options:** cut scope (must-have / nice-to-have / optional), ship a cheaper version, accept a deliberate hack plus a planned fix, or ask another team. [CC ch. 28; SWEG ch. 11; OYTC ch. 10]
- Script: "I can't deliver what we originally agreed to, but I've come up with three scenarios I feel we can achieve, given where we are right now." [OYTC ch. 10] More in `status-and-standups.md`.
