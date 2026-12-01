# Getting reviewed (PRs, design docs, demos)

Replying to review comments and the PR description in depth belong to **code-review**: `~/.claude/skills/code-review/references/receiving-feedback.md`, `references/pr-authoring.md`, `checklists/author-before-requesting.md`. This file covers the personal habits around being reviewed.

Contents: 1 Share early · 2 Make it easy to review · 3 Ask for review well · 4 Learn from reviews · 5 Mindset · 6 Design docs and demos · 7 Working with QA

## 1. Share early

- **Don't hide work until it's polished.** The fantasy of vanishing for weeks and "unleashing" perfect code ends with flaws that "might have been fixed in the first week if you had shown him." [SEG ch. 2]
- **For important or controversial work, review the outline with stakeholders before drafting.** "You don't want to get to the point where you've tidied up all your clunkiest sentences and then find out that your boss hates the fundamental idea." [WBD ch. 6]
- **Talk through your plan before a multi-day build:** approaches ruled out, tech choices, what you'll reuse, the structure, how you'll test. [SWEG ch. 12]
- **When not to:** too much feedback too early is risky if you're still unsure of your direction. First get clear on the goal. [SEG ch. 2]

## 2. Make it easy to review

- **Keep PRs small, one change each, with the why, the what, before/after images for UI, and edge cases covered and not covered.** "It's more helpful to over-explain than under-explain." [SWEG ch. 10; ESE ch. 2]
- **Do basic testing before asking.** A tester handed "ready" work that meets 3 of 10 requirements is a common source of friction. [SSSE ch. 7; SWEG ch. 11]
- **Follow the team's conventions**, documented and inferred. [OYTC ch. 4; CC ch. 33]
- **Make it turnkey.** Nobody should have to nag you or receive half-baked work. [OYTC ch. 6]
- **Get feedback on all the code you write,** including prototypes and tools, not just what goes to production. If reviews aren't required, ask a peer to pair or skim. [SWEG ch. 8]

## 3. Ask for review well

- **Ask the team how they like to be pinged** ("would they mind if you ping them?… team channel?"). Don't just wait. [SWEG ch. 10]
- **Scope the request:** state the goal and audience, the stage (outline, draft, final), what's not up for debate, and specific questions as inline comments. *Why:* an unscoped "Hey can you look at this" invites re-litigating settled points, grammar nitpicks, or procrastination. [WBD ch. 6]
- **Give a deadline and follow up:** "I'm looking to get this published by {date}—do you think you could get me feedback by {date}?" Reminder: "I'd still really appreciate your feedback… Any questions I can answer at this point?" [WBD ch. 6]
- **For a docs-heavy change, use a technical reviewer and a clarity reviewer.** [WBD ch. 6]
- **Don't ask in a way that stifles criticism** ("How do you like it?", "I think this is ready to go"). [WBD ch. 6]
- **Ask a senior peer for a self-check:** "Could you help give feedback on my coding approach, based on my last few pull requests? Are there areas… where I'm not following unwritten coding guidance?" [SWEG ch. 2]

## 4. Learn from reviews

- **Note repeated comments and fix the pattern** so you don't get the same comment twice (functions doing too much, missing tests). [SWEG ch. 8]
- **Ask about every detail you don't understand.** "Don't be afraid to say 'I don't understand'." Book a follow-up if it takes long. [SSSE ch. 7; SWEG ch. 8]
- **Batch small fixes** (typos, naming, magic numbers). Own any bug found in review and make sure you understand it. [SSSE ch. 7]
- **Read code as much as you write it.** Follow your teammates' PRs and the reviews they get. [SWEG ch. 8]
- **Seek expert criticism of your code, and filter out personal idiosyncrasies.** [CC ch. 33]
- **Ask an experienced peer to review your PR summaries** for what was confusing. [SWEG ch. 10]

## 5. Mindset

- **"You are not your code."** Review is not a verdict on you. [SEG ch. 2; SSSE ch. 1, 7; SWEG ch. 8]
- **Read harsh comments as being about the code** and give the reviewer the benefit of the doubt (Angie Jones's commandments). [SWEG ch. 8]
- **Humility makes you improve faster.** Reviews exist because everyone's brain is limited. [CC ch. 33]
- **Read all comments before replying to any.** Respond with curiosity, address every one, and say when you don't understand. [WBD ch. 6; ESE ch. 5] Reply mechanics: code-review `receiving-feedback.md`.

## 6. Design docs and demos

- **Pre-vet a high-stakes doc or deck with each key attendee,** and with an outsider who'll poke holes: "Does this make sense? What is missing? How am I going to get screwed?" [SDCH ch. 38]
- **Give a demo as Setup → Story → Reveal, in chunks,** pausing for "Does what I just told you make sense?" Treat "I don't get it" as an opening. [SDCH ch. 34]
- **Rehearse demos and have a fallback.** [SSSE ch. 7; SDCH ch. 34]
- Structure and wording: `writing-and-communication.md`.

## 7. Working with QA

- **Testers stop you from "screwing up in front of everyone".** A bug they find is one a user won't. [SSSE ch. 7]
- **Involve QA in planning and learn what they look for,** then fix those things before handoff. Don't "throw it over the fence". [SWEG ch. 11]
