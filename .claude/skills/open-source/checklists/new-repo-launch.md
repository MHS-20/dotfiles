# New repo launch

Run before you announce a repo publicly or invite contributors.

**Should this be released?**
- [ ] There's a plan and a mandate to support it, or the README states plainly that it's experimental or unsupported. [SEG ch. 21, 15]
- [ ] At work: OSPO or manager approval to publish, IP cleared, no secrets or internal names in the git history. [HtOS Where contributions meet career; reviewer judgment] Secret scanning → **security-audit**.
- [ ] No internal fork that outside patches can't reach, or a plan for syncing. [SEG ch. 21]

**Legal**
- [ ] `LICENSE` file with a standard license, and its SPDX id in the package metadata (no license = nobody may reuse it). [reviewer judgment; see `references/maintaining-a-project.md` §2]
- [ ] DCO or CLA decided and documented in CONTRIBUTING. [reviewer judgment]
- [ ] Licenses of vendored or bundled dependencies respected. → **security-audit**

**User docs** [SEG ch. 10; HtOS Understanding documentation; HtOS Documentation example prerequisites; HtOS Documenting inputs]
- [ ] README first paragraph: what it is, who it's for, why it exists.
- [ ] Install line, import/require line, and one runnable, copy-pasteable example of the main use case.
- [ ] Status and compatibility promise: experimental / stable; what SemVer means here; supported runtime versions. [SEG ch. 21]
- [ ] Config and environment variables in one table.
- [ ] `<placeholders>` for values the reader must replace, especially in destructive commands.
- [ ] Links to guides per persona if the README would scroll for screens. The README stays a traffic cop.

**Contributor docs** [HtOS Project etiquette; HtOS After your pull request]
- [ ] CONTRIBUTING: how to run the tests, issue-first policy and for what changes, CHANGELOG format, style rules, where discussion happens.
- [ ] Issue templates (bug: expected vs actual, versions, repro required; feature: problem, impact, workaround). See `templates/issue.md`.
- [ ] PR template. See `templates/pr-description.md`.
- [ ] CODE_OF_CONDUCT with an enforcement contact. [HtOS See yourself as a contributor]
- [ ] SECURITY.md with a private reporting channel. [reviewer judgment → **security-audit**]
- [ ] Who can merge, and the expected response time ("we aim to reply within a week"). [HtOS After your pull request]
- [ ] CHANGELOG with an Unreleased section.

**Automation** (setup → **devops-sre** `references/ci-cd-pipelines.md`)
- [ ] CI runs the tests and linters on fork PRs without secrets. [HtOS Automated PR checks]
- [ ] The style rules you'd otherwise repeat in reviews are enforced by tools. [HtOS Prioritizing contribution opportunities]

**Issues ready for newcomers**
- [ ] 2–3 issues labelled for newcomers that you'll actually coach, each with pointers to the files and the test to copy. [HtOS Getting unstuck]

**Announce** [WBD ch. 15]
- [ ] Company protocol checked for public posts.
- [ ] Already a participant in the communities you'll post to, not an account that only drops its own links.
- [ ] Staged rollout: your own accounts → 1–3 focused communities, each with a tailored message on the problem it solves → aggregators last. Fix issues found at each stage before the next.
- [ ] Ready to answer as the author for the first 24–48 h: thank people, stick to facts, walk away from jerks. (Response window is reviewer judgment.)
- [ ] Nobody asked to upvote. No vote gaming.
