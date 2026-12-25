# Stuck and asking for help

Contents: 1 Notice you're stuck · 2 Unblock yourself first · 3 When to ask (disagreement) · 4 How to ask · 5 What to ask for · 6 Where to ask · 7 Waiting on others and escalating · 8 Blocker cheatsheet · 9 After you get help

## 1. Notice you're stuck

- **Admit you're blocked after 30 minutes without meaningful progress, or an hour at most.** Progress means getting closer to the feature or the root cause, not reading one more framework doc. *Why:* "I'm so close… six hours later, you're still stuck."
- **Treat frustration, dread or "walking uphill in mud" as a signal, not a reason to grind harder.** The design may be wrong, or you may be solving the wrong problem.
- **When frustrated, set limits on the activity:** "If I don't solve the problem using this approach within the next 30 minutes, I'll take 10 minutes to brainstorm about different approaches and try the best one for the next hour."
- **Normalize it.** Hours lost to a missing comma are "no sign of 'juniority'", and nearly everyone feels like an impostor early on. Feeling stuck is not evidence you're bad at this.

## 2. Unblock yourself first (minutes, not hours)

Run these steps, roughly in this order, inside your time box:
1. Read the whole error message and stack trace. Read the docs, asking whether you're "using a language feature… in a way it wasn't designed for?"
2. Search with several phrasings, including the internal Q&A site, wiki and chat history.
3. For code your team owns, read the source history and recent commits.
4. Rubber-duck it, or draw the problem on paper.
5. Revert to the last working state and redo it in small steps.
6. Take a short break. Distracted people do better on complex problems.
7. If it's a bug, switch to `debugging-process.md`.

An AI tool can suggest hypotheses, but verify every answer. Check the data policy before pasting company code or data into it.

## 3. When to ask (disagreement)

| Position |
|---|
| Admit you're blocked after 30–60 min, then ask your team |
| Give up on a bug after ~15 min with no progress and switch approach; set a 30-min/1-h budget |
| "One of the biggest mistakes that beginners make is not to ask for help when they're stuck… Don't fall into this trap!" |
| Exhaust self-learning "within a reasonable amount of time", then ask |
| No time rule. Never asking and always asking both fail; use a checklist |
| People ask too little "for fear of being 'exposed'" |
| Juniors start with a high "goodwill balance" that trivial questions drain |

**Apply:**
- **Default:** do 15–30 minutes of the self-help steps in §2, then ask. At 60 minutes, ask even if it feels early.
- **Ask immediately** for missing context only a person has (owner, access, intent of a requirement), anything security-, data-loss- or customer-impacting, and HR, legal or personnel matters.
- **Ask at the start** when doing something for the first time, such as your first service or first deploy. Ask for the map, not the answer (§5).
- **Stretch the time box** only when the struggle itself is the learning goal and nothing is waiting on you.
- **During onboarding** (first ~3–6 months), ask more. Ramping up at Google is quoted as about six months.

## 4. How to ask

- **Come prepared:** "Explain the problem clearly, summarize what you've tried so far, and what your next step would be if they cannot help."
- **Respect their time.** If they're busy, ask for "a quick pointer".
- **Use the team channel first** so the answer helps others and anyone available can respond: "Hey, I'm stuck on this problem. Can anyone lend a hand, perhaps pair with me on it?"
- **Say what you don't know plainly:** "I don't know what that is; could you explain it?" Don't nod along. In a conversation, ask for clarification right away even if it's embarrassing.
- **Ask to pair.** It isn't an admission you can't do the job. Be flexible about their schedule, and thank them in front of others.
- **Avoid hiding work until it's perfect.** Insecurity is the usual reason people don't ask. The fix is to show work early.

Template for a written ask (chat or doc):
```
Context: <task + why it matters / deadline>
Problem: <exact symptom, error text, link>
Tried: <1–3 things and what happened>
Hypothesis / next step if no help: <what I'll try next>
Ask: <a pointer / 15-min pairing / who owns X?>  — by <when, if blocking>
```

## 5. What to ask for: the map, not the answer

When doing something for the first time, such as your first microservice:
- **Ask for:** a walkthrough of an existing example, the written standards, the list of technologies used.
- **Avoid asking for:** a copy of the code to modify, help coding the skeleton, or a one-off fix you don't understand. *Why:* fast now, but you'll be back next time, and copying without understanding is "parroting".
- When a senior answers with Socratic questions, they're doing it on purpose. Build the mental model yourself.

## 6. Where to ask

| Channel | Use for | Note |
|---|---|---|
| Team chat | quick questions, "who owns X?" | smaller group, feels safer to newcomers |
| Topic chat or mailing list | broader expertise | **post the answer back** when you find it |
| Internal Q&A, Stack Overflow | reusable questions | read past issues first, include repro steps |
| Office hours | ambiguous problems where you don't know what to ask yet | |
| Onboarding buddy or mentor | "dumb" questions, culture | get one even if not assigned |
| Your manager | access, priorities, conflicts, cross-team blockers | |

## 7. Waiting on others and escalating

- **Escalate in four steps: Explain → Ask → Warn → Escalate.** First check the local norm with your manager.
  - *Explain:* "Joe, I really need you to take a look at this code review as soon as possible, as this is blocking the last piece of work on the Zeno project… if the code isn't merged by tomorrow, we will miss the deadline."
  - *Ask:* "Can you please give me an update on where you are with the code review? I appreciate you have lots of things on your plate. Can you tell me when you think you'll get around to it?"
  - *Warn:* "If you won't be able to do the code review by the end of the day, I'll be pinging your manager…"
  - *Escalate* to your manager, theirs, or both. Afterwards, thank them publicly.
- *Why:* jumping straight to a director over an unread four-hour-old chat damaged a relationship for little gain, and "Good relationships are more important long-term, than getting a task done a bit quicker."
- **Before escalating an issue to your boss, run the checklist:** Is it mine? Can I handle it? How big is it? Does it touch my boss's hot buttons? Upside of solving it alone? Downside of failing alone? Will I learn?
- **Bring a plan and options, not just the problem.**
- **Insist on actual help.** If the same blocker comes up two 1:1s in a row with no action, ask directly for what you need and by when.
- **If you're split across projects with conflicting priorities,** find someone above both who can decide.
- **Frictionless channels:** "If you have to wait a week for the team meeting to ask your question or share your status, that's an awful lot of friction." Ask in chat now.

## 8. Blocker cheatsheet

| Blocker | Do |
|---|---|
| Unclear task | name exactly what info is missing and ask the PM or lead |
| Don't know who owns X | `git blame` the relevant line, ask your lead, keep a contacts list and share it |
| New language or framework | learn just enough for the task, ask for recommended resources, find internal docs and the authors |
| Nonsense error | try yourself, then pair; ask the owning team if it's an internal component |
| Build or CI failure | ask the build owners for pointers; offer to do the fix and ask only for pairing |
| Waiting on another team | tell them they're blocking, inform your manager, work around or pause |
| Access or permissions | your manager first, then tenured colleagues who went through it |
| Misleading docs | fix them (even another team's) and notify the owner |
| Outage stopping your work | flag it, since you may be the first to notice |
| Flaky test | pair, ask in chat (fixing it: testing skill) |
| Waiting on review | ping reviewers directly, escalate after a reasonable time |
| Can't reproduce a bug | add logging, ask the reporter for details |
| Decision paralysis | ask "what's the worst that could happen?"; if it's cheap and reversible, pick the 90% option and steer while moving |

## 9. After you get help

- **Write down what you learned and share it** (team wiki, FAQ, cheat sheet). The next newcomer will ask the same thing. Never ask the same question twice.
- **Thank the helper, publicly when it fits.** This tops up your goodwill.
- **Pay it forward:** answer others' questions kindly, with no "feigned surprise" ("What?! I can't believe you don't know…").
- **Avoid working alone for weeks.** Ask a teammate to be your project buddy (daily check-in, plan review, code reviews). If they decline, make the case to your manager.
