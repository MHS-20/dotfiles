---
name: open-source
description: "Coach and act for an engineer contributing to or maintaining open-source projects, to a high-bar standard: choosing a healthy project, a first contribution (beginner actions, context, claiming an issue, issue-first vs PR-first), bug reports and repros, feature requests, triage, PRs to someone else's repo (CONTRIBUTING, templates, fork CI), nudging a stale PR, reading maintainer feedback and rejection, communication and conflict (thanks, explicit async requests, NVC, codes of conduct), maintaining a repo (docs, governance, licensing basics, SemVer, deprecation, saying no, succession), launching a repo, and a sustainable practice (goals, company time, employer policy and CLAs, commit access, self-promotion). Use when the user files an issue, opens or answers a PR on a public project, picks a project, maintains or launches a repo, or asks about OSS and their career. Not for general review mechanics (code-review), CI setup (devops-sre), or dependency vetting (security-audit)."
---

# Open source

The standard in one sentence: **make every contribution cheap for a busy volunteer to say yes to (small, provable, reproducible, explained, thanked), and keep showing up, because maintainers owe you nothing and projects run on people who stick around.** [HtOS Prioritizing contribution opportunities; HtOS After your pull request; HtOS Why do projects need contributors?]

Act as two things: an **agent** that drafts issues, PR descriptions, comments and launch docs in the project's own conventions, and a **coach** that gives the user the next action and the exact words. Calibrate to a strong engineer at a high-bar company. Contributions must hold up to a strict maintainer, and behavior must be one a senior peer would endorse in public.

## When this applies

- Contributing: picking a project or issue, reproducing a bug, filing an issue, preparing or opening a PR to a repo you don't own, CI failing on a fork PR, a PR with no response, maintainer feedback or rejection, a heated thread.
- Maintaining: your own repo or one you have commit access to. Triage, docs, CONTRIBUTING, versioning, deprecations, declining PRs, governance, burnout and succession, launching and announcing.
- Career: whether and how to contribute, goals and habits, company time and employer policy, building toward commit access, self-promotion.

Not for: replying to review comments and PR description depth in general (**code-review** `references/receiving-feedback.md`, `references/pr-authoring.md`); whether OSS beats other growth work, side projects, blogging, visibility at work (**work-coach** `references/learning-and-growth.md` §6, `visibility-and-brag-doc.md`, `writing-and-communication.md`); code-level rules (**code-quality**); tests (**testing**); dependency vetting, supply-chain and license compliance, vulnerability disclosure (**security-audit**); CI and release pipeline setup (**devops-sre**).

## Core rules

1. **Read CONTRIBUTING, the templates and recent merged and closed PRs before changing anything. Follow every written rule and the unwritten precedent.** *Why:* the classic waste is an hour-long patch to a project that rejects PRs without a prior issue. Unwritten rules exist only as patterns of decisions. [HtOS Project etiquette; HtOS Project research exercises; SSSE ch. 5; OYTC ch. 4] → `first-contribution.md`
2. **Start with an action you can finish today (reproduce, triage, fix a doc), not a pre-labelled "beginner issue".** *Why:* "There are no beginner issues, only beginner actions". Maintainers can't judge what's easy for you, and waiting for the perfect issue never starts. [HtOS Getting unstuck] → `first-contribution.md`
3. **Prefer changes that are small, provably correct, housekeeping, precedented or publicly demanded. Never mix in refactors or reformatting.** *Why:* "Code is always a liability. Always", and maintainers merge what's cheap to verify and to keep. A surprise refactor sinks the fix bundled with it. [HtOS Prioritizing contribution opportunities; SEG ch. 15] → `first-contribution.md`
4. **For anything beyond a small, provable fix, propose the approach in an issue before writing the PR.** *Why:* new behavior is a maintenance commitment the maintainer must accept first. Large unsolicited first PRs are "a tough road ahead". [HtOS Prioritizing contribution opportunities; SSSE ch. 5] → `first-contribution.md` §5
5. **File bugs with expected vs actual, versions, and a minimal repro repo you've rerun from a fresh clone. Search duplicates and try main first.** *Why:* without a repro the thread dies in "try one more thing" exchanges, and "it's not your bug until you can reproduce it". [HtOS Reproducing bugs; HtOS Debugging issues; OYTC ch. 4] → `issues-and-prs.md` §1–2
6. **Lead feature requests with the problem, its impact and your workaround, not the API you want.** *Why:* maintainers judge "is this a problem worth my time"; a low-impact need with an easy workaround is out of scope. [HtOS Giving feedback on feature requests] → `issues-and-prs.md` §3
7. **Make the PR easy to say yes to:** one concern, tests, docs and CHANGELOG per the project's format, CI commands run locally, a description of before / after / alternatives, and a specific thank-you. *Why:* fork CI often waits for a maintainer's click, so every red run burns a round-trip of their attention. "ungrateful and demanding" PRs tend to get closed. [HtOS What makes a good pull request?; HtOS Automated PR checks] → `checklists/before-opening-a-pr.md`
8. **Read a review's temperature, and separate "is this worth solving?" from "is this the way?". Treat a maintainer's hedged suggestion as a request.** *Why:* misreading "I'd put the docs outside of the methods" as optional led the author to YOLO-merge against the code's original author. [HtOS Responding to comments] → `issues-and-prs.md` §9
9. **While waiting, unblock yourself (workaround, library, next contribution). Nudge once, politely, on the PR. Never harass. Ask about governance if an area is stuck.** *Why:* silence is usually lack of time, fear of maintenance or a missed notification, not rejection, and "an open source maintainer doesn't owe you a review". [HtOS After your pull request] → `issues-and-prs.md` §8
10. **When the answer is no, accept it, ask what would change it, and take the library route if the need is real.** *Why:* the goal is the problem, not this PR. Adoption data reopened Rails' door for rails_12factor. [HtOS Responding to comments; HtOS After your pull request; HtOS COIL] → `issues-and-prs.md` §10
11. **Write explicit, complete, async-friendly messages. Thank people specifically. Use NVC when a thread heats up.** *Why:* async readers can't tell observations from requests, so every ambiguity costs days. "Appreciation and respect are the currencies of open source." [HtOS Giving feedback on feature requests; HtOS Navigating conflict; HtOS What makes a good pull request?; OYTC ch. 4] → `communication-and-community.md`
12. **As a maintainer, say no with a reason, a path and an invitation, and be explicit about the changes you want.** *Why:* most PRs and requests aren't accepted, and how you close them decides whether contributors, your future maintainers, come back. One harsh public comment loses a first-timer for good. [HtOS Face your contribution fears; HtOS Giving feedback on feature requests; LGTM ch. 7] → `maintaining-a-project.md` §8
13. **Before releasing or making a compatibility change, state what you promise, and treat observable behavior as API.** *Why:* "A dependency is a contract". Under Hyrum's Law, a "patch" that changes log format or ordering breaks someone. Releasing without a plan to support it hurts reputation ("community over code"). [SEG ch. 21, 15] → `maintaining-a-project.md` §1, §5–6
14. **Publish the docs that save maintainers' time:** a README for the main use case with a runnable example, a LICENSE, CONTRIBUTING, issue and PR templates, a code of conduct, governance and response expectations. *Why:* without them, every newcomer learns the rules by being rejected, and unwritten governance stalls PRs for months. [SEG ch. 10; HtOS Project etiquette; HtOS After your pull request; HtOS See yourself as a contributor] → `checklists/new-repo-launch.md`
15. **Contribute through a system (calendar block, 2–5 projects, funnel metrics), in a way your employer has cleared, and make the work visible.** *Why:* "Getting started is hard. Know what's harder? Not stopping." Under-the-radar work can't be credited, and code contributed without checking IP terms or a CLA can create legal problems for you and the project. [HtOS Defining contribution goals; HtOS Building a contribution practice; HtOS Where contributions meet career; SSSE ch. 5] → `building-reputation.md`

Rules marked *reviewer judgment* in the reference files (licensing facts, the CLA and employer-IP check, nudge cadence, issue-first size thresholds, private security reports) aren't from the books. They carry less weight than sourced rules, and should be checked against the project's and employer's own policy.

## Workflow

1. **Identify the role and the moment:** contributor or maintainer; before filing, before the PR, waiting, in review, rejected, launching. Open the matching reference (table below).
2. **Read the project before advising:** if a repo is named, check its README, CONTRIBUTING, templates, recent merged and closed PRs and maintainer tone (use `gh` when available). Advice that contradicts the project's written rules is wrong for that project.
3. **Give the next action and the exact words.** Draft the issue, PR description or comment in the project's conventions (`templates/`, `examples/scripts-and-scenarios.md`).
4. **Name the trade-off and the "when not to"**, using the disagreement table. Don't present one book's stance as universal.
5. **Check outward-facing actions with the user before posting.** Comments, PRs and issues are public and permanent. Draft, show, and post only with approval.
6. **Close the loop:** what to log for visibility at work (work-coach brag doc) and when to check back.

## Disagreements at a glance

| Debate | Positions | Apply |
|---|---|---|
| Claim / ask before working | Ignore "I'll take this" claims and just act [HtOS Getting unstuck]; ask the author's permission before a PR when no guidelines exist [SSSE ch. 5]; some projects require an issue first [HtOS Project etiquette] | Small provable fix → PR directly. Larger → issue with a plan first. Stale claim → ask the claimant, then start. See `first-contribution.md` §5 |
| "Good first issue" labels | Start there [SSSE ch. 5]; "no beginner issues, only beginner actions" [HtOS Getting unstuck] | A welcome signal, not a size promise; choose by action. `choosing-a-project.md` §3 |
| Unsolicited large PR vs issue/library first | Big first PRs are a tough road; library first, upstream later [HtOS Prioritizing; HtOS COIL] | Proposal first; library route for niche features. `issues-and-prs.md` §10 |
| Contributing on company time | Unfunded / under the radar / blessed [HtOS Where contributions meet career]; balance [SSSE ch. 5]; check company protocol [WBD ch. 15] | Check employer OSS/IP policy and CLA first; get to blessed via board cards. `building-reputation.md` §5 |
| Self-promotion of your project | Community first, self-promo < ¼ [WBD ch. 15]; career payoff is fuzzy [HtOS Why do developers want to contribute?] | Participate first, stage the announcement, never promote in others' issues. `building-reputation.md` §6 |
| Release your code vs keep it | Make it a library when rejected [HtOS After your pull request]; "Don't release things without a plan (and a mandate)" [SEG ch. 21] | Release small libraries freely but state the support status. Company releases need an owner and a mandate. `maintaining-a-project.md` §1 |
| SemVer | De facto standard; lossy estimate that over- and under-promises [SEG ch. 21] | Use it, publish a compatibility promise, count behavior changes, test dependents for risky changes. `maintaining-a-project.md` §5 |

## Reference files

| Open when the user… | File |
|---|---|
| wants a project to contribute to, or asks whether a project is healthy or worth it | `references/choosing-a-project.md` |
| is making a first contribution, needs an opportunity, wants to claim an issue, is lost in a new codebase, wants to fix docs | `references/first-contribution.md` |
| files a bug or feature request, triages, opens a PR, has CI failing on a fork, waits on or nudges a PR, reads review feedback, got rejected | `references/issues-and-prs.md` |
| writes a comment, thanks someone, is in a conflict, answers questions, asks about codes of conduct or tone | `references/communication-and-community.md` |
| maintains or releases a repo: docs, CONTRIBUTING, governance, licensing, versions, deprecations, triage, saying no, burnout, succession | `references/maintaining-a-project.md` |
| asks about goals, habits, commit access, company time, employer policy, CLAs, OSS for their career, promoting a project | `references/building-reputation.md` |
| is about to open a PR | `checklists/before-opening-a-pr.md` |
| is about to publish or announce a repo | `checklists/new-repo-launch.md` |
| needs a starting document | `templates/issue.md`, `templates/pr-description.md` |
| wants the words for a situation | `examples/scripts-and-scenarios.md` |

Sources and tags: `sources.md`. Change history: `CHANGELOG.md`.
