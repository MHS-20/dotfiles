# Building reputation and a contribution practice

Whether to do OSS at all versus other growth work, side projects, blogging and visibility at work → **work-coach** `references/learning-and-growth.md` §6, `references/visibility-and-brag-doc.md`, `references/writing-and-communication.md` §9. This file keeps the OSS-specific parts.

Contents: 1 Know why · 2 Goals that survive real life · 3 A contribution practice · 4 From contributor to maintainer · 5 Company time, employer policy, CLAs (disagreement) · 6 Visibility and self-promotion (disagreement)

## 1. Know why

- **Name your motivation before starting, and mix intrinsic with extrinsic.** *Why:* extrinsic motivators (brand, a job) are easier to see, but "intrinsic motivators are much more potent in creating long-lasting habits". People who contribute because they "should" quit when it gets hard. [HtOS Why do developers want to contribute to open source?]
- **Treat career payoff as real but fuzzy.** "It may help you during an interview to land a job, or it may not". The bigger payoff is skill: huge codebases, async collaboration, being reviewed by strangers. "You certainly don't need to contribute to open source to develop and polish the same skills." [HtOS Why do developers want to contribute?; SSSE ch. 5]
- **Don't make stars and followers the goal.** "star count on projects and follower counts on social media don't bring long-lasting joy or motivation." [HtOS Why do developers want to contribute?]

## 2. Goals that survive real life (SMART)

[HtOS Defining contribution goals]
- **Specific:** name 2–5 projects (see `choosing-a-project.md`) and the action ("read one Rails issue a day").
- **Measurable: track the action funnel,** not outcomes you don't control: issues opened → read → commented on → closed after your comment; PRs opened → merged. Don't juice it: "first"/"+1" comments "do not move the conversation forward".
- **Achievable:** start with reading. If every goal feels out of reach, "slice your goal thinner".
- **Relevant:** does it serve your longer-term goals (stack, domain, communication)? Is it the right time financially? (The author could afford unpaid time; with money tight, contract work would have been the better use.)
- **Time-bound:** e.g. "impact on Rails within 3–6 months at 5–10 minutes a day".

## 3. A contribution practice

- **Rely on systems, not willpower: a recurring calendar block at a time incidents don't eat.** *Why:* lunch-hour blocks lost to work fires; first-thing-Thursday blocks survived 40 weeks. [HtOS Building a contribution practice]
- **Pick a format that fits your life:** 1 h a week; a half-day Friday split into "one issue + one backlog task + exploration"; 30-minute evening sessions with a timer; a weekend nap-time hour. [HtOS Building a contribution practice]
- **Prefer short, regular sessions over binges.** "Thirty minutes a day, every day" beats burning a Sunday. Cap the weekly time so it doesn't eat the rest of your life. [SSSE ch. 5; HtOS Building a contribution practice]
- **Move a missed block, don't delete it.** Repeated misses for the same reason are a systemic problem: redesign the plan. Review it after week 1, month 1, then quarterly. [HtOS Building a contribution practice]
- **Keep 2+ contributions in flight** and a TODO/backlog file, so one silent maintainer never stops you. [HtOS After your pull request]

## 4. From contributor to maintainer

- **Commit access comes from sustained, unglamorous help:** triage, reproductions, reviews, docs. One issue a day got the author Rails commit access. A marathon response to every Rails issue earned another contributor accolades and commit access too. [HtOS Why does this book exist?]
- **Stick around and pay attention.** Maintainers are "someone who cared enough to contribute to a project actively", built from "helping, interacting, filing bug reports, engaging with issues, and reading pull request discussions." [HtOS Why do projects need contributors?]
- **Review others' PRs for the project's implicit rules** (catch the ✂ blank lines before the maintainer does). It builds trust and saves maintainer time. [HtOS Project etiquette]
- **Most contributors stop after one commit.** "Getting started is hard. Know what's harder? Not stopping." Consistency is the differentiator. [HtOS Sustain]

## 5. Company time, employer policy, CLAs (disagreement)

| Position | Source |
|---|---|
| Unfunded nights and weekends: no permission needed, but "hard to sustain", ends in burnout, and is not open to caregivers | [HtOS Where contributions meet career] |
| Under the radar on company time: "perfectly valid to contribute ... occasionally during work without explicit permission", but invisible: "What can't be seen can't be praised or promoted", feast-or-famine, awkward questions later | [HtOS Where contributions meet career] |
| Officially blessed: visibility, consistency, support (a teammate covers an interruption while you land a PR). The goal to work toward | [HtOS Where contributions meet career] |
| Regulated industries (finance, healthcare) may require extra checks; "Consult with your Open Source Program Offices (OSPO)" | [HtOS Where contributions meet career] |
| Keep a balance; don't neglect the rest of life | [SSSE ch. 5] |
| Check company protocol before public engagement | [WBD ch. 15] |

**Apply** (high-bar company; the IP and CLA points are reviewer judgment):
- **Before your first code contribution, read your employer's open-source policy and employment IP terms, even for weekend work.** Many big-tech agreements assign IP for work related to the business or done on company equipment, and many require approval (often lightweight, via an OSPO form) to contribute or to publish a new repo. Occasional under-the-radar work is fine for a typo; don't do it for code.
- **If the project needs a CLA, check whether your employer signs a corporate CLA** and whether you contribute under the company account or identity. A DCO sign-off still certifies you have the right to submit.
- **Get to "blessed" one card at a time:** when work hits an upstream bug, add "file upstream issue" or "upstream the fix" as cards on the team board inside that feature's work. "Instead of asking for permission ... I budget it into the regular work of the overall feature". The author's note: "not general advice ... Proceed with caution." [HtOS Where contributions meet career]
- **Align with what the company and your manager want:** dependencies the business relies on (GitHub upstreamed multi-DB support to Rails instead of keeping a custom fork), leveling criteria (pairing on OSS as mentoring evidence), how your manager is evaluated. Put OSS goals in the planning tool. [HtOS Where contributions meet career]
- **Don't sneak big work.** Large features done under the radar stall at the first crunch and leave a maintainer hanging mid-review. [HtOS Where contributions meet career]

## 6. Visibility and self-promotion (disagreement)

| Position | Source |
|---|---|
| Career benefit is real but indirect; intangible skills matter more | [HtOS Why do developers want to contribute?] |
| "Be a community member before you're a promoter"; self-promotion "should be less than a quarter of one's stories and comments"; no spray-and-pray; never game votes | [WBD ch. 15] |
| Contribute, don't only consume; contributions "simply have to be valuable to someone" | [OYTC ch. 4] |
| Make OSS work visible at work to get credit for it | [HtOS Where contributions meet career] |

**Apply:**
- **At work:** log OSS outcomes in your brag doc with impact ("upstream fix removed our patch; prevents prod DB drops for all Rails users"). Share them in team channels. → work-coach `references/visibility-and-brag-doc.md`.
- **In public, about your own project:** participate in the community first. Announce in stages (your own accounts → the specific communities it helps, with a tailored message → aggregators last), answer as the author, and keep your own links under ~25% of your posting. [WBD ch. 15] Launch steps: `checklists/new-repo-launch.md`.
- **Never use a project's issue tracker or someone else's PR to promote your own library.** Mention it only when it directly answers the issue, and disclose that you wrote it. (Reviewer judgment, consistent with [WBD ch. 15].)
- **Save "this helped me" messages** for motivation and review evidence. [WBD ch. 15]
