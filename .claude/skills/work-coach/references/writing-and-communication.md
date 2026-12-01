# Writing and communication at work

Contents: 1 Principles · 2 Structure · 3 Clarity · 4 Saying no and pushing back · 5 Messages, email, chat · 6 Docs and proposals · 7 Speaking and presenting · 8 Meetings · 9 Blogging and external writing

## 1. Principles

- **A good idea is "an orphan without effective communication."** Know your audience, know what you want to say, choose the moment, choose the style, make it look good, involve the audience, listen, and get back to people. [PP Topic 7]
- **Lead with the point and the reader's problem.** Keep yourself and history out unless they're needed. [OYTC ch. 12; WBD ch. 5]
- **Tailor to the audience.** Managers want the "so what" (time, cost, users). Non-engineers want outcomes and metaphors. Engineers want detail with context. If unsure, ask. [ESE ch. 11; PP Topic 7]
- **Pitch the same change differently for each group** (message broker: interop for users, a sales point for marketing, less maintenance for managers, new APIs for developers). [PP Topic 7; ESE ch. 4]
- **Write like you talk.** Use I, you and we, active voice, and no jargon ("an ask", "double-click"). [OYTC ch. 12; WBD ch. 5]
- **Separate fact, theory and opinion.** Don't say "believe": "I have a theory that…", "In my opinion… and here's why." [OYTC ch. 15]
- **Support every arguable claim with evidence, or cut it.** "Your article is only as strong as its weakest link." [WBD ch. 5]
- **Don't front-load apologies** ("I'm probably not an expert, but…"). [OYTC ch. 12]

## 2. Structure

- **Before writing, write two sentences that won't go in the text:** the goal, and why your view matters. Use them to decide cuts and to brief reviewers. [WBD ch. 4]
- **Outline first.** Before an important meeting, jot down the ideas you need to get across. [PP Topic 7]
- **Proposals:** problem → context → connection → solution, with face-saving framing for the old way. Or the "why" questions: what's wrong with the status quo, what to keep, prior attempts, goals, alternatives considered. [OYTC ch. 12; WBD ch. 2, 9]
- **Expect managers to read a proposal in this order:** the problem → skim the tech → team and timeline → the tech in depth. Include the plan and estimate, or it gets rejected. [SSSE ch. 8]
- **Give good, better and best options with trade-offs, a recommendation, and explicit assumptions.** The author's single $250k quote missed an 80% option at $170k. [OYTC ch. 17]
- **Put the conclusion first** (inverted pyramid), and use headings phrased as reader questions. [WBD ch. 5]
- **Show the reasoning as a story:** "We saw this error. It reminded me of an issue last year—we tried X… then Y… I propose we do Y again here because…" [ESE ch. 11]

## 3. Clarity

- **One idea per paragraph.** Use lists, tables for comparisons, and selective bold. [WBD ch. 5]
- **Rewrite clunky sentences around actor and action** (the Paramedic method): "The bug was then located." becomes "We found the bug!" [WBD ch. 5]
- **Kill vague words:** "swamped", "very", unprovable superlatives. [SDCH ch. 12; WBD ch. 5]
- **Read it aloud,** run a grammar tool, and check spelling by hand too. [WBD ch. 5; PP Topic 7]
- **Link text should describe its target,** never "here". [WBD ch. 7]
- **Use AI as a fallible linter, not the author.** [WBD ch. 1, 4–5]

## 4. Saying no and pushing back

| Situation | Words | Source |
|---|---|---|
| Request vs your #1 priority | "Yes, I'd like to help, BUT I'm working on… my #1 priority. I can either look at this when I've finished… or I will have to push back on my commitment…" | SWEG ch. 7 |
| Meeting you can't attend | "Yes, I'd like to go, BUT I am swamped with work I need to finish. Would you mind sending over the meeting notes afterward…?" | SWEG ch. 7 |
| Already full | "No, because I'm already completely committed. If I take on something else, I'll need to drop something I've already committed to do." | OYTC ch. 6 |
| Boss adds work | "I can get this extra coding done this week, like you asked, but it means I'll have to set aside the unit tests I was writing. Is that still okay?" | OYTC ch. 6 |
| Scope creep | "I can add that feature, but it will require two additional weeks. Should we adjust the deadline or remove something else from the current scope?" | ESE ch. 5 |
| Quarter is full | "We likely can't deliver Feature X in this quarter along with our other commitments. We could push it to next quarter, or drop Feature Y to make room for X now—how would you like to adjust?" | ESE ch. 9 |
| Infeasible ask | "We can't deliver real-time search results at our scale easily, but we can update every five seconds, which I think achieves the same user benefit." | ESE ch. 4 |
| Too big for the team | "That would normally take more people than we usually can commit to it—but how about this. What if we [idea]?… would that still hit the intent?" | OYTC ch. 6 |
| Risky shortcut | "If we launch this way, we risk a security breach that could cost us users and compliance fines. How about we take two extra weeks to do it safely?" | ESE ch. 8 |
| Shorter estimate demanded | "I can't 'negotiate' how long it will take… We can, however, negotiate other aspects… eliminate features… develop the project in increments…" | CC ch. 33 |
| Suggesting another team's refactor | "Dave, I've got to submit another request against that module your team owns. I know that module has gotten huge… Would it make sense to talk about refactoring that…?" | OYTC ch. 12 |
| Disagreeing in writing | "I disagree with certain parts of that answer, and let me try to explain why" (never "That's a stupid answer") | OYTC ch. 4 |

- **Frame pushback around the project's success, not your own limits.** Always offer an alternative. [ESE ch. 5; PP Tip 4]
- **Be a "how can we" person, not a "no" person.** [OYTC ch. 6]
- **With clients or stakeholders:** "Not exactly… what about doing X instead?" instead of "No"; "That's not entirely accurate" instead of "That's wrong"; "I'll do some research and get back to you" instead of "Let me look into it"; "Am I explaining myself well?" instead of "Did you understand?". Raise "more work needs more time" privately with your lead, not in front of the client. [SSSE ch. 8]
- **Translate technical cost.** "Well, it's hard" earns "cold stares of hate." Explain the effort in business terms: "Module X's code debt is causing every new feature to take two times longer." [SDCH ch. 41; ESE ch. 3, 8]

## 5. Messages, email, chat

- **Choose the channel deliberately:** chat for quick questions, video for anything complex or sensitive, a doc or email for decisions. Prefer public channels to DMs. [ESE ch. 11]
- **Answer every message, even with "I'll get back to you later."** [PP Topic 7]
- **Proofread, keep the format simple, quote minimally, and check recipients.** "Don't criticize the boss over email… email and social media posts are forever." [PP Topic 7]
- **Read tone charitably.** Move conflict to a call rather than "a Slack war". Reread important messages before sending. [ESE ch. 11]
- **Write full sentences even in chat,** and avoid one-line replies to long emails. [OYTC ch. 12]
- **Choose the moment:** "Is this a good time to talk about…?" Not Friday at 6 p.m. after an audit week. [PP Topic 7]
- **Write it once, then link to it,** instead of re-explaining one-on-one. Send people the canonical doc. [WBD ch. 1; SEG ch. 3; SWEG ch. 11]
- **For a vague question, find out who's asking and why, then answer.** Clarify first; if still blank, say "I don't know." [SDCH ch. 5]

## 6. Docs and proposals

- **Juniors write docs too:** decisions and assumptions, onboarding fixes, runbooks. [ESE ch. 2; SEG ch. 3]
- **Document what you explain** so the next person can be pointed to it. [SWEG ch. 11]
- **Send a pre-read** before any meeting where you need to make a point. [OYTC ch. 12]
- **Have a peer review important docs like code.** Use well-written senior design docs as templates. [ESE ch. 11]
- **Back proposals with numbers:** 4 h/week × $84 × 10 devs = $174,720 a year, then suggest a trial to verify the vendor's claim. [OYTC ch. 15]
- **Clear any external or public writing about work with your manager** (NDA, unannounced projects). [WBD ch. 1, 4]
- **You've made a decision when you can tell how you decided, what you expect, and what you'll do if you're wrong.** [SDCH ch. 36]

## 7. Speaking and presenting

- **Start small:** speak up in team meetings, then team presentations, then larger forums. [SDLM ch. 24; ESE ch. 11]
- **Rehearse out loud until you can talk through any slide with your eyes closed.** A cold "disaster" run-through shows what doesn't make sense. [SDCH ch. 31–32]
- **For status meetings,** write a script, read it aloud several times, then move to notecards. [OYTC ch. 13]
- **Read the room about five minutes in and adapt.** Talk to one person at a time, and use pauses instead of filler words (record yourself). [SDCH ch. 31; OYTC ch. 13]
- **Content beats polish.** Introverts can be excellent speakers; Toastmasters helps. [ESE ch. 11]
- **When you don't know an answer, note it, say you'll follow up, and do.** Anticipate business questions ("will this earn revenue?"). [OYTC ch. 13]
- **Defer derailing questions:** "I've got your data in the appendix, but let me get through this first, OK?" [SDCH ch. 38]
- **Pitch your contribution at the middle of the assertiveness scale:** "The fact that you're in the room at all means you earned your place there." Jot your point down while listening, and if speaking is hard, use chat or a follow-up email, "but make sure your perspective is heard". [OYTC ch. 13; ESE ch. 11]
- **Silence in meetings reads as not helping.** [SDCH ch. 18]

## 8. Meetings you run

- **Arrive a few minutes early, prepare, end with action items, and send minutes** (attendees, points, decisions, action items with owners). *Why:* "Without minutes… it'll be your word against theirs." [SSSE ch. 7]

## 9. Blogging and external writing

Whether to do it at all: `learning-and-growth.md` §6. If you do:
- **Choose topics you're proud of, pained by, or passionate about,** rooted in your own work. [WBD ch. 2]
- **Make a rough draft fast, then critique it.** "You don't need to make it great; you just need to make it exist." Timebox revisions. [WBD ch. 4–5]
- **Get reviewed** (scoped request, deadline). See `getting-reviewed.md` §3. [WBD ch. 6]
- **Contribute to a community before promoting in it.** [WBD ch. 15]
- **Never disguise marketing as information.** [WBD ch. 3]
- **Writing finds bugs in your thinking.** "Writing a blog post sometimes exposes that your code has a terrible logical fallacy…" [WBD ch. 1]
