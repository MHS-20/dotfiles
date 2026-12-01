# Scripts and scenarios

Adapt these to the situation. Lines in quotes marked [HtOS …] are the book's own wording. The rest are written to the book's rules.

Contents: 1 Asking to work on an issue · 2 First PR to an unfamiliar repo · 3 Maintainer feedback and rejection · 4 Pinging a stale PR · 5 Writing a bug report · 6 Triaging and conflict as a helper · 7 Saying no as a maintainer · 8 Launching a repo · 9 Licensing questions · 10 Contributing from work

## 1. Asking to work on an issue

**Unclaimed issue, non-trivial change** (post a plan, not "can I take this?"; `first-contribution.md` §5):
> I'd like to work on this. I reproduced it on main (@abc123) with <steps>. The cause looks like `<file>:<function>` dropping `<x>` when `<y>`. My plan: <one or two sentences>, plus a regression test in `<test file>`. Does that direction work for you before I open a PR? If you'd prefer a different approach, e.g. <alternative>, I'm happy to do that instead.

**Claimed, but the claimant has been quiet for weeks:**
> @alex are you still working on this? No worries if you're busy. If you've moved on I'm happy to pick it up, or to help if you have a branch. I'll check back on <date> and start then if I haven't heard.

**Small, provably correct fix:** skip the ask and open the PR, linking the issue. [HtOS Prioritizing contribution opportunities]

**No contribution guidelines at all** [SSSE ch. 5]:
> Hi, I hit <bug> in <project> and have a small fix with a test (<n> lines). Would you be open to a pull request? I don't see contribution guidelines, so I wanted to ask first.

## 2. First PR to an unfamiliar repo: worked scenario

*Situation:* your team's service logs a deprecation warning from `libfoo` on every boot. You've never contributed to it.

1. **Context (30–60 min):** read README, CONTRIBUTING (it requires a CHANGELOG entry under "Unreleased" and says PRs are welcome without an issue for bug fixes). Skim 5 merged PRs: they all include a test and a one-line CHANGELOG entry. One closed PR was rejected for reformatting files. [HtOS Project etiquette; HtOS Project research exercises]
2. **Check it's still a problem:** reproduce on main. Search issues for the warning text: there's an open issue with no PR. [HtOS Debugging issues]
3. **Run their suite** following CONTRIBUTING. It fails on a missing env var the docs don't mention. Note it as a second, separate PR (docs fix). [SEG ch. 10]
4. **Fix minimally:** 3 lines plus one test that asserts no warning. No other edits. [HtOS Prioritizing contribution opportunities]
5. **Run the CI commands from `.github/workflows/ci.yml` locally.** [HtOS Automated PR checks]
6. **Open the PR** with the template in `templates/pr-description.md`: link the issue (`Fixes #412`), paste the warning, link the upstream changelog that introduced the deprecation, thank them. [HtOS What makes a good pull request?]
7. **CI shows "awaiting approval"** → comment: "All checks pass locally (`bundle exec rspec`, `bundle exec standardrb`)." [HtOS Automated PR checks]
8. **While waiting:** silence the warning in your service with a wrapper commented `# remove after libfoo#413 ships`. Open the docs PR from step 3. [HtOS After your pull request]

## 3. Maintainer feedback and rejection

**"Cool" comment: "I believe setting inline styles like this is generally considered bad practice. Could you share your use case where this feature would be helpful?"** (answer the use case; don't argue taste):
> Thanks for taking a look. My case: <concrete scenario>. We currently work around it with <helper>, which works, but <cost: duplicated in 4 apps / error-prone because…>. I found <n> similar questions (<links>). If this is out of scope for the library, would a documented helper pattern in the guide be useful instead?

**Implementation rejected, opportunity accepted** (the book's reply, adapted) [HtOS Responding to comments]:
> "I'm very open to implementation suggestions. Not performing this check in production on every error makes sense. We could add an environment check per @<username>'s suggestion, or make it a config option. ... Let me know what you think."

**Unclear request** [HtOS Responding to comments]:
> "Thanks for the response and the review, I'm glad you like it. You've asked that I 'Please add a changelog'. I'm feeling unsure on what you're asking for. This is my first time with this process and I need some help. Could you please direct me to some docs or examples on how to do this? I've searched this term and found <link>, but I'm still unsure."

**Hedged suggestion from the code's author: "Could be author's bias, but … So I'd put the docs outside of the methods."** Treat it as a request [HtOS Responding to comments]:
> Makes sense, you know this code best. I'll move the docs above the methods and keep the inline comments to the two non-obvious branches. Pushing shortly.

**Disagreeing with a requested change** (consequences, not judgment) [HtOS Responding to comments]:
> If the builder creates the temp dir by default, two things follow: `tempfile` becomes a production dependency (fine by me, but it's a consequence), and every caller gets a directory even when it isn't needed. If you'd still prefer that default, I can open it as a second PR so we can compare the two side by side.

**Opportunity rejected ("we don't want this in core"):**
> Understood, thanks for explaining. Keeping core small makes sense. I'll publish this as a small plugin (`libfoo-styles`) and link it here for anyone who finds this thread. If it gets real adoption I may come back with numbers. Closing this PR. Thanks again for the quick review.

Then do it: library route [HtOS After your pull request], and leave a summary for future searchers.

## 4. Pinging a stale PR

**First nudge** (on the PR, after ~1 week on an active project, ~2–3 weeks on a small one; cadence is reviewer judgment) [HtOS After your pull request]:
> "I wanted to check if anyone has thoughts on this at a high level? I'm happy to revisit or revise my proposal."

**Second nudge, with value added** (rebase, new evidence; weeks later):
> Rebased on current main and re-ran the suite (green). Since opening, two more reports of this landed (#455, #461). Happy to split this into smaller PRs if that's easier to review.

**Governance question** (when the project is active but this area is silent) [HtOS After your pull request]:
> "Is there someone else who has authority to merge changes if <area owner> never responds?" / "How long is a reasonable amount of time to wait for a response in this area?"

**Don't:** ping daily, tag five maintainers, DM them, or post "any update??". "Do. Not. Harass. Maintainers." [HtOS After your pull request]

## 5. Writing a bug report: before and after

*Before (level 1–2 on the repro ladder; this one will go stale):*
> When my schema is generated in YAML, the library fails with an error.

*After (level 6)*: see `templates/issue.md`, filled in like this:
> **Schema export: `dump` raises `TypeError` for YAML when a column has a default of `[]`**
> Thanks for schema-tools; it saved us a migration framework.
> **What happened:** `SchemaTools.dump(format: :yaml)` raises `TypeError: can't convert Array into String` (trace below).
> **Expected:** YAML output with `default: []`, as the JSON format already produces.
> **Repro:** https://github.com/me/schema-tools-yaml-repro — `git clone … /tmp/r && cd /tmp/r && bundle && ruby repro.rb`
> **Env:** schema-tools 2.3.1 (also on main @ 9f1c2e), Ruby 3.3.0, Postgres 16.2, macOS 14.4; Gemfile.lock committed.
> **Notes:** works in 2.2.4, so it's a regression; bisected to #318. Related: #290 (same error for hashes).

## 6. Triaging and conflict as a helper

**Asking for a repro, gently but firm** (time asymmetry) [HtOS Reproducing bugs]:
> Thanks for the report. I tried your steps on 2.3.1 (my notes: `<commands>`) and couldn't trigger the error, so I'm probably missing something about your setup. Could you push a minimal app that shows it to a public repo? Rerunning it from a fresh clone in `/tmp` usually surfaces what's different. Once we can reproduce it, someone can work on a fix.

**Confirming a repro** [HtOS Reproducing bugs]:
> Reproduced on main @ 9f1c2e with the linked repo: 1) `git clone <url> && cd <dir>` 2) `bundle install` 3) `ruby repro.rb` → same `TypeError`. It also fails on 2.3.0; 2.2.4 works, so this looks like a regression.

**Reporter says "It is simple, you just […], and it works."** NVC reply (the book's wording) [HtOS Navigating conflict]:
> "I see you've classified this topic as being 'It is simple,' and 'You just…' I feel worried because I don't fully understand the problem and annoyed at having my attempts to understand it seemingly trivialized. I need issue reporters to help me understand the problem without being dismissive. Can you please help me understand how to move this issue forward without this extra commentary on how difficult or easy it is to understand?"

Shorter version for routine use: "I'd like to help, and I need a runnable example to do that. Could you share one?"

**Old stale issue** [HtOS Project research exercises]:
> "The last comment was in 2016. Can we close this issue?"

## 7. Saying no as a maintainer

**Closing a PR you won't merge** (the book's message) [HtOS Face your contribution fears]:
> "Thank you for your pull request. Unfortunately, I cannot merge this right now, and I'll be closing this PR. If you really need this feature, I suggest pulling out this functionality into your own library. If there's lots of interest in your library, then we can revisit this feature in the future. While I'm closing this pull request, I invite you to continue contributing to this project. Even though this code is not getting merged, you've learned a lot about the project internals, and the next contribution will be even easier. Thanks again, and have a great day!"

**Declining a feature request with a reason** (impact × maintenance) [HtOS Giving feedback on feature requests]:
> Thanks for writing this up so clearly. I agree the pain is real. I'm going to decline adding it to core, because it would add a new public option we'd have to keep stable, and the helper below covers the case in ~10 lines in your app: <snippet>. I've added that pattern to the guide (#502) so the next person finds it. If many users end up needing it, I'm open to revisiting. Closing for now. Thanks again.

**Asking a reporter for homework** [HtOS Navigating conflict]:
> "Could you share an example schema with this error (and perhaps the error itself)? Thanks!"

**Deferring honestly instead of ghosting:**
> Thanks! This touches the cache layer, so it needs a careful review. I'll get to it this weekend.

## 8. Launching a repo

**README skeleton** [SEG ch. 10; HtOS Understanding documentation; HtOS Documentation example prerequisites]:
```markdown
# <name>
<One sentence: what it does and for whom. One sentence: why it exists.>
Status: experimental. API may change before 1.0 (see Versioning).

## Install
<one command>

## Usage
<import line>
<the smallest real, runnable example of the main use case, with output>

## Configuration
| Env var / option | Default | Effect |

## Versioning and support
SemVer. We treat observable behavior changes as breaking. Supported runtimes: <…>.

## Contributing
See CONTRIBUTING.md. Bugs need a reproduction. Response target: within a week.

## License
Apache-2.0
```

**Announcement for a focused community** (participant first, tailored, problem-led) [WBD ch. 15]:
> We kept hitting <problem> when <context>, so I built <name>, a small <language> library that <does X>. It's MIT-licensed and early (0.3). I'd especially like feedback on <specific API question>. I'm the author, happy to answer questions here.

## 9. Licensing questions (reviewer judgment; see `references/maintaining-a-project.md` §2)

- *"I put it on GitHub, so people can use it, right?"* No. Without a license, default copyright applies and others can't legally reuse it. Add a LICENSE.
- *"Which license for a library I want companies to use?"* A permissive one (MIT, or Apache-2.0 for its explicit patent grant). (A)GPL limits adoption at many companies.
- *"Can I copy this GPL function into our closed-source service?"* Don't. Ask your legal team or OSPO. → **security-audit** for dependency license compliance.
- *"The project asks me to sign a CLA."* At work, check whether your employer has a corporate CLA and its approval process before signing personally.

## 10. Contributing from work

**Card on the team board** (the book's tactic) [HtOS Where contributions meet career]:
> Card: "Upstream fix for libfoo timeout bug (hit in PAY-1234)". Est. 0.5 d. Done = PR opened upstream + our local patch removed after release.

**Asking a manager** (aligned with what they're measured on):
> Our checkout service carries a local patch to libfoo for the timeout bug. Upstreaming it removes that maintenance and gives me cross-team review practice for my growth goals. I'd budget it inside PAY-1234, about half a day. Our OSS policy requires an OSPO form for contributions, so I'll file that first. OK?
