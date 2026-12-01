# Before opening a PR to someone else's project

General author checklist (self-review, size, description) → code-review `checklists/author-before-requesting.md`. These are the extra checks for a project you don't own.

**Is this PR wanted?**
- [ ] Read README, CONTRIBUTING, CODE_OF_CONDUCT, and the PR/issue templates. [HtOS Project etiquette]
- [ ] An issue is required first, or the change is more than a small provably correct fix → the issue exists, it has my proposed approach, and a maintainer has signalled interest. [HtOS Project etiquette; SSSE ch. 5]
- [ ] Nobody active is already on it (checked recent comments and linked PRs). [HtOS Getting unstuck]
- [ ] The version I'm fixing is still supported. [HtOS Project etiquette]
- [ ] I checked the bug still exists on main. [HtOS Debugging issues]
- [ ] Looked at 3–5 merged PRs like mine and copied their shape (tests, CHANGELOG, commit style). [HtOS Project research exercises]
- [ ] First contribution: checked my employer's OSS policy, and the CLA/DCO the project needs. [HtOS Where contributions meet career; reviewer judgment]

**Is it reviewable?**
- [ ] One concern. No reformatting, no refactor mixed with the fix, no unrelated "while I was here". [HtOS Prioritizing contribution opportunities]
- [ ] Follows the project's style, documented and inferred. [OYTC ch. 4; SSSE ch. 5]
- [ ] Tests added or updated: a failing test that now passes for a bug, coverage of new behavior for a feature. [HtOS Debugging issues]
- [ ] Docs, examples and CHANGELOG updated in the project's format. [HtOS What makes a good pull request?; HtOS Documentation examples]
- [ ] Ran the CI commands from the CI config locally, and they pass. [HtOS Automated PR checks]
- [ ] Branch is on my fork, named `<me>/<short-description>`, rebased on current main. [HtOS How to make a pull request]

**Is it easy to say yes to?**
- [ ] Title: imperative, specific, about 50 characters, with the closing keyword (`Fixes #N`). [HtOS What makes a good pull request?]
- [ ] Description: the world before, the world after, alternatives considered, how I tested, links to the issue, precedent and evidence. [HtOS What makes a good pull request?] Template: `templates/pr-description.md`.
- [ ] Every template section filled, or marked N/A with a reason. [HtOS What makes a good pull request?]
- [ ] A specific thank-you. [HtOS What makes a good pull request?]
- [ ] Tone check: no demands, no "just", no urgency the maintainer doesn't share. [HtOS Navigating conflict]

**After opening**
- [ ] CI is pending because the fork needs approval → comment that the checks pass locally. CI is red → compared against main first. [HtOS Automated PR checks]
- [ ] Calendar reminder to check back (~1 week active project / ~2–3 weeks small project) before any nudge. [HtOS After your pull request; cadence reviewer judgment]
- [ ] Next contribution started, so I'm not blocked waiting. [HtOS After your pull request]
