# Choosing a project

Contents: 1 Start from what you use · 2 Health signals · 3 "Good first issue" labels (disagreement) · 4 When to walk away · 5 Choosing dependencies vs choosing where to contribute

## 1. Start from what you use

- **Pick projects you already use every day, in a language you know. Start with your dependency lockfile.** *Why:* your existing usage is a head start on context, and every hour spent there pays back in your day job (debugging, earlier bug discovery). A project picked for no reason "other than 'experience with open source'" gets dropped at the first silence. [HtOS Defining contribution goals; SSSE ch. 5]
- **Work on 2–5 projects: one large, popular one and one small, focused one.** *Why:* with one project, a single unresponsive maintainer stops you completely. With more than five you can't build context in any of them. [HtOS Defining contribution goals]
- **Prefer dependencies your employer relies on.** *Why:* it's the shortest path to contributing on company time and to showing impact at work (see `building-reputation.md` §5). [HtOS Where contributions meet career]

## 2. Health signals (check before investing more than an hour)

| Signal | Where to look | Bad sign | Source |
|---|---|---|---|
| Accepts outside contributions | README, CONTRIBUTING | "not looking for external help", or no guidelines at all | [SSSE ch. 5; HtOS Project etiquette] |
| Process is written down | CONTRIBUTING, issue/PR templates, GOVERNANCE, CODE_OF_CONDUCT, RUNNING_TESTS-style files | nothing; or rules only visible as rejections | [HtOS Project etiquette] |
| Responsiveness | Closed issues: typical time to first response. Open issues: share of "old" (> 1 month) with no reply | months of silence on most issues and PRs | [HtOS Project research exercises; HtOS After your pull request] |
| Tone | Maintainer comments on recent issues/PRs | intentional meanness, mocking newcomers | [HtOS Face your contribution fears; LGTM ch. 7] |
| Docs quality | README, reference docs, examples | no docs, stale docs. Docs quality "is usually a pretty good indicator of how well a product will be maintained" | [SEG ch. 10] |
| Tests and CI | Can you run the suite? Is main green? | no tests, or main red for weeks | [SEG ch. 21; HtOS Automated PR checks] |
| Support policy | Which versions still get fixes | the version you use is end-of-life, so patches to it are wasted | [HtOS Project etiquette] |
| Compatibility promise and breaking-change history | Changelog, release notes, versioning policy | frequent unannounced breaking changes | [SEG ch. 21] |
| Code of conduct | CODE_OF_CONDUCT.md | none, plus hostile threads | [HtOS See yourself as a contributor] |

- **Run the age-and-comment-count exercise before committing:** sort issues into "young" (≤ about a week) and "old" (> a month), and note comment counts. A young issue with no comments means you may be first. An old one with no comments is either hard or unclear, so find out which. Clusters of old issues with one label (e.g. ActiveRecord in Rails) show where maintainers need expertise, or where it's too hard to start. [HtOS Project research exercises]
- **Check who is commenting.** Badges show members and past contributors. Other commenters may be triagers with no authority, so their opinion isn't the project's. [HtOS Project research exercises]
- **Lurk first if you can't judge the maintainers.** Read a few weeks of issues and PRs before your first comment. [HtOS Face your contribution fears]

## 3. "Good first issue" labels (disagreement)

| Position | Source |
|---|---|
| "good first issue" tags signal a project "perfect for a newcomer"; start there (e.g. Node.js), or use firsttimersonly.com | [SSSE ch. 5] |
| "There are no beginner issues, only beginner actions." A maintainer can't judge what's easy for you (curse of knowledge). A "beginner" label may hide ~4 h of work, or be handed off because the maintainer didn't want to do it | [HtOS Getting unstuck] |

**Apply:** treat the label as a sign the project welcomes newcomers, not as a promise the issue is small. Also choose by *action*: reproduce a reported bug, fix a doc that contradicts the code, add a missing example (see `first-contribution.md` §1). If a labelled issue still makes no sense after 30 minutes of reading, ask one specific question on it or move on. Don't take it as a verdict on your ability. (The 30-minute figure is reviewer judgment.)

## 4. When to walk away

- **A maintainer who is intentionally mean is a reason to leave, not to try harder.** *Why:* it's "a good sign that they don't know how to run a project effectively and are not a good place to start". The hostility isn't your fault. [HtOS Face your contribution fears] One harsh comment on a public PR is enough to make a first-time contributor "likely not contribute again". [LGTM ch. 7]
- **Total silence across the project** (no maintainer activity on anyone's issues or PRs) means the project is dormant. Fork it or move on rather than nudging. [HtOS After your pull request]
- **No contribution guidelines:** contribute only a bug fix you already have, and ask the author before opening the PR (see `first-contribution.md` §5). [SSSE ch. 5]
- **Code you can't get to run after a 15–30 minute timebox, and that no test or caller exercises,** is probably not where your effort counts. "It's okay to be a little bit selfish ... You don't have infinite time and energy." The caveat: don't skip the search and assume obscure code doesn't matter. [HtOS Documenting unfamiliar code]

## 5. Choosing dependencies vs choosing where to contribute

Vetting a library before your *company depends on it* (CVEs, supply chain, licenses in your build) is **security-audit**'s job (`references/supply-chain-and-dependencies.md` §2–4). The health questions overlap, and these are the ones SE@Google asks before taking on a dependency: tests you can run and that pass; who provides it; what compatibility it promises; whether supported usage is documented; popularity; how long you'll depend on it; how often it breaks; who will do the upgrade. [SEG ch. 21]
