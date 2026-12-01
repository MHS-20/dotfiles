# Sources

Every sourced rule traces to an extract in `~/Documents/TechBooks/_extracts/` (verbatim phrases and exact pages live there). Skill files carry book + chapter tags only. *How to Open Source* has no chapter numbers, so its tags name the chapter title (e.g. `[HtOS Reproducing bugs]`).

| Tag | Book | Extract file | Read | Skipped (owner / reason) | Used in |
|---|---|---|---|---|---|
| HtOS | Schneeman, *How to Open Source* (2022), `Mixed/` | `how-to-open-source.md`; PDF = printed + 4 | **Everything, read by the main session:** Intro (why contribute; why projects need contributors); Start (Getting unstuck; Face your contribution fears; See yourself as a contributor; COIL); Work: Building project context (etiquette/norms/governance; prioritizing opportunities; research exercises; cheatsheet); Issues (reading/categorizing; reproducing; debugging; feature-request feedback; NVC; cheatsheet); Writing documentation (all 9 chapters + cheatsheet); Making pull requests (what a PR is; how to make one; what makes a good one; automated checks; after the PR; responding to comments; cheatsheet); Sustain (defining goals; contribution practice; where contributions meet career); Epilogue; Definitions | Bio/CodeTriage history (no rules); Git tutorial pp. 214–239 (mechanics only; kept the commit/branch conventions); Acknowledgements. Doc-comment writing rules → code-quality `comments-and-docs.md` (linked); hang-debugging trick (Ruby-specific) → work-coach `debugging-process.md` scope | all files |
| SEG | Winters et al., *Software Engineering at Google* | `se-at-google.md`; PDF = printed + 28 | ch. 10 Documentation (all), ch. 15 Deprecation (all), ch. 21 Dependency Management (all); ch. 3 reused from the work-coach extract (Chesterton's fence, post answers back) | ch. 10 comment-format rules → code-quality; ch. 15 org-wide deprecation programs/LSC staffing → refactoring `large-scale.md`, tech-lead-coach; ch. 21 import vetting/CVE upgrades → security-audit; ch. 9 code review → code-review; ch. 1 not re-read (Hyrum's Law quoted in ch. 15/21) | choosing, first-contribution, communication, maintaining, launch checklist |
| SSSE | Doglio, *Skills of a Successful Software Engineer* (2022) | `skills-of-a-successful-swe.md`; PDF = printed + 18 | ch. 5 §5.2.3 re-read in full (PDF pp. 112–115) because the earlier extract was one line; §5.2.2 balance notes and §5.3 gatekeeping from the existing extract | rest of the book owned by work-coach and code skills | choosing, first-contribution, communication, building-reputation, before-opening-a-pr |
| OYTC | Jones, *Own Your Tech Career* | `own-your-tech-career.md` (subagent-read for work-coach; verified then) | ch. 4 (tech community, contributing, filing issues) and ch. 3 (never "You can Google that"), from the existing extract; not re-read (extract complete for those pages) | rest owned by work-coach | first-contribution, issues-and-prs, communication, building-reputation |
| WBD | Sarna & Dunlop, *Writing for Developers: Blogs that Get Read* | `writing-blogs-for-developers.md` (subagent-read for work-coach; verified then) | ch. 15 Getting attention (community before promotion, staged announcements, self-promo cap, company protocol, responding as author), from the existing extract; not re-read | other chapters owned by work-coach | building-reputation, new-repo-launch, examples §8 |
| LGTM | Braganza, *Looks Good to Me* | `looks-good-to-me.md` | Full-text search of the PDF (558 pp.) for open-source/maintainer/contributor passages, hits read in context: ch. 7 §7.1.2 (mean review on a public OSS PR); ch. 1 §1.3.1 (review in OSS reduces security bugs: background only) | All review mechanics (authoring, receiving feedback, writing comments, team process) owned by code-review and linked, not copied. Other hits were tool names or TWA "maintainers" (team role) | choosing, communication, maintaining |

## Reviewer judgment (not from the books)

Marked inline as "reviewer judgment". Check against the project's and employer's policies:
- Licensing basics (no license = no reuse; permissive vs copyleft; Apache-2.0 patent grant; SPDX; DCO vs CLA): `maintaining-a-project.md` §2, `new-repo-launch.md`, examples §9. None of the sources cover licenses; SEG ch. 21 only notes that a project has rights to, not ownership of, outside contributions.
- Employer IP terms and corporate CLAs before contributing (HtOS mentions only OSPOs and regulated industries).
- Thresholds: issue-first above ~50–100 lines or for any new behavior; claimant stale after ~2 weeks; nudge cadence ~1 week (active) / 2–3 weeks (small); 30-minute timebox before abandoning a labelled issue; 24–48 h author availability after an announcement.
- Security reports go through SECURITY.md or a private channel, never a public issue (→ security-audit).
- Announcing your own library only where it answers the issue, with disclosure.
- Posting an away/archived status to avoid looking like ghosting.

## Owned elsewhere (linked, not duplicated)

- Review comment mechanics, PR description depth, author checklist → code-review `references/receiving-feedback.md`, `references/pr-authoring.md`, `references/writing-comments.md`, `checklists/author-before-requesting.md`, `templates/pr-description.md`.
- Whether to do OSS/side projects/blogging, visibility and brag doc, workplace writing → work-coach `references/learning-and-growth.md` §6, `visibility-and-brag-doc.md`, `writing-and-communication.md`.
- Doc-comment rules → code-quality `references/comments-and-docs.md`. Tests → testing. Refactoring mechanics and org-scale migrations → refactoring.
- Dependency vetting, supply chain, license compliance of dependencies, vulnerability disclosure, CI secrets → security-audit `references/supply-chain-and-dependencies.md` (§2 vetting and licenses, §4 CVE triage, §7 CI secrets and fork PRs).
- CI/CD and release pipeline setup → devops-sre `references/ci-cd-pipelines.md` (built 2026-12-03; noted and skipped here).

## Not used / limits
- No subagents were used. Every source above was read by the main session, or reused from an extract the main session verified during the work-coach pass (OYTC, WBD).
