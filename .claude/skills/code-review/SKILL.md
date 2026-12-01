---
name: code-review
description: "Use for anything about code review: running a deep, structured review of code or a PR and writing a report (after implementing a feature or fix, before a merge, or when asked to review, check, audit or give a second opinion on code); preparing a PR for review (title, description, size, self-review); handling or replying to review comments received on a PR; and setting up or fixing a team's review process (working agreement, approvals, emergencies, style guides, pairing/mobbing vs. review). Checks correctness, security, design fit, comprehension, tests, smells, simplification, SOLID and concurrency, and writes comments that are objective, specific and actionable."
---

# Code Review

A review exists to catch what a careful second reader would catch: code that is wrong, code that is hard to understand, and code that is more complicated than it needs to be. It also spreads knowledge and leaves a record of why the code is the way it is. It is not a rubber stamp and not a place for personal preferences. "No findings" is a legitimate, honest result.

Review complements CI; it doesn't replace it. Machines check what machines can; the reviewer brings context, domain knowledge and judgment. [LGTM ch. 1, 5]

## Pick the mode

| Mode | When | Read |
|---|---|---|
| **Review** | Asked to review code, a diff or a PR, or after finishing an implementation | `references/what-to-look-for.md`, `references/writing-comments.md`, `checklists/reviewer.md` |
| **Author** | Preparing or opening a PR, writing a PR title/description, splitting a large change | `references/pr-authoring.md`, `checklists/author-before-requesting.md`, `templates/pr-description.md` |
| **Respond** | Review comments came back on the user's PR | `references/receiving-feedback.md` |
| **Process** | The team's review process: setting one up, delays, approvals, emergencies, metrics, style guides, pairing/mobbing, AI reviewers | `references/team-process.md`, `templates/team-working-agreement.md`, `references/ai-reviews.md` |

## Core rules

1. **Understand the intent before judging the code.** Read the PR description, linked ticket or the user's goal first, then check the code against it. *Why:* correctness only means "does what it claims". [LGTM ch. 2]
   - Code that solves the wrong problem or only part of the request is a *tough* issue: lead the report with it. [LGTM ch. 4]
2. **Review in priority order and stop polishing when it matters less.** Correctness → security → design fit → comprehension → tests → simplification → consistency. Never lead with style. [SE@Google ch. 9; LGTM ch. 3]
3. **Walk through real inputs by hand.** At least one realistic input and one edge case (empty, null, zero, max, concurrent call) for each non-trivial path. Green tests don't prove correctness. [LGTM ch. 3]
   - If checks aren't automated, pull the branch and run it. [LGTM ch. 2]
4. **Treat every comprehension question as valid.** If a careful reader is confused, the code needs a clearer structure, name or comment, even if it is correct. Optimize for the reader, not the writer. [SE@Google ch. 8, 9]
5. **Defer to the author on equally valid approaches.** Propose an alternative only when it is objectively better: simpler, faster (show numbers), safer, or required by a convention. Link the evidence. [SE@Google ch. 9; LGTM ch. 2, 6]
6. **Run the 5P check before each suggestion.** Pause, Ponder, then Pass (drop it), Propose (comment), or Postpone (new ticket or follow-up PR). Out-of-scope ideas are postponed, not added as review creep. [LGTM ch. 6]
7. **Make every comment say whether action is needed.** Prefix it with a signal (`needs change:`, `needs rework:`, `align:`, `levelup:`, `nitpick:`) or a Conventional Comments label. Block only on functionality, security, regressions and linked rules; never on nitpicks. [LGTM ch. 3, 4, 6]
8. **Write comments as Request → Rationale → Result**, using action verbs (rename, move, extract, remove) and pointing at exact lines. Name the smell when there is one ("Feature Envy: …"). [LGTM ch. 6; Refactoring ch. 3]
9. **Talk about the code, not the person.** Use "we" instead of "you", and ask instead of command. [LGTM ch. 6]
10. **Cite the rule, don't assert taste.** A style or idiom comment links the style-guide or team-agreement entry; without one it's a preference (`nitpick:` or drop it). Formatting goes to tools, not comments. [SE@Google ch. 3, 8; LGTM ch. 4, 5]
11. **Give all feedback in one pass.** Don't send piecemeal rounds, and don't add unrelated feedback after the author has addressed the first round. [SE@Google ch. 9]
12. **Flag changes that are too large instead of skimming them.** Above ~200–400 changed lines or ~20 files, ask for a split or for a guide through the change. Skimmed approval is still the reviewer's responsibility. [LGTM ch. 2, 4, 8; SE@Google ch. 9]
    - *Special case:* size is about complexity, not line count. A mechanical one-line change across hundreds of files can be fine; a 20-line change with subtle side effects can be too much. [SE@Google ch. 8]
13. **Don't reopen design decisions already made.** A review isn't the place to re-debate an agreed design, except when the code reveals that the design is broken. New libraries, patterns or tools need agreement before the PR. [SE@Google ch. 9; LGTM ch. 4]
14. **Report, don't fix.** A review reports findings. Rewriting the code is a separate, explicit step (propose it first if it's non-trivial).
15. **Say what you couldn't verify.** Missing context goes into "Open questions" with exactly what is needed to resolve it, never into a guessed finding. Know the limits of an AI reviewer (`references/ai-reviews.md`). [LGTM ch. 13]

## Special cases

| Situation | What changes | Source |
|---|---|---|
| Code was written in a pair or a mob | Still review it. Pairs agree with each other and mobs drift into groupthink, so look with fresh eyes at the key decisions, the fit with the codebase and the standards. Check that the "why" and the skipped alternatives are in the PR | LGTM ch. 11, 12 |
| Secrets or sensitive data in the diff | Blocking. Rotate the credential; rewriting history is not enough | LGTM ch. 5 |
| Code predates a newer style rule | Don't make this PR fix it; suggest a separate cleanup (`levelup:`) | SE@Google ch. 8 |
| Local convention conflicts with the global one | Follow the file's convention, then the team's, then the project's, then the codebase's | SE@Google ch. 8 |
| Rule exception requested | Accept a measured performance need, interoperability, generated code, or short-lived experimental code that can't reach production. Reject preference | SE@Google ch. 3, 8 |
| The same mechanical comment comes up more than 3 times | Propose a lint rule or formatter instead of commenting | LGTM ch. 4 |
| A thread is stuck (a few days, or more than ~10 comments on one point) | Move to a call or a pairing session, then bookend the outcome on the PR | LGTM ch. 4, 11 |
| "Emergency" bypass requested | Only for a security incident, revenue loss or a regulatory deadline, through the team's playbook, with a record afterwards. A manager's deadline is not an emergency | LGTM ch. 10 |
| Huge PR that must merge fast | Ask the author for a guided tour, or hold a mob review; split it if at all possible | LGTM ch. 8, 12 |
| Reviewing a junior's or new member's PR | Be generous with specific praise, teach the idioms (readability is mentoring, not gatekeeping), and offer review milestones | LGTM ch. 6, 8; SE@Google ch. 3 |
| Long review | Work in sessions of 25–45 minutes (at most ~60); don't skim the second half | LGTM ch. 2 |

## Review workflow

1. **Scope.** What changed, why, and what type of change it is (feature, behavior change, bug fix, refactor, generated change, built in a pair or mob). The type changes the focus; see `references/what-to-look-for.md`.
2. **Size check.** If the change is too large to review well, say so first and suggest how to split it.
3. **Read for intent, then line by line**, following the priority order in `references/what-to-look-for.md` (includes security, SOLID via `references/solid.md`, smells, and concurrency).
4. **Sort findings** into obvious (tooling should catch these), expected and tough. Tough ones lead the report. [LGTM ch. 4]
5. **Draft findings**, then run the 5P check on each one and drop or postpone the weak ones.
6. **Phrase each comment** with a signal and Request → Rationale → Result (`references/writing-comments.md`; examples in `examples/comments.md`).
7. **Write the report** in the format below.

## Report format

Always use this structure, even when a section has no findings:

```
# Code Review: <scope — file, PR, or feature name>

## Summary
2–4 sentences: overall state, the change type, and the single most important thing to fix, if anything.
Verdict: Approve / Approve with changes / Needs changes / Needs rework (discuss).

## Findings
Ordered by severity. Each one: `<signal>: file:line — request. rationale. expected result.`
- needs rework: …   (tough issues first: wrong approach, unagreed library, unmet requirements)
- needs change: …
- align: …   (link the rule)
- levelup: …   (non-blocking)

## SOLID and smells
Only principles or smells with an actual finding: name, location, concrete cost, suggested refactoring.

## Simplification opportunities
Concrete "replace X with Y" suggestions, not general style comments.

## Praise
Optional; only for something genuinely good.

## Open questions
What couldn't be evaluated with confidence and exactly what would resolve it (a file, a spec, a running environment, a clarification).
```

## What not to do

- Don't pad: one bullet per finding (location, problem, fix). Don't restate the code before critiquing it.
- Don't invent a problem to have something to say.
- Don't flag pure style preferences unless they contradict a convention the project already has; leave formatting to linters.
- Don't propose "my way" rewrites without objective backing.
- Don't block on `levelup:` or `nitpick:` items.
- Don't flag a smell without naming its cost in this change. Refused Bequest and small switches are usually too faint to matter. [Refactoring ch. 3]

## Related skills

- **code-quality**: the standard the code is reviewed against.
- **object-design**: for diffs that add or reshape classes, interfaces, hierarchies or patterns, run its `checklists/class-design-review.md` as the design part of the review.
- **design-decisions**: for design docs, RFCs, ADRs and architecture-shaped PRs (new services, API contract changes, data ownership, migrations), run its `checklists/design-review.md`.
- **refactoring**: owns the full smells catalog (`references/smells-catalog.md`) and refactoring mechanics; review refactor PRs with its `checklists/refactor-pr.md`. `what-to-look-for.md` §10 keeps only the reviewer's short form.
- **testing**: what good tests look like; depth checklist `checklists/before-merging-tests.md`.
- **tech-lead-coach**: running the team process beyond review (once built).
- **commit-messages**: commit headers; PR titles use the same type prefixes.
- **status-update**: how to report findings and check before acting on them.
- **never-guess**: what goes into "Open questions" instead of an assumption.

Sources and chapter mapping: `sources.md`.
- **agentic-engineering**: reviewing code an *agent* wrote (what agents typically get wrong, routing, the agent-PR checklist: `references/reviewing-agent-output.md`, `checklists/agent-pr-review.md`); this skill keeps PR process, etiquette and AI as a reviewer.
