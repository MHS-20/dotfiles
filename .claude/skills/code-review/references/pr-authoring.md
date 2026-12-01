# Preparing a PR (author side)

How long a review takes depends mostly on how well the author prepared the PR. Preparing it is part of the job, not overhead. [LGTM ch. 8]

## Be your own first reviewer

Before requesting review, take a break, then reread the diff as a reviewer would (`checklists/author-before-requesting.md`). [LGTM ch. 2; SE@Google ch. 9]
- Run linters, formatters, static analysis and tests, and fix what they find.
- Check the acceptance criteria are met.
- Check the diff contains only the files the change needs.
- Check you could explain the change using only the code and the PR text, without inside knowledge.
- Check the edge cases, and that the change fits the architecture.
- Note any question you have while reading and answer it in the PR, in a code comment, or by changing the code.
- Remove the "obvious" issues before anyone sees them: abandoned TODOs, debug output, commented-out code, unused variables, stale comments, typos. A PR that fails the prechecks isn't ready. [LGTM ch. 4]
- Check for secrets and sensitive data. If any were pushed, rotate them; rewriting history isn't enough. [LGTM ch. 5]

## Keep it small and atomic

- **One logical change per PR.** Target well under ~200 changed lines. Treat ~400–500 lines and ~20 files as hard ceilings. *Why:* review engagement and usefulness fall as size grows, and small changes are easier to roll back and to pinpoint bugs in. [SE@Google ch. 9; LGTM ch. 2]
- **Separate refactoring from features.** Open a refactor PR first, then the feature PR. [LGTM ch. 8]
- **A bug fix fixes only that bug,** plus a test that would have caught it. [SE@Google ch. 9]
- **Plan large features as several PRs:** [LGTM ch. 8]
  - spell out acceptance criteria
  - split UI from business logic
  - use feature flags
  - build isolated parts first, then a final integration PR
- **If a PR is already too big,** use `git cherry-pick` or interactive rebase to split it. If you can't split it, write a guide to the change: which parts are critical, which are low-risk, and the order to read them in. [LGTM ch. 8]
- **Don't stack PRs on PRs, and don't keep pushing unrelated commits during the review.** The reviewer ends up reviewing a moving target. [LGTM ch. 7]

## Title: the "what"

- Use a type prefix (`feat:`, `fix:`, `docs:`, `chore:`, `refactor:`, `breaking:`), an optional scope, and keep it under 80 characters. [LGTM ch. 2]
- The title alone should explain the change. Bad: `fix issue #1462`. Good: `fix: misplaced decimal point miscalculates invoice subtotal`. [LGTM ch. 2]
- Put ticket numbers in the description, not the title. [LGTM ch. 2]
- If the repo has a commit convention (see the commit-messages skill), follow its type list and mood.

## Description: the "why"

- **Always include context and justification:** [LGTM ch. 2]
  - why the change is implemented this way
  - why this approach over the obvious one
  - which conversations or decisions shaped it
- **Add what this change type needs** (templates in `templates/pr-description.md`):

| Type | Add |
|---|---|
| `feat` | use cases, how it was tested, preview, docs, tests |
| `fix` | linked issue, before/after behavior, reproduction steps, root cause, how to test, regression risk |
| `chore` | how it was tested |
| `breaking` | affected projects, dates, migration/mitigation steps, docs |

- **Steps to test** double as acceptance criteria for the reviewer. [LGTM ch. 2]
- **Make it complete enough that nobody needs to contact you while you're on vacation.** [LGTM ch. 2]
- **Update the description when the review changes a decision.** It is the permanent record of the change. [SE@Google ch. 9]
- **Link the ticket, but copy the key context into the PR.** External trackers change or get retired. [LGTM ch. 3]
- **Code written in a pair or mob still gets a PR.** Record three things in it: [LGTM ch. 11, 12]
  - why this solution (e.g. "pinned to 8.9.6, so FetchUser isn't available")
  - the alternatives skipped and why
  - considerations: impact on other teams, deploy order, feature flags

  Credit co-authors with `Co-authored-by:` trailers.
- **Introducing a new pattern, library or tool?** Get agreement before the PR (an issue, design note or team discussion). Otherwise expect `needs rework:`. [LGTM ch. 4]

## Readiness

- **Mark unfinished work as Draft.** A draft can also ask for early feedback on a direction. [LGTM ch. 2]
- **A PR is ready when:** [LGTM ch. 2]
  - it has a succinct title and a clear description with context
  - docs and tests are included
  - commits are atomic and clearly named
  - the ticket is linked and labels are set
  - CI checks pass
- **Ask for as few reviewers as needed.** The first approval adds the most value; each extra reviewer should focus on a different aspect. [SE@Google ch. 9]

## Junior-specific

- **Ask for review milestones** on bigger tasks: after the first implementation, halfway through, and before the formal PR. Early course corrections are cheaper than rework. [LGTM ch. 8]
