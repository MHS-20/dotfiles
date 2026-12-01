# 1:1s and feedback

Contents: 1 Running your 1:1s · 2 Making your manager an ally · 3 Asking for feedback · 4 Receiving feedback · 5 Giving feedback to peers · 6 Disagreeing (peers and manager) · 7 Hardball (disagreement) · 8 When the relationship is bad

## 1. Running your 1:1s

- **If you don't have a regular 1:1, ask for one, even monthly.** Use it for "a frank discussion of how you're doing professionally", not only status. "The absence of a 1:1 is the absence of mentorship." [SDCH ch. 10]
- **Own the agenda and come prepared:** wins and challenges since last time, where you need help, feedback requests, career topics, and any homework you agreed on. Use `templates/1on1-agenda.md`. [SWEG ch. 2]
- **Share your work log every few weeks.** Your manager doesn't see half of what you do: "Tell them, don't assume they know". [SWEG ch. 2–3]
- **Follow important conversations with a short email recap.** It confirms you both heard the same thing and leaves a record. [CTC ch. 16]
- **Say what you want for your career, plainly:** "I'm interested in growing to senior engineer. What skills or accomplishments do I need to demonstrate to reach that?" [ESE ch. 6]

## 2. Making your manager an ally

- **Learn your manager's goals for the next month and half-year, then help with them.** For example, if outages are what's on their mind, take on reliability work. [SWEG ch. 2; ESE ch. 4]
- **Bring solutions or options, not bare problems:** "The team was split on X, so we did a quick proof-of-concept and found Approach A is more performant, so we're going with that unless you object." [ESE ch. 4; OYTC ch. 11; SDLM ch. 9]
- **Act on feedback and report the result:** "I paired with Alex on the API design; she picked it up quickly…" [ESE ch. 4]
- **Build trust by being open and telling "the unvarnished truth".** [SWEG ch. 2]
- **Don't be a "yes-person".** A constructive partnership means bringing data and context to decisions. [ESE ch. 4]
- **Know when to escalate and when to handle it yourself,** and don't route around your manager. [ESE ch. 4; SDCH ch. 10]
- **Your manager owns your job, but you own your career.** "His first priority is to your company, not to you." Use the opportunities they create, and look outside as well. [SDCH ch. 2; CTC ch. 16; OYTC ch. 1]
- **Educate a manager who is behind the times** rather than working around them. CC ch. 28 also lists "plant ideas" and "encapsulate details". **Apply:** prefer open education and options; planting ideas edges into manipulation. [CC ch. 28]
- **Frame proposals in your boss's terms** (stability, shipping on time, their metrics) and rehearse first: "Actually, boss, this tool should help us increase our number of successful builds per day by about 25%…" [SDLM ch. 4; OYTC ch. 13]

## 3. Asking for feedback

- **Ask about something specific you did, not "how am I doing?"** [SWEG ch. 2–3]
  - "Could you help give feedback on my coding approach, based on my last few pull requests?…"
  - "How do you think this architecture planning meeting went, which I facilitated? What did you like about it, and do you have suggestions on how it could've been more productive?"
  - "The outage last night which I commandeered: how do you think I did?…"
  - After a code review you gave: ask an experienced peer whether your tone was too harsh or too soft.
- **Ask right after finishing a task or project,** when comments are most specific: "what they thought you did well, and where you could improve." [SWEG ch. 10]
- **Ask early, not at review time.** *Why:* "why didn't you tell me this earlier?" is the classic review surprise. [SWEG ch. 3; CTC ch. 16]
- **Ask several sources:** your manager, peers, cross-functional partners (PM, design), and downstream teams (SRE, support). [ESE ch. 1]
- **Request feedback if you haven't had any in a few months.** "it's your right as an employee to receive it and your duty to request it." [SSSE ch. 8]
- **Most people don't give feedback unless asked.** [SWEG ch. 2]

## 4. Receiving feedback

- **"Feedback is a gift."** It would have been easier for them to say nothing, so don't react defensively. [SWEG ch. 2]
- **Decode poorly delivered feedback:** [SWEG ch. 2, 10]
  - Ask for specifics: "could you give me a specific example, could we look at specific pull requests?"
  - Clarify the impact: what effect did it have on them and the team?
  - Ask for suggestions: "How could I deploy more carefully, how would you go about this, and which steps would you take?"
  - Translate it into an action. "You could have done it faster" may mean "you didn't share when you encountered a delay".
- **Ask clarifying questions before explaining your reasoning,** and thank them even if you don't take the suggestion. [ESE ch. 5]
- **Don't deny negative feedback straight away.** Even if it's wrong, "that's still the image you're transmitting". Ask how they reached the conclusion; if it's valid, ask them for advice. [SSSE ch. 8]
- **Separate the lesson from the tone.** "There is always a nugget of wisdom in negative feedback… ignore the negative coating." [SSSE ch. 1]
- **Feedback is opinion, not a directive.** "You do not need to agree with it." If you disagree, explain why, because they may be missing context. [SWEG ch. 2–3]
- **Recurring themes in reviews that you haven't addressed are the warning sign** of feedback resistance. [ESE ch. 5]
- **The same comment over and over means change.** Some opinions won't move, "which means if you don't want another surprise next year, you have to change." [SDCH ch. 39]

## 5. Giving feedback to peers

- **Praise specifically and sincerely:** "I liked how you handled all four edge cases in your pull request and wrote tests for all of them." [SWEG ch. 2, 12]
- **Open criticism with a question:** "have you thought about how to test this change?" It surfaces context ("urgent fix, tests coming"), lets them fix it themselves, or shows you an unwritten norm. [SWEG ch. 12]
- **Make it about your understanding, not their mistake:** not "Man, you totally got the control flow wrong…" but "Hey, I'm confused by the control flow in this section here. I wonder if the xyzzy code pattern might make this clearer and easier to maintain?" [SEG ch. 2] / "Let's look at this block" rather than "you're wrong." [PP Tip 82]
- **Give critical feedback in person or on video.** Describe the situation and its impact, avoid "you should", say you're on their side, state that you're a peer and they're free to ignore it, and end positively. [SWEG ch. 2]
- **Disagreement on feedback style:** SWEG ch. 2 suggests saying what you would have done differently; SSSE ch. 8 says "You're giving feedback, not advice… unsolicited advice is terrible." **Apply:** to peers, give the observation and impact; offer your approach only if they ask or seem stuck.
- **Don't make it your job to correct everyone.** Point out the mistake respectfully and let them solve it. [SSSE ch. 7]
- **As a new joiner, propose new practices before applying them.** Joe sent unsolicited code reviews in his first weeks and was called harsh. He should have floated the idea with the team first. [SEG ch. 2]
- **Avoid "feigned surprise", "well-actually"s and back-seat driving** when answering questions. [SEG ch. 3]

## 6. Disagreeing (peers and manager)

- **Raise it.** For code you own, "it's not necessarily your decision to make, but it's absolutely your responsibility to raise the issue, to have an opinion". [SDCH ch. 2] If you're in the room, you have an obligation to contribute. [OYTC ch. 13; ESE ch. 11]
- **Correct your manager privately, phrased as a question or a learning opportunity:** "I might be missing something, but…". Be open to being corrected back. [SSSE ch. 8]
- **Listen first and seek their context:** "What's actually driving you to push for this…? If you can help me understand it, I'll back you up." [OYTC ch. 14; CTC ch. 16]
- **Settle facts with data or a prototype, not volume.** Label claims as theory, opinion or fact. [OYTC ch. 14–15; ESE ch. 4; RaS ch. 5]
- **Pick your battles.** Ask whether it's a "hill worth dying on". Concede small points that matter more to them. [ESE ch. 4; SDLM ch. 4; CTC ch. 14]
- **Disagree, then commit.** Know who decides. As an input, make your data-based case, and once the decider decides, "get on board, and not continue to argue". [OYTC ch. 14, 17; ESE ch. 4]
- **Escalate a genuine deadlock neutrally:** "We have two viable options; we're seeking a fresh perspective to choose." [ESE ch. 7]
- **A "no" to your idea is usually about resources, not you.** Ask why, so the next proposal fits, and keep proposing. [SSSE ch. 8]
- **Be open to influence:** "it's OK for someone else to change your mind", and "the best thing you can do is just say, 'I don't know.'" [SEG ch. 2]
- **Raise ethical or user-harm concerns even as a junior:** describe a specific scenario, propose an alternative, and escalate if it's dismissed. [ESE ch. 7]
- **Resolve conflicts within about 48 hours,** after cooling off. [OYTC ch. 9]
- **Don't act on your first reaction to a surprise** (fight or flight). Sleep on it. [SDCH ch. 15]
- **Disagreeing with a performance review:** no knee-jerk reply. Show the work done and ask for a re-evaluation. A thin review is "an opening offer". [SSSE ch. 8; SDCH ch. 39] More in `visibility-and-brag-doc.md`.

## 7. Hardball (disagreement)

RaS ch. 5 describes two "hardball" moves for a manager who blocks critical work: **stop doing invisible maintenance work** to expose its cost, or **give an ultimatum** (transfer or quit). It warns that both "can seriously jeopardize your relationship with your manager and fellow colleagues", that they need "quite a bit of clout and… a long history of good performance", and that "you must be willing to follow through." Its default is metrics: "Facts are easy to prepare, easy to memorize, and usually difficult to refute."

**Apply:** as a junior or mid engineer, don't play hardball. Make the invisible work visible in planning (hours per week, incidents prevented), bring data and options, and escalate through the ladder in §8. Never silently drop maintenance that has production or security impact. Only mention a transfer if you'd genuinely make it anyway.

## 8. When the relationship is bad

- **Escalation ladder for a difficult teammate:** [OYTC ch. 9]
  1. Look at your own part ("how much is me?").
  2. Talk privately, framed as your possible misunderstanding: "Hey, I was just wondering what's going on with you today…"
  3. Ask a teammate to join.
  4. Ask your lead for advice (not to solve it), then report back.
  5. Consider moving.
- **If the culture doesn't fit you, switch teams rather than fight it.** [CTC ch. 14]
- **Never trust a "toxic" label without your own research.** [SDCH ch. 22]
- **Limit time with caustic people. If it's your boss, consider moving.** [SDLM ch. 4]
- **Don't burn bridges.** "Learn to disagree agreeably… tech is a small industry." [SWEG ch. 5]
