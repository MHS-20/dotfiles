# Team Working Agreement: code review

<!-- Source: LGTM ch. 3, 4, 10; SE@Google ch. 8. Keep this file in its own repo; changes via PR approved by every member. Fill in the <> parts; delete what the team doesn't need. -->

Version: <n> · Last refined: <date> · Next checkpoint: <end of sprint / quarter / year>

## 1. Goals
Our reviews exist to: <codebase stability and maintainability>, <recordkeeping>, <knowledge sharing>, <finding bugs?>, <mentoring?>

## 2. Workflow
1. Start: <new or changed code ready on a branch>
2. Request: <open a PR using the template, all CI gates green, assign reviewers via CODEOWNERS, post in #channel?>
3. Review: <what reviewers check: see Focus>
4. Feedback: <comments use signals; author replies to every thread; new commits on the same PR unless rework was agreed>
5. Sign-off: <N approvals + all gates green>
6. End: <merge / deploy to QA>

## 3. Review focus
<complexity, consistency, conventions, error handling, naming, resource management, security, tests, docs: say which are blocking>

## 4. Blocking vs. non-blocking
- **Blocking:** unmet acceptance criteria, security issue, regression, failing tests, performance regression, major deviation from the style guide (linked), clear smell with a named cost, <…>
- **Non-blocking:** style preferences, formatting the tools missed, doc nitpicks, optional features, minor refactors, unrelated improvements (→ ticket)
- **Withholding approval** is allowed only for: <blocking items, planned maintenance window>. Rejecting a PR means <…>.
- New situations are added at the next retro.

## 5. Approvals
- Who may approve: <everyone on the team / after N months as informational reviewer>
- Minimum approvals: <2>. Team-wide changes (this TWA, API version migrations): <all core members>
- Self-approval: **not allowed**, except under the Emergency playbook below.

## 6. Response times
- First review response: within <12 h / 24–36 h / 2 days>
- Author response to feedback: within <…>
- Follow-up allowed after: <…>
- Reviewing: in sessions of 25–45 minutes, not more than about 60

## 7. PR size
Atomic; relevant files only; under <500> lines and <20> files; reviewable in 10–20 minutes. Good examples: <links>

## 8. Comments
- Signals: `needs change:` `needs rework:` `align:` `levelup:` `nitpick:` (or Conventional Comments: say which)
- Nitpicks are labeled and never block.
- Expected depth of review: <every PR gets the same diligence: intent, correctness, tests, design fit>
- Resolved-but-unaddressed comments may be reopened by the reviewer.
- Go offline after <a few days stalled or more than 10 comments on one point>; bookend the outcome on the PR.

## 9. Style
- Style guide: <link>. Formatter and linter run in presubmit; formatting is never discussed in review.
- If the same mechanical comment comes up more than 3 times, add a lint rule.
- Naming stalemate: clarity > <…> > <…>.
- Rule changes: a PR to the style guide naming a problem shown in our code, decided by <owners/everyone>.

## 10. Code of conduct
Review the code, not the colleague. <full code of conduct or link>

## 11. Pairing and mobbing
- Code written in a pair or mob still gets a PR review. The PR records the why, the skipped alternatives and other considerations.
- Pairing is voluntary; sessions of <30–60 min>, at most <3–4 h/day>.

## 12. Emergency playbook
- **Valid emergencies:** security incident with data or users at risk; revenue loss; regulatory deadline. **Not** emergencies: a manager's deadline, someone's upcoming time off.
- **Who may invoke:** <small list, agreed with security/SRE>. How: <ticket/form with justification>.
- **Bypass allowed (in order of preference):** single approver → manager approver → self-approval with a reason (auto-notifies <lead>). No approver: <not allowed>. Valid for: <time window>.
- **Afterwards:** execution record (who, what was done incl. deviations, access granted, when, justification link); tell the team at the next meeting; analyze how well the procedure worked.

## 13. Consequences
| Violation | Consequence |
|---|---|
| Self-approval outside an emergency | <approval rights revoked for N weeks> |
| Harsh or personal comments | <documented record; conversation with lead> |
| Repeatedly missed response times | <reminder, then escalation> |

## 14. Refinement
Discussion → Decision → Dissemination. Checkpoints: end of each <sprint>, end of each year (required), after each production outage ("should the review have caught part of the root cause?").
