# Before opening a PR to someone else's project

General author checklist (self-review, size, description) → code-review `checklists/author-before-requesting.md`. These are the extra checks for a project you don't own.

**Is this PR wanted?**
- [ ] Read README, CONTRIBUTING, CODE_OF_CONDUCT, and the PR/issue templates.
- [ ] An issue is required first, or the change is more than a small provably correct fix → the issue exists, it has my proposed approach, and a maintainer has signalled interest.
- [ ] Nobody active is already on it (checked recent comments and linked PRs).
- [ ] The version I'm fixing is still supported.
- [ ] I checked the bug still exists on main.
- [ ] Looked at 3–5 merged PRs like mine and copied their shape (tests, CHANGELOG, commit style).
- [ ] First contribution: checked my employer's OSS policy, and the CLA/DCO the project needs.

**Is it reviewable?**
- [ ] One concern. No reformatting, no refactor mixed with the fix, no unrelated "while I was here".
- [ ] Follows the project's style, documented and inferred.
- [ ] Tests added or updated: a failing test that now passes for a bug, coverage of new behavior for a feature.
- [ ] Docs, examples and CHANGELOG updated in the project's format.
- [ ] Ran the CI commands from the CI config locally, and they pass.
- [ ] Branch is on my fork, named `<me>/<short-description>`, rebased on current main.

**Is it easy to say yes to?**
- [ ] Title: imperative, specific, about 50 characters, with the closing keyword (`Fixes #N`).
- [ ] Description: the world before, the world after, alternatives considered, how I tested, links to the issue, precedent and evidence. Template: `templates/pr-description.md`.
- [ ] Every template section filled, or marked N/A with a reason.
- [ ] A specific thank-you.
- [ ] Tone check: no demands, no "just", no urgency the maintainer doesn't share.

**After opening**
- [ ] CI is pending because the fork needs approval → comment that the checks pass locally. CI is red → compared against main first.
- [ ] Calendar reminder to check back (~1 week active project / ~2–3 weeks small project) before any nudge.
- [ ] Next contribution started, so I'm not blocked waiting.
