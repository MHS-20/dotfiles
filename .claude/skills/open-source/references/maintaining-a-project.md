# Maintaining a project

For your own repo, or once you have commit access. Launch steps: `checklists/new-repo-launch.md`.

Contents: 1 Decide whether to release at all · 2 Licensing basics · 3 Docs a project needs · 4 Contributor docs and governance · 5 Compatibility, versions, releases · 6 Deprecating · 7 Triage · 8 Reviewing and saying no · 9 Automate the repeated comments · 10 Sustainability and succession

## 1. Decide whether to release at all

- **"Don't release things without a plan (and a mandate) to support it for the long term."** *Why:* Google's open-sourced gflags rotted once its authors moved on. "nobody could tie that support back to the priorities for any particular team", and an external fork took over. [SEG ch. 21]
- **Budget for external users costing more than internal ones.** *Why:* "Dependent users that you cannot monitor ... will eventually exert some form of Hyrum's Law inertia" (AppEngine's paying users blocked a runtime upgrade for ~3 years). [SEG ch. 21]
- **"Community over code".** Great code with poor community behavior still damages the project and your reputation. [SEG ch. 21]
- **Avoid an internal/external fork.** "Given time, all forks will become expensive." If outside patches can't flow back into your internal copy, the release is "throw over the wall". [SEG ch. 21]
- **Say honestly what you'll support.** Options after release are support it, deprecate it carefully, or let it break, and all three are legitimate. Put the status in the README ("experimental, no compatibility promise" is fine). [SEG ch. 15, 21]
- **A small personal library is fine** (the library route in `issues-and-prs.md` §10). Write the maintenance status down, and expect that if it gets popular you'll be maintaining it. [HtOS After your pull request]

## 2. Licensing basics (reviewer judgment, not from the books)

None of the sources cover licensing. These are standard facts. Check choosealicense.com and the license text, and ask your employer's legal or OSPO for anything at work.

- **No license file means nobody may legally reuse your code** (default copyright), whatever the repo's visibility. Add a `LICENSE` file before announcing.
- **Permissive** (MIT, BSD-2/3, Apache-2.0): anyone may use it, including in closed source, keeping the notice. Apache-2.0 adds an explicit patent grant and a NOTICE convention, so it's a common default for company-backed projects.
- **Copyleft** (GPL-3.0, AGPL-3.0; weak: LGPL, MPL-2.0): distributed derivative works must stay under the same license. AGPL also covers network use. Many companies restrict depending on (A)GPL code, which limits adoption.
- **Use the SPDX identifier** (`MIT`, `Apache-2.0`) in package metadata. Don't write your own license.
- **Contributions:** without a CLA, contributors keep copyright and license their contribution under the project license (see SE@Google's note that "the project originator doesn't own that contribution, they only have rights to it" [SEG ch. 21]). Decide up front between a DCO (`Signed-off-by:` via `git commit -s`, low friction) and a CLA (a signed agreement, more friction, sometimes required by companies and foundations). Document it in CONTRIBUTING.
- **Dependencies you vendor or bundle** bring their licenses with them. License compliance for dependencies → **security-audit**.

## 3. Docs a project needs

- **README = landing page for the most common use case:** what it is and why (one paragraph), install, one runnable example, link-outs. It's a "traffic cop". If it scrolls for screens, split it into guides. [SEG ch. 10; HtOS Understanding documentation]
- **One guide per persona when needs diverge** (Sprockets: integrators, JS users, plugin authors, internals contributors), keeping the README for the main persona. *Why:* one giant README overwhelmed everyone. Trade-off: guides drift faster than reference docs. [HtOS Understanding documentation]
- **Keep user docs apart from contributor docs** (README and guides vs CONTRIBUTING and internals docs). Design reasoning goes to design docs or ADRs, not the API reference. [SEG ch. 10]
- **Include the install line and the import/require in docs,** even if they feel redundant. *Why:* your library may be the reader's first package in that ecosystem. [HtOS Documentation example prerequisites]
- **List every environment variable and global config in one README table,** with what each changes. [HtOS Documenting inputs]
- **Use `<placeholder>` for values the reader must replace,** and always for destructive or expensive commands (`rm -rf <directory you want gone>`). *Why:* people paste `/your/path/here` literally, while angle brackets fail loudly. [HtOS Documenting inputs]
- **Document outputs, errors and side effects that users must handle** (library-raised exceptions, files or containers created, plus the teardown step). [HtOS Documenting outputs] Comment-level rules → **code-quality** `references/comments-and-docs.md`.
- **Keep docs in the repo, reviewed with the code, with a way to report doc bugs. Mark stale docs** ("This no longer works! See <link>") instead of leaving them looking authoritative. Docs without owners rot: ~90% of Google's wiki was unviewed. [SEG ch. 10]
- **Write the doc when you've explained something twice.** "If you have to explain something to someone more than once, it usually makes sense to document that process." [SEG ch. 10]
- **Keep examples executable and tested** (doctests, rundoc-style runners) where side effects allow. [HtOS Documentation examples]

## 4. Contributor docs and governance

Write down what contributors otherwise learn only by being rejected. [HtOS Project etiquette; HtOS After your pull request]

- **CONTRIBUTING:** how to run the tests, whether an issue must come before a PR (and for which changes), the CHANGELOG format, style rules not enforced by tools, where discussion happens, CLA/DCO.
- **Issue templates** that ask for expected vs actual, versions, and a repro, and say plainly that bug reports without a reproduction will likely not be fixed. [HtOS Project etiquette]
- **A PR template:** description, how it was tested, type of change, checklist. [HtOS How to make a pull request]
- **CODE_OF_CONDUCT** with an enforcement contact. [HtOS See yourself as a contributor]
- **A support policy:** which versions get fixes. [HtOS Project etiquette]
- **Governance:** who can merge which areas, a backup when an area owner is away, and the response time to expect. *Why:* the author's PRs sat for months because one area owner blocked all the other maintainers, and nobody had written down who else could decide. [HtOS After your pull request]
- **SECURITY.md** with a private reporting channel (reviewer judgment; process → **security-audit**).
- **Be consistent before you write a rule down.** "You have to be consistent before you can be explicit". Codify the rules your reviews already apply. [HtOS Project etiquette]

## 5. Compatibility, versions, releases

- **Publish a compatibility promise:** what you keep stable (API? behavior? ABI?), how long releases are supported, how breaking changes are announced. *Why:* "A dependency is a contract ... Providers should be clear about what they are trying to promise over time." Boost and the C++ standard library are both fine projects, but users can only plan against the one that states its promise. [SEG ch. 21]
- **Use SemVer, and know what it is:** "a lossy-compression shorthand estimate for 'How risky does a human think this change is?'". [SEG ch. 21]
  - Bump for **behavior** changes, not only signature changes. [SEG ch. 21]
  - **Hyrum's Law:** "With a sufficient number of users, every observable behavior of your system will be depended upon by someone". Log format, output order of an "unordered" result and timing have all broken users in a "patch". Treat observable behavior changes as risky even when they're "not API". [SEG ch. 21]
  - Mark internals private with the language's access control. Naming (`DoNotTouch`) doesn't stop people reaching in. [SEG ch. 21]
  - Avoid needless major bumps: one breaking change to a rarely used function forces every dependent onto a new major (overconstraint). [SEG ch. 21]
- **Remember who pays for a breaking change.** Maintainers "bear a tiny fraction of the cost of the resulting version bump", and it's always tempting to redesign without legacy constraints. Weigh the cost to users, not your convenience. [SEG ch. 21]
- **For risky changes, gather evidence instead of guessing:** run the tests of important downstream dependents. A pure internal refactor needs your own tests plus a sample of dependents. Removing deprecated API or changing observable behavior needs as much downstream testing as you can afford. Better still, ship a migration tool or a codemod with the break. [SEG ch. 21]
- **Keep a CHANGELOG** in a stated format, with an Unreleased section contributors add to. [HtOS What makes a good pull request?]

## 6. Deprecating

- **Deprecate only when the replacement exists and is production-ready, not beta.** [SEG ch. 15]
- **Make every deprecation warning actionable** (names the replacement or the exact next step) **and relevant** (fires when the user writes or touches that code; migration notices go out months before removal, not the weekend before). Don't flood users with transitive warnings: alert fatigue makes them ignore all of them. [SEG ch. 15]
- **Don't count on a warning to migrate anyone.** Advisory deprecation produces "(slightly) fewer new uses" but "rarely leads to teams actively migrating". Removal needs a date, a migration guide or tool, and someone doing the work. "Hope is not a strategy." [SEG ch. 15]
- **Prefer evolving in place.** It's usually cheaper than a replacement once turndown costs are included. [SEG ch. 15]
- **Design for removal from day one:** how easily can users migrate off this? Can parts be replaced incrementally? [SEG ch. 15]
- Org-wide deprecation programs and large migrations → **refactoring** `references/large-scale.md`.

## 7. Triage

- **Label "good first issue" only for issues you're willing to coach to completion,** with concrete pointers (files, the test to copy). *Why:* maintainers often tag issues they don't want to do themselves. Coaching then costs more than the fix, and the contributor feels they failed a "beginner" task. [HtOS Getting unstuck]
- **Require a reproduction, gently but firmly,** and don't play "try one more thing" (time asymmetry). [HtOS Reproducing bugs]
- **Timebox each issue** (5–10 min to try a repro). "Putting it down and walking away is a skill." [HtOS Reproducing bugs]
- **Link duplicates and close them, close fixed-on-main issues, and ask to close stale threads.** [HtOS Debugging issues; HtOS Project research exercises]
- **Recognize repeated diagnoses.** If you can name the cause on sight, automate or document that diagnosis. [HtOS Reading and categorizing issues]
- **Invite triagers.** Five minutes a contributor spends on an issue saves you five, and steady triagers are your future maintainers. [HtOS Why do projects need contributors?]

## 8. Reviewing contributions and saying no

- **Decide on the opportunity before the implementation, and tell the contributor which one you're judging.** [HtOS Giving feedback on feature requests; HtOS Responding to comments]
- **Use the impact × maintenance grid:** accept high-impact, low-maintenance changes; decline low-impact, high-maintenance ones. Low-impact changes with an easy app-level workaround may be "out of scope". [HtOS Giving feedback on feature requests]
- **Say no with a reason, a path, and an invitation.** Close kindly: why, what they can do instead (their own library, a workaround), and an invite to keep contributing. *Why:* the majority of PRs and feature requests aren't accepted, and an explained "no" keeps contributors, who are your future maintainers. Script: `examples/scripts-and-scenarios.md` §7. [HtOS Face your contribution fears; HtOS Giving feedback on feature requests]
- **Be explicit about requested changes.** Write "Please move the docs outside the methods", not "I'd put the docs outside of the methods". *Why:* hedged maintainer wording is the most common misread in reviews, including the YOLO-merge in the author's own story. [HtOS Responding to comments]
- **Be decent to first-timers on public PRs.** A harsh comment loses the contributor and signals the project is hostile. [LGTM ch. 7] Comment-writing rules → **code-review** `references/writing-comments.md`.
- **Gauge the review cost up front and say when you'll look:** "Thanks! This needs a careful look; I'll review it this weekend." *Why:* silence is the top complaint of contributors who quit. The author admits to sometimes forgetting PRs he deferred. (Wording is reviewer judgment.) [HtOS After your pull request]

## 9. Automate the repeated comments

- **Turn a review comment you keep repeating into a linter rule, formatter or CI check.** *Why:* it lets contributors "self-service" problems before a human looks, and removes nitpick friction. [HtOS Prioritizing contribution opportunities; HtOS Automated PR checks]
- **Check for a CHANGELOG entry in CI, and make sure fork PRs can run the non-secret checks.** [HtOS Automated PR checks] CI design → **devops-sre** `references/ci-cd-pipelines.md`; secrets → **security-audit** `references/supply-chain-and-dependencies.md`.

## 10. Sustainability and succession

- **Losing maintainers "is inevitable"** (burnout, job changes, death: Rake's Jim Weirich). Plan for it. [HtOS Why do projects need contributors?]
- **Keep at least two active owners with real context, and update OWNERS when people move.** *Why:* Google's two-owner rule failed when both owners moved on and nobody updated the file, then a security upgrade came due. [SEG ch. 21]
- **Grow maintainers from contributors.** They come from people who triage, review and stick around. Give commit access to steady triagers; Rails did. [HtOS Why do projects need contributors?; HtOS Why does this book exist?]
- **Record decisions where future maintainers will find them** (PR descriptions, CHANGELOG, design notes). Even so, nothing fully replaces "someone who was there at the time of the decision". [HtOS Why do projects need contributors?]
- **Say when you're away or done.** Post a pinned status, name a backup, or archive the repo with a pointer to a maintained fork. *Why:* a vacation or abandonment looks identical to ghosting from outside. (Reviewer judgment, from the causes listed in [HtOS After your pull request].)
- **Funding is unsolved** (sponsors, foundations, company time). Sustainable models are still being worked out. [HtOS Where contributions meet career]
