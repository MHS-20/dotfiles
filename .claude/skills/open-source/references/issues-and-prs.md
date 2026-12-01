# Issues and pull requests

PR size, self-review, description depth and replying to review comments in general are owned by **code-review**: `~/.claude/skills/code-review/references/pr-authoring.md`, `references/receiving-feedback.md`, `checklists/author-before-requesting.md`. This file covers what changes when the repo isn't yours: no shared manager, async strangers, maintainers who owe you nothing.

Contents: 1 Before filing anything · 2 Bug reports · 3 Feature requests · 4 Triaging other people's issues · 5 Before opening a PR · 6 Title, description, template · 7 CI checks on a fork PR · 8 After submitting: waiting, nudging, ghosting · 9 Reading and answering review comments · 10 When the answer is no

## 1. Before filing anything

- **Search existing issues (open and closed) with the error message and 2–3 keywords.** Link related ones ("this looks similar to #1337 because you see the error message <message>"). *Why:* duplicates split the debugging context; "Searching for related issues should be the first step for anyone submitting an issue." [HtOS Debugging issues; OYTC ch. 4]
- **Try the latest release, then main.** *Why:* a surprising number of tickets close with "is it still broken?". Large projects have a lag between fix and release. [HtOS Debugging issues]
- **Read the issue template and follow it.** Some projects state that bug reports without a reproduction won't be fixed. [HtOS Project etiquette; OYTC ch. 4]
- **Security vulnerabilities never go in a public issue.** Use the project's SECURITY.md or private reporting channel. (Reviewer judgment, not from the books; disclosure process → **security-audit**.)

## 2. Bug reports

- **State expected vs actual, then give a minimal reproduction in code.** *Why:* reports without a repro go stale ("we never found the fix ... because we were never able to reproduce the behavior"). [HtOS Reproducing bugs]
- **Aim for the top of the repro ladder:** (1) no expected vs actual → (2) vague → (3) names code, no steps → (4) steps with gaps → (5) dedicated repro repo → (6) repo + run instructions → (7) repo + instructions + container. Aim for 6. [HtOS Reproducing bugs]
- **Build the repro like this:** a clean repo with nothing else; the minimum code that triggers it; a README with how to run it, the actual output, and why it's wrong; push it public; **clone it into a fresh directory (e.g. `/tmp`) and rerun from the README** (or have a colleague do it); link it from the issue. [HtOS Reproducing bugs]
- **Pin what usually breaks repros:** language and library versions (commit the lockfile), service versions (Postgres, Redis), OS and version, files you forgot to commit or that are gitignored, absolute paths. [HtOS Reproducing bugs]
- **For a regression, say the last version that worked**, and bisect if you can (see §4). [HtOS Debugging issues]
- **Thank the maintainers and stay subscribed. Answer their questions fast.** [HtOS What makes a good pull request?; HtOS Reproducing bugs]
- Template: `templates/issue.md`.

## 3. Feature requests

- **Lead with the problem, not the feature.** "All feature requests are solving a problem". Maintainers will ask "Could you share your use case?" anyway. [HtOS Giving feedback on feature requests]
- **Frame it as a bug where honest** ("unexpected behavior" or a "user experience bug"). *Why:* regressions and bugs are easier to accept than additions. [HtOS Reading and categorizing issues]
- **Give impact and the workaround:** how often you hit it, how painful it is, what you do today. *Why:* "If a problem is low impact and the workaround is easy to implement, then maintainers might opt to declare the issue out of scope." Say that up front rather than be surprised. [HtOS Giving feedback on feature requests]
- **Bring evidence:** precedent (a similar merged change), public demand (Stack Overflow, other issues). [HtOS Prioritizing contribution opportunities]
- **Expect "no" most of the time.** "The majority of feature requests do not get merged or accepted." [HtOS Giving feedback on feature requests] For niche needs, a library or plugin may be the right outcome (§10).

## 4. Triaging other people's issues

The highest-value contributions that need no commit access. [HtOS Reproducing bugs; HtOS Why do projects need contributors?]

- **Classify:** bug (regression or unexpected behavior) or feature request (modification or addition). Bugs → reproduce. Features → follow how this project's maintainers handle them. [HtOS Reading and categorizing issues]
- **Reproduce with a 5–10 minute timebox and a scratchpad of exact commands.** On success, post the steps verbatim, even "clone and cd into the directory". On failure, post your partial steps and ask what's missing. *Why:* your notes save the next person the same 10 minutes. [HtOS Reproducing bugs]
- **Push back on "just try one more thing" when there's no repro (time asymmetry).** One minute for them to type costs you ten to run. Be "gentle but firm": ask for a repro in code. "It's not your bug until you can reproduce it." [HtOS Reproducing bugs]
- **If it works for you and fails for them,** stop and get it to fail for them the way it fails for you, then compare environments. [HtOS Reproducing bugs]
- **Ask "Is it still broken?"** on reports against older versions, and close what main already fixed. [HtOS Debugging issues]
- **Revive or close stale threads:** "The last comment was in 2016. Can we close this issue?" closed the same evening. [HtOS Project research exercises]
- **Find the breaking commit by halving** (manually, or with `git bisect` once you have a script that passes on old and fails on new). Pitfalls: UI bugs that are hard to script; unrelated broken commits that look like the failure. Report the commit, then read its PR, tests and linked issues. [HtOS Debugging issues]
- **Turn the repro into a failing test,** and share it on the issue or as a "failing test" PR if the project accepts those. [HtOS Debugging issues]

## 5. Before opening a PR

Checklist: `checklists/before-opening-a-pr.md`.

- **Check whether an issue must come first** (CONTRIBUTING; §5 of `first-contribution.md` for the Apply rule). [HtOS Project etiquette]
- **One change per PR. No drive-by reformatting, no refactor mixed with a fix.** [HtOS Prioritizing contribution opportunities]
- **Follow the project's conventions, documented and inferred, and test thoroughly** "to make maintainers' jobs easy". [OYTC ch. 4; SSSE ch. 5]
- **Run the CI commands locally before pushing.** Read the CI config (`.github/workflows/*`, `.circleci/config.yml`) for the exact commands. *Why:* on fork PRs, CI often waits for a maintainer to approve the run. A red result then costs a full round-trip of their attention. [HtOS Automated PR checks]
- **Update what the project expects with every change:** CHANGELOG entry in their format, docs and examples that the change makes stale, tests. "If the example isn't valid and representative of the code, then it's worse than no example at all." [HtOS What makes a good pull request?; HtOS Documentation examples]
- **Use a branch on your fork** (`<you>/<short-description>`). Use the web editor only for typo-sized changes. *Why:* web-UI PRs are hard to amend when the maintainer asks for a change. [HtOS How to make a pull request]
- **Check the employer and CLA question if this is your first contribution to the project** (`building-reputation.md` §5).

## 6. Title, description, template

Depth → code-review `references/pr-authoring.md`. Open-source specifics:

- **Title: imperative, specific, about 50 characters.** "Fix logging to include request ID", not "Fix stuff". Use the project's closing keyword or tag convention (`Fixes #101`, `[ci skip]` only if the project uses it). [HtOS What makes a good pull request?]
- **Description: the world before, the world after, and alternatives you rejected.** Restate the bug in your own words and link the issue. Pre-answer "Did you consider X?". *Why:* the reviewer knows nothing of your hours on this, and listed alternatives show "which parts of your code are intentional and which are accidental". [HtOS What makes a good pull request?]
- **Fill the PR template.** Mark sections that don't apply as "N/A" with a reason rather than deleting them silently. [HtOS What makes a good pull request?]
- **Thank them, specifically.** "Thanks for the great tool, we just cleared out a significant memory leak in our app!" Thanks doesn't flip a merge decision. But "issues or pull requests that come across as ungrateful and demanding tend to get closed." [HtOS What makes a good pull request?]
- **Write commit messages as if each one could be the PR description** (title line, blank line, why). A single-commit PR takes its title and body from the commit. [HtOS What makes a good pull request?] (Local commit format: the **commit-messages** skill if the repo is yours; otherwise the project's convention.)
- Template: `templates/pr-description.md`.

## 7. CI checks on a fork PR

- **Pending, not running:** expected on many projects. Fork PRs can't see secrets (anyone could `print ENV["SECRET"]`), and hosts require approval to block crypto-mining PRs. Run the checks locally, then comment "All checks pass locally (`<commands>`)". [HtOS Automated PR checks]
- **Red:** first check whether main or other recent PRs fail the same way (flaky test, external service sunset). If so, don't fix it inside your PR. Fix it in a separate PR, and ask:
  > "The failing test on this PR also fails on main (<link>). All other checks pass. Are you OK merging this, or would you rather wait for a fix on main? I'm happy to open a separate PR for the flaky test."

  Otherwise reproduce locally (run only the failing test file; use the CI provider's local runner) and push the fix to the same branch. [HtOS Automated PR checks]
- CI setup and workflow design → **devops-sre** `references/ci-cd-pipelines.md`; secrets handling → **security-audit** `references/supply-chain-and-dependencies.md`.

## 8. After submitting: waiting, nudging, ghosting

- **Expect a first response in ~24 h on an active project and ~1 week on a small one.** Don't refresh. [HtOS After your pull request]
- **While waiting:** unblock yourself with a local workaround that *wraps* the library rather than patching it, with a comment like `# Remove when <PR link> ships`. Explore alternative implementations. Ask the issue reporter to try your branch and report back on the PR. Start the next contribution. "The best time to start your next contribution is before your last one is fully wrapped up." [HtOS After your pull request]
- **Recruit genuine comments, not a brigade.** Ask in the project's chat or forum with a specific request, or have a co-worker who felt the pain describe the impact. "you don't want to flood or 'brigade' the comments". [HtOS After your pull request]
- **Know why maintainers go quiet:** no time (66 libraries × 10 min = 11 h), decision fatigue and fear of maintenance burden ("reviewing pull requests [is] more taxing than making pull requests"), missed notifications, leave, gone for good. [HtOS After your pull request]
- **Diagnose before nudging:** is the whole project quiet, or only your PR? [HtOS After your pull request]
- **Nudge once, on your own PR, after a reasonable wait,** with an offer rather than a complaint:
  > "I wanted to check if anyone has thoughts on this at a high level? I'm happy to revisit or revise my proposal." [HtOS After your pull request]

  Reviewer-judgment cadence: first nudge after ~1 week on active projects and ~2–3 weeks on small ones. Second nudge only after another few weeks. Never DM maintainers privately about a public PR unless the project says to.
- **"An open source maintainer doesn't owe you a review. Do. Not. Harass. Maintainers."** [HtOS After your pull request]
- **If silence continues on an active project, ask about governance, not the person:** "Is there someone else who has authority to merge changes if this one developer never responds?" and "How long is a reasonable amount of time to wait for a response in this area?" *Why:* the author waited months because one area owner blocked everyone else, until another maintainer stepped in. [HtOS After your pull request]
- **Have an exit:** ship it as a library or plugin, or carry a fork, if the need is real (§10).

## 9. Reading and answering review comments

General mechanics → code-review `references/receiving-feedback.md`. Open-source specifics:

- **Read the temperature first.** Warm means leaning toward merge: find what's holding them back. Cool means leaning toward close: address the concern *and* bring more evidence. "-1" or 👎 are explicit. "generally considered bad practice. Could you share your use case" is cool but open. [HtOS Responding to comments]
- **Separate the opportunity from the implementation:**
  | They said | Do |
  |---|---|
  | Opportunity and implementation fine | cosmetic changes, or waiting for a second reviewer |
  | Opportunity yes, implementation no ("I think the idea is good but we shouldn't solve it by changing Active Record") | ask why, propose alternatives, explain your choice |
  | Opportunity no | the implementation is moot; make the case for the problem's impact, or take the library route |
  [HtOS Responding to comments]
- **Treat hedged suggestions from maintainers as requests.** "So I'd put the docs outside of the methods" or "This is what I would do" usually means "Make this change". Read harder when the commenter wrote the code ("Could be authors bias") or uses words like "harder to understand", "tough", "breaks the flow". *Why:* the author misread exactly such a comment as mild and YOLO-merged against the code's original author. "If you're uncertain, it's better to defer to the maintainer's opinions and ask for clarification." [HtOS Responding to comments]
- **When a request is unclear, show your homework, then ask:** search the term and look at how other PRs did it, then ask with a link to what you found (script in `examples/scripts-and-scenarios.md` §3). [HtOS Responding to comments]
- **Do every explicit request, then report back** ("Added the CHANGELOG entry under Unreleased; re-ran the suite"). [HtOS Responding to comments]
- **Disagree with consequences, not judgments.** List what their suggestion would cause ("it forces us to have tempfile as a prod dependency ... (I'm fine with that change, but it's a consequence)"). "can't" usually means "the trade-offs are undesirable". If they understand the trade-off and still want it their way, "consider keeping your existing request the same and making a second pull request for comparison". [HtOS Responding to comments]
- **The goal is the problem, not this PR.** "Your goal is to fix the core problem, not necessarily to get this specific pull request merged." [HtOS Responding to comments]

## 10. When the answer is no

- **Ask once what would change their mind, then accept it.** Projects differ in values (velocity vs stability). A rejection often reveals a value, like Rails declining a 1.20× speedup that would invalidate every user's cache. [HtOS Responding to comments; HtOS After your pull request]
- **Look for a non-breaking alternative.** The cache-key patch merged slower but compatible. [HtOS After your pull request]
- **Take the library route for niche or rejected features.** Wrap or extend the project in your own package. *Why:* a library is reusable and gets you unblocked, and adoption data can reopen the upstream discussion (rails_12factor reached millions of downloads, then Rails revisited the proposals). "If you find a maintainer can't or won't accept your code, consider making it into a library instead." [HtOS COIL; HtOS After your pull request] Caveat: you now maintain a public library (`maintaining-a-project.md` §1).
- **Leave the thread better than you found it.** Thank them, summarize the decision and the workaround for future searchers, and close your own PR if they asked you to. Rejection script: `examples/scripts-and-scenarios.md` §3.
