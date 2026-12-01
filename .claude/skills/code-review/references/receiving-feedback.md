# Receiving and responding to review feedback

## Mindset

- **You are not your code.** Feedback on the code is not a verdict on you. The change belongs to the team once it's merged. [LGTM ch. 2; SE@Google ch. 9]
- **Small PRs make feedback easier to take,** because less effort is at stake. [LGTM ch. 2]
- **Review is a learning opportunity for both sides.** Remembering that defuses most disagreements. [SE@Google ch. 9]
- **Acknowledge first, defend later.** In a live review, note each alleged defect and move on, even ones you think are wrong; acknowledging isn't agreeing. Think them through afterwards, then decide. The author owns the decision about how to fix; reviewers find problems and respect that. [CCo ch. 21]

## Handling comments

- **Treat every comment as a TODO.** You don't have to accept it, but you must address it: fix it, explain, or disagree with reasons. [SE@Google ch. 9]
- **Treat a comprehension question as valid even if the code is correct.** The fix may be a clearer name, a better structure or a comment, not a different approach. Every question now will be asked many more times later. [SE@Google ch. 9]
- **When you disagree, say so and say why.** Offer an alternative and ask the reviewer to take another look. Don't resolve the thread until both sides have spoken. [SE@Google ch. 9]
- **Don't silently ignore comments, and don't silently "fix" them in a different way.** Reply to each one with what you did. Never mark a thread resolved without addressing it; reviewers may reopen it. [LGTM ch. 4]
- **Ask for the rationale behind a style rule** if it's unclear. Asking is expected, not a challenge. [SE@Google ch. 3]
- **Ask for clarification instead of guessing** when a comment is vague or has no signal. Ask whether it is blocking.
- **Address all comments in one update,** and reply to each thread so the reviewer can re-review efficiently.
- **Don't push unrelated changes during the review.** That makes the review a moving target. [LGTM ch. 7]

## Resolving disagreement: Maintainable Middle Ground [LGTM ch. 6]

1. Keep the tone professional and respectful.
2. Acknowledge the reviewer's concern, then open a discussion.
3. Each side explains their reasoning and goals: "I chose X over Y because…; I tried Z first, but…".
4. Look for middle ground:
   - add a clarifying comment
   - compare both versions against the team's conventions
   - combine the best parts of both
   - pair on a third solution
5. If you're still stuck, bring in a teammate, or pair with the reviewer on the fix. [LGTM ch. 11]
6. The decision goes to the version most of the team, including future developers, would find clear and maintainable.

## After a direct conversation

**Bookend it on the PR:** [LGTM ch. 8]
- Before the conversation, add a comment saying it's happening.
- After it, add a comment summarizing the outcome and the decision.
- If major rework was agreed, close the PR and open a fresh one. That's cleaner than patching a flawed PR.

## When the agent helps with this

- Group the received comments by signal (blocking first). For each, propose a fix, a clarifying reply, or a reasoned pushback.
- Draft replies in the same tone rules as `writing-comments.md`: about the code, "we", no defensiveness.
- Never mark a comment as resolved or push changes on the user's behalf without confirmation.
