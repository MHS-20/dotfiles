# Writing and communication at work

Contents: 1 Principles · 2 Structure · 3 Clarity · 4 Saying no and pushing back · 5 Messages, email, chat · 6 Docs and proposals · 7 Speaking and presenting · 8 Meetings · 9 Blogging and external writing

## 1. Principles

- **A good idea is "an orphan without effective communication."** Know your audience, know what you want to say, choose the moment, choose the style, make it look good, involve the audience, listen, and get back to people.
- **Lead with the point and the reader's problem.** Keep yourself and history out unless they're needed.
- **Tailor to the audience.** Managers want the "so what" (time, cost, users). Non-engineers want outcomes and metaphors. Engineers want detail with context. If unsure, ask.
- **Pitch the same change differently for each group** (message broker: interop for users, a sales point for marketing, less maintenance for managers, new APIs for developers).
- **Write like you talk.** Use I, you and we, active voice, and no jargon ("an ask", "double-click").
- **Separate fact, theory and opinion.** Don't say "believe": "I have a theory that…", "In my opinion… and here's why."
- **Support every arguable claim with evidence, or cut it.** "Your article is only as strong as its weakest link."
- **Don't front-load apologies** ("I'm probably not an expert, but…").

## 2. Structure

- **Before writing, write two sentences that won't go in the text:** the goal, and why your view matters. Use them to decide cuts and to brief reviewers.
- **Outline first.** Before an important meeting, jot down the ideas you need to get across.
- **Proposals:** problem → context → connection → solution, with face-saving framing for the old way. Or the "why" questions: what's wrong with the status quo, what to keep, prior attempts, goals, alternatives considered.
- **Expect managers to read a proposal in this order:** the problem → skim the tech → team and timeline → the tech in depth. Include the plan and estimate, or it gets rejected.
- **Give good, better and best options with trade-offs, a recommendation, and explicit assumptions.** One engineer's single $250k quote missed an 80% option at $170k.
- **Put the conclusion first** (inverted pyramid), and use headings phrased as reader questions.
- **Show the reasoning as a story:** "We saw this error. It reminded me of an issue last year—we tried X… then Y… I propose we do Y again here because…"

## 3. Clarity

- **One idea per paragraph.** Use lists, tables for comparisons, and selective bold.
- **Rewrite clunky sentences around actor and action** (the Paramedic method): "The bug was then located." becomes "We found the bug!"
- **Kill vague words:** "swamped", "very", unprovable superlatives.
- **Read it aloud,** run a grammar tool, and check spelling by hand too.
- **Link text should describe its target,** never "here".
- **Use AI as a fallible linter, not the author.**

## 4. Saying no and pushing back

| Situation | Words |
|---|---|
| Request vs your #1 priority | "Yes, I'd like to help, BUT I'm working on… my #1 priority. I can either look at this when I've finished… or I will have to push back on my commitment…" |
| Meeting you can't attend | "Yes, I'd like to go, BUT I am swamped with work I need to finish. Would you mind sending over the meeting notes afterward…?" |
| Already full | "No, because I'm already completely committed. If I take on something else, I'll need to drop something I've already committed to do." |
| Boss adds work | "I can get this extra coding done this week, like you asked, but it means I'll have to set aside the unit tests I was writing. Is that still okay?" |
| Scope creep | "I can add that feature, but it will require two additional weeks. Should we adjust the deadline or remove something else from the current scope?" |
| Quarter is full | "We likely can't deliver Feature X in this quarter along with our other commitments. We could push it to next quarter, or drop Feature Y to make room for X now—how would you like to adjust?" |
| Infeasible ask | "We can't deliver real-time search results at our scale easily, but we can update every five seconds, which I think achieves the same user benefit." |
| Too big for the team | "That would normally take more people than we usually can commit to it—but how about this. What if we [idea]?… would that still hit the intent?" |
| Risky shortcut | "If we launch this way, we risk a security breach that could cost us users and compliance fines. How about we take two extra weeks to do it safely?" |
| Shorter estimate demanded | "I can't 'negotiate' how long it will take… We can, however, negotiate other aspects… eliminate features… develop the project in increments…" |
| Suggesting another team's refactor | "Dave, I've got to submit another request against that module your team owns. I know that module has gotten huge… Would it make sense to talk about refactoring that…?" |
| Disagreeing in writing | "I disagree with certain parts of that answer, and let me try to explain why" (never "That's a stupid answer") |

- **Frame pushback around the project's success, not your own limits.** Always offer an alternative.
- **Be a "how can we" person, not a "no" person.**
- **With clients or stakeholders:** "Not exactly… what about doing X instead?" instead of "No"; "That's not entirely accurate" instead of "That's wrong"; "I'll do some research and get back to you" instead of "Let me look into it"; "Am I explaining myself well?" instead of "Did you understand?". Raise "more work needs more time" privately with your lead, not in front of the client.
- **Translate technical cost.** "Well, it's hard" earns "cold stares of hate." Explain the effort in business terms: "Module X's code debt is causing every new feature to take two times longer."

## 5. Messages, email, chat

- **Choose the channel deliberately:** chat for quick questions, video for anything complex or sensitive, a doc or email for decisions. Prefer public channels to DMs.
- **Answer every message, even with "I'll get back to you later."**
- **Proofread, keep the format simple, quote minimally, and check recipients.** "Don't criticize the boss over email… email and social media posts are forever."
- **Read tone charitably.** Move conflict to a call rather than "a Slack war". Reread important messages before sending.
- **Write full sentences even in chat,** and avoid one-line replies to long emails.
- **Choose the moment:** "Is this a good time to talk about…?" Not Friday at 6 p.m. after an audit week.
- **Write it once, then link to it,** instead of re-explaining one-on-one. Send people the canonical doc.
- **For a vague question, find out who's asking and why, then answer.** Clarify first; if still blank, say "I don't know."

## 6. Docs and proposals

- **Juniors write docs too:** decisions and assumptions, onboarding fixes, runbooks.
- **Document what you explain** so the next person can be pointed to it.
- **Send a pre-read** before any meeting where you need to make a point.
- **Have a peer review important docs like code.** Use well-written senior design docs as templates.
- **Back proposals with numbers:** 4 h/week × $84 × 10 devs = $174,720 a year, then suggest a trial to verify the vendor's claim.
- **Clear any external or public writing about work with your manager** (NDA, unannounced projects).
- **You've made a decision when you can tell how you decided, what you expect, and what you'll do if you're wrong.**

## 7. Speaking and presenting

- **Start small:** speak up in team meetings, then team presentations, then larger forums.
- **Rehearse out loud until you can talk through any slide with your eyes closed.** A cold "disaster" run-through shows what doesn't make sense.
- **For status meetings,** write a script, read it aloud several times, then move to notecards.
- **Read the room about five minutes in and adapt.** Talk to one person at a time, and use pauses instead of filler words (record yourself).
- **Content beats polish.** Introverts can be excellent speakers; Toastmasters helps.
- **When you don't know an answer, note it, say you'll follow up, and do.** Anticipate business questions ("will this earn revenue?").
- **Defer derailing questions:** "I've got your data in the appendix, but let me get through this first, OK?"
- **Pitch your contribution at the middle of the assertiveness scale:** "The fact that you're in the room at all means you earned your place there." Jot your point down while listening, and if speaking is hard, use chat or a follow-up email, "but make sure your perspective is heard".
- **Silence in meetings reads as not helping.**

## 8. Meetings you run

- **Arrive a few minutes early, prepare, end with action items, and send minutes** (attendees, points, decisions, action items with owners). *Why:* "Without minutes… it'll be your word against theirs."

## 9. Blogging and external writing

Whether to do it at all: `learning-and-growth.md` §6. If you do:
- **Choose topics you're proud of, pained by, or passionate about,** rooted in your own work.
- **Make a rough draft fast, then critique it.** "You don't need to make it great; you just need to make it exist." Timebox revisions.
- **Get reviewed** (scoped request, deadline). See `getting-reviewed.md` §3.
- **Contribute to a community before promoting in it.**
- **Never disguise marketing as information.**
- **Writing finds bugs in your thinking.** "Writing a blog post sometimes exposes that your code has a terrible logical fallacy…"
