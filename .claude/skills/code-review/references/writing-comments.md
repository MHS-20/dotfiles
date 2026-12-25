# Writing review comments

Effective comments are **objective**, **specific**, and have a **clear outcome**. The comments people dread are subjective, vague and aimless.

## Objectivity

- **Back every suggestion with something outside your taste.** That can be a bug or edge case, a measurement, a documented team convention, a language idiom, or missing context. If you can't explain why your version is better, leave it out. *Why:* unexplained "better" versions cost the author time and breed resentment.
- **Run the 5P check on every suggestion:**
  - **Pause.** Don't start typing yet.
  - **Ponder.** What prompted it? Is it necessary? Is it necessary now? Can you justify it with facts?
  - Then choose one:
    - **Pass:** you can't articulate it, so drop it.
    - **Propose:** it's valid, so write it well.
    - **Postpone:** valid but out of scope, so open a ticket or raise it at planning, and don't stall this PR.
- **"Nice-to-haves" go into a new ticket, not the review.** *Why:* they cause review creep.
- **Defer to the author when approaches are equally valid.**
- **Cite style rules.** For a convention comment, link the exact style-guide or working-agreement entry so the author learns the reason. A rule you can't link is a preference.

## Specificity: say whether action is needed

Authors assume every comment requires work. Label each one so they don't have to guess.

**Comment signals** (default for this skill):

| Signal | Use for | Blocks? |
|---|---|---|
| `needs change:` | A small fix that one commit resolves | Yes |
| `needs rework:` | Major rework; usually start a direct conversation | Yes |
| `align:` | Works, but breaks a team convention or style guide (link it) | Yes |
| `levelup:` | An improvement worth doing in a future PR | No |
| `nitpick:` | Pure preference; try not to leave these at all | Never |

**Conventional Comments** (use if the team uses them): `<label> [decorations]: <subject>` + optional discussion.
- Labels: `suggestion`, `issue` (pair with a suggestion; if unsure a problem exists, use `question`), `praise`, `todo`, `question`, `thought`, `chore`, `note`, `nitpick`.
- Decorations: `(blocking)`, `(non-blocking)`, `(if-minor)`, `(security)`, `(ux)`, …
- Use one or two decorations at most. Which one you need depends on the team's default: `(non-blocking)` where comments block by default, `(blocking)` where they don't.

**MoSCoW labels** (Must/Should/Could/Won't) caveat: the lines between Must, Should and Could blur, and teams end up arguing about the category instead of the code. If a team uses them, define each one in the working agreement.

**Default blocking vs. non-blocking** (unless the team's working agreement says otherwise):

| Blocking | Non-blocking |
|---|---|
| Doesn't meet the acceptance criteria | Style preferences |
| Security issue | Formatting the tools missed (fix the tools) |
| Regression or failing tests | Doc nitpicks |
| Performance regression | Missing optional feature |
| Major deviation from a linked convention | Minor refactor (→ follow-up PR) |
| Smell or anti-pattern with a named cost | Unrelated improvement (→ ticket) |

Reserve blocking for problems that truly affect functionality or security. Don't withhold approval over a nitpick.

**Point at exact code.**
- Highlight only the relevant lines.
- Comment on each instance of repeated code rather than once at the top.
- Quote names in code format and give line numbers.

## Clear outcome: Request → Rationale → Result

- **Request:** what to do, with an action verb (rename, move, extract, remove, consolidate, replace).
- **Rationale:** why, with a link or reference where possible.
- **Result:** the end state the author can check against (the code after the change, a metric, a screenshot).

> needs change: Can we update `getCoordinates()` to call the v3 endpoint? v2 is deprecated next month (link) and will break this flow; our other endpoints already use v3. Result: no remaining v2 calls in this module.

## Tone

- **Focus on the code, not the developer.**
- **Use "we" instead of "you".** Comments that start with "you" read as attacks; code quality is a shared responsibility.
- **Ask, don't command:** "Can we move…?" rather than "Move…".
- **Ask why before assuming the approach is wrong.**
- **Before sending, check:**
  - Does the comment mention the person more than the code?
  - Is there a combative or passive-aggressive undertone?
  - Could an idiom or analogy be lost on a global team?
- **Take it to a direct conversation** when the feedback would take a long essay, has many parts, is urgent or nuanced, or a thread has gone back and forth without progress. Leave a comment saying so, and afterwards record the outcome on the PR ("bookend" the conversation).
  - *Threshold:* a PR stalled for a few days, or more than about 10 comments on one point.
  - A short pairing session on the fix is often faster than another comment round.
- **For idiom or readability feedback, teach.** Explain the idiom and why it exists; don't gatekeep.

## Praise

- Praise what is genuinely good: an elegant and readable solution, a real optimization, something that taught you something. If you praise everything, the praise means nothing.
- Be generous with juniors and interns. It builds confidence and shows what good code looks like.
- Never give false praise.

## Timing

- Give all feedback in one pass, not piecemeal.
- Respond within about one working day. If you can't review in time, say you've seen it and when you'll get to it.
