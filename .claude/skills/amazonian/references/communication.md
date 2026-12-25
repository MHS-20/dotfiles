# Communication

## Asking a question (the good ask)
Ask in the team channel unless it's personal or only one person knows. One message, containing:
1. What you're trying to do (goal, not just the step).
2. What you tried and what happened (links, error, commands).
3. Your best guess.
4. The specific question, and urgency.
"Hi, quick question?" and then waiting is the anti-pattern; so is a 40-line message without a question.

When to ask:
- **Immediately**: prod/customer impact, security, anything touching data you could destroy, permissions/access, you are blocking someone, a team convention you can't infer.
- **After 30–60 min of real effort**: build/env setup, codebase understanding, unclear errors.
- **Batch**: non-urgent "why is it like this" questions go to your 1:1 or onboarding buddy.
- Asking the same thing twice is the real problem, not asking: write the answer down (notes / fix the wiki).
- Asking partner teams for specifics is normal: "start by asking more questions than you normally do with your colleagues. These questions help minimize the assumptions and surprises. Second, don't just trust. Instead, trust and verify." Once that's the norm, "asking for details is no longer seen as a challenge to someone's competence."

## Status updates
- Give them before they're asked. Default rhythm: standup plus a short written weekly note to your manager if the team has no other mechanism.
- Format: **Done / Next / Risks-Blocked (with ask)**. Facts, links to CRs/tickets.
- Lead with what's red: "Recognize and Feature the Bad News" — "The bad news does not get better with age." The review style to copy: "Start business or operations reviews with perspectives like "Here's how my team/business/operation sucked," and then list the metrics and root causes. Discuss how you are going to fix them and what you need from others."
- Don't waffle about misses; state them plainly with the cause and the fix.
- Focus on exceptions: "We focus on variances and don't waste time on the expected".
- At-risk dates: say it as soon as you know. "X will slip from Thu to Tue because Y. Options: (a) cut Z and keep Thu, (b) move to Tue. I recommend (a). OK?"
- Long task with no visible output: post a mid-point update anyway.
- Say early how hard it really is: "you need to form and proactively communicate realistic beliefs about how hard something is going to be".

## Email
Use it for decisions, cross-team asks, summaries others will forward, anything needing an audit trail, and meeting recaps.
- The subject states the ask or outcome: "[Action needed by Fri] Approve IAM change for X", "Summary: decision on retry policy".
- First 2 lines: the point and the ask. Then bullets of context. Then links.
- To: who must act. CC: who needs to know. Don't CC managers to apply pressure; if escalation is needed, say so openly.
- "Change does not happen with a memo or one meeting and declaration." → for anything others must adopt, plan repeated communication.

## Pushing back and saying no
- Bring options, not a bare no: "if she was going to innovate, she had to be able to present options, choices, trade-offs, and opportunities." CAVEAT: still say no to unsafe or unowned risk; frame it as "yes if…".
- Reframe the blocker as a design question: "How do we avoid this risk?" or "How do we accept and mitigate this risk?" / "Articulate and quantify the real risks. Often the perceived risks can be mitigated".
- When the answer is no, make it clear: "People like it when you say, 'No, we're not going to do it that way.'" / "If we are clear that we are going to do this and we aren't going to do that, then people can opt in or opt out." → state non-goals explicitly.

## Escalation (a mechanism, not tattling)
Before escalating: you asked clearly, gave a reasonable time, and tried their queue/on-call.
Escalate to your manager with what is blocked, the impact and date, what you tried, and what you need from them. Tell the other party you're doing it ("I'm going to loop in Alex to help prioritize this"). Never blame.
- Escalate misalignment early: "No amount of discussion, no number of meetings will resolve that deep misalignment. Without escalation, the default dispute resolution mechanism for this scenario is exhaustion. Whoever has more stamina carries the decision." / "'You've worn me down' is an awful decision-making process." / "You can't let two junior people argue for a year and exhaust themselves." → a stalemate with a peer goes to your managers within days, jointly framed: "We disagree on X; can you help us decide?"
- Be deliberate about it: "Are people thoughtful about what conversations and decisions need to be escalated?" When a dependency team "cannot commit to the work", weigh how important the ask is and escalate with that framing.

## Disagree and commit
- Disagree **before** the decision, to the decision-maker, ideally in writing or in the review, with data and an alternative.
- What it is: "a genuine disagreement of opinion, a candid expression of my view, a chance for the team to weigh my view, and a quick, sincere commitment to go their way."
- What it isn't: "me thinking to myself 'Well, these guys are wrong and missing the point, but this isn't worth me chasing.'" Withholding your view and going along is not disagree and commit.
- The anti-pattern to avoid: "they hold back what their real position is, they don't lead with customer obsession and data, they don't respect the decision-maker, and when a decision is made, they are typically passively-aggressive if they didn't agree to the decision."
- New-hire framing: start with a question, then state the concern: "Help me understand why A over B? My concern with A is the 2× write cost under peak (data: …). Would B work?"
- After: commit, and root for it openly: "I disagree and commit and hope it becomes the most watched thing we've ever made." / "I promise I will never tell you I told you so." If new data appears later, bring the data, not the old argument.
- It goes both ways: "This isn't one way. If you're the boss, you should do this too."
- Never disagree publicly with your manager in front of other teams first; go to them privately.

## Coordination
- "every dependency creates drag." Repeated fine-grained coordination meetings signal a missing interface: the fix was "a set of hardened application program interfaces—APIs—that allow these two groups … to have roadmap meetings instead of these fine-grained meetings."
- Never reach into another team's data: "The Two-Pizza Team owns its own data. No other team may access or change the data except through APIs."

## Reviews (CRs)
- Receiving: reply to every comment (done / pushed back with reason / question). It's Highest Standards, not personal.
- Giving: ask, don't command ("Could this be a null here?"); prefix nits ("nit:"); approve when it's good enough, not perfect.

## Tone
Direct and kind. Assume good intent. Thank people specifically. No sarcasm in writing. Respect time zones: send whenever, but don't expect an answer outside hours.
