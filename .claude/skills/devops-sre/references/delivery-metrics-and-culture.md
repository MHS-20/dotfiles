# Delivery metrics and culture

The four DORA metrics and how to measure them, flow and batch size, using metrics without weaponizing them, change approval and compliance as a culture question, Westrum culture and blamelessness at the org level, team ownership (you build it, you run it), SRE engagement, deployment pain and burnout, and adopting DevOps incrementally. Pipeline mechanics of approval → `ci-cd-pipelines.md` §8. Coaching, team health and leading change → **tech-lead-coach** / **work-coach**. Team boundaries and Conway's law → **design-decisions** `team-and-architecture.md`.

Format: **Rule** → *Why* → [source]. Quotes are verbatim from the book.

Contents: 1. The four key metrics · 2. Measuring well · 3. Metrics misuse · 4. Batch size and flow · 5. Change approval and compliance · 6. Culture · 7. Team ownership and SRE engagement · 8. Sustainability · 9. Adopting incrementally · 10. Disagreements and Apply lines

## 1. The four key metrics

- **Deployment lead time** ("time it takes to go from code committed to code successfully running in production"), **deployment frequency** (a proxy for batch size), **time to restore service**, **change fail rate** (changes that "result in degraded service or subsequently require remediation"). Changes include infrastructure and config, not only releases. [Acc ch. 2; DOH ch. 1; FDSD Preface, ch. 10]
- **Speed and stability move together:** 2017 high vs low performers: "46 times more frequent code deployments 440 times faster lead time from commit to deploy 170 times faster mean time to recover from downtime 5 times lower change failure rate"; 2024 elite vs low: 182× deploys, 127× lead time, 8× lower CFR, 2,293× faster recovery. "they don’t have to trade speed for stability". [Acc ch. 1; FDSD Preface; DOH Intro]
- **Reference clusters (2017):** high = on demand (multiple deploys per day), lead time < 1 hour, restore < 1 hour, CFR 0–15%; low = weekly–monthly, 1 week–1 month, 1 day–1 week, 31–45%. [Acc ch. 2]
- **Which lever moves which metric:** "Deploy frequency is highly correlated with continuous delivery and the comprehensive use of version control. Lead time is highly correlated with version control and automated testing. MTTR is highly correlated with version control and monitoring." [Acc App. B]
- **Architecture is the biggest lever:** teams that test and deploy without depending on others were the largest contributor to continuous delivery (DORA 2017). Age and technology of the system don't predict performance; neither does who deploys or whether a CAB exists. [Acc ch. 1, 5; DOH ch. 5, 13]
- **Rework is a quality proxy:** high performers 49% new work / 21% unplanned and rework; low 38% / 27%. [Acc ch. 4]
- **Deploys per developer per day rise with team size for high performers** and fall for low performers. [Acc ch. 5; DOH Intro]
- **Note the construct:** "only lead time, release frequency, and time to restore together form a valid and reliable construct"; change fail rate correlates but sits apart. [Acc ch. 3]

## 2. Measuring well

- **Measure per team, from system data plus surveys.** Per-team deploy counts (a continuously deploying team of 4–10 makes "10 to 30 commits per day on average, leading to the same number of deployments"); surveys catch what systems can't (culture, artifacts outside VCS). Define terms: lead time vs cycle time differs across teams. [CDep ch. 2; Acc ch. 14]
- **Separate deployments from releases** when counting. [CDep ch. 2]
- **Continuous flow ratio** = production deploys / commits on all branches; aim near 1:1; drops reveal failed builds or hoarded commits. [CDep ch. 2]
- **Count operational incidents, not only release incidents:** CSG cut release incidents 90% (201 → 24) but those were only 2% of incidents — "great code quality and poor operations quality". [DOH ch. 12]
- **Measure the pipeline:** time to production, release success rate ("made available to customers with no severe defects or SLO violations"), build/deploy durations. AutoScout24 example: 1,000+ services, average deploy 6 min, build 15 min. [SRW ch. 16; CDep AutoScout24]
- **Value stream map with everyone who can change their step:** 5–15 process blocks with lead time, process time and %C/A; a future-state target 3–12 months out (e.g., "lead time from code check-in to production release is one week or less for 95% of changes"). [DOH ch. 1, 6]
- **Collect several metrics:** "all measures are proxies". Flow metrics (velocity, efficiency, time, load, distribution) and SPACE (metrics from at least three of satisfaction, performance, activity, communication, efficiency) beat any single count. [Acc ch. 13; DOH ch. 1, Afterword]
- **Capabilities, not maturity models:** maturity models declare "done" and measure "tooling install base" → vanity metrics. [Acc ch. 1]
- **Ask teams how deploys feel:** deployment pain predicts poor performance; "I don’t know . . . I’ve never thought about it!" is a warning too. [Acc ch. 9]
- **Measure business outcomes:** frame features as hypotheses with a measurable signal; Yahoo! Answers doubled revenue after moving from monthly to multiple deploys per week. Weigh downtime by business cost, not minutes. [DOH ch. 14, 17]

## 3. Metrics misuse

- **Never use the metrics as a control or league table:** "in pathological and bureaucratic organizational cultures, measurement is used as a form of control, and people hide information". [Acc ch. 2]
- **Goodhart:** "if there is a numeric measure, people will find a way to game it to bad effect". Don't tie incentives narrowly to launch or reliability numbers. [SRW ch. 1]
- **Bad productivity metrics:** lines of code (bloat), velocity (relative, gamed by inflated estimates), utilization — "as utilization approaches 100%, lead times approach infinity". Past ~80% busy, queue waits explode: seven handoffs at 90% busy turn a 30-minute task into 63 hours of waiting. [Acc ch. 2; DOH App. 4]
- **Optimize global goals, not local ones** (feature completion rates, find/fix ratios, Ops availability). [DOH ch. 2]
- **Expect more failures in absolute terms as you deploy more:** 30× deploy frequency at half the CFR still means more incidents; don't punish them. [DOH ch. 19]
- **Expect a J-curve during transformation:** medium performers spent 32% on unplanned work, more than low performers. [Acc App. B]

## 4. Batch size and flow

- **Small batches predict short lead times, and lead time predicts quality:** "one of the best predictors of short lead times is small batch sizes of work". [DOH Part I]
- **Cut the transaction cost of a change** (automated tests and deploys) so batches can shrink; manual multi-day regression passes push teams to cram releases. [CDep ch. 2]
- **The commit is the batch:** "the ideal number of commits flowing through the path to production is one". Smaller batches lower CFR even at the same defect rate because "good changes are not contaminated by bad ones". [CDep ch. 2]
- **Everything not in front of users is inventory**, including code behind an OFF flag. [CDep ch. 2]
- **Cut queue time, not just process time;** WIP is "one of the few leading indicators of lead time". Visualize the whole value stream; done means running in production. [DOH ch. 1–2]
- **Improve only at the constraint** — environments → deployment → testing → architecture, in that typical order. [DOH ch. 2]
- **Don't slow down to be safe:** fewer releases make each bigger and riskier; YouTube's 50-hour manual regression cycle burned out release experts. "faster is safer". [FDSD Preface; SEG ch. 24]
- **Thin vertical slices** measured in hours or days. [CDep ch. 6; Acc ch. 8]
- **Faster delivery also ships security fixes faster:** continuous-deployment teams at REA patched a critical framework vulnerability within a day; others took weeks. [CDep REA]

## 5. Change approval and compliance

- **External change approval hurts:** CABs are "negatively correlated with tempo and stability"; "It is, in fact, worse than having no change approval process at all." Peer review plus a deployment pipeline is the recommendation for code, infrastructure and database changes. [Acc ch. 2, 7] → `ci-cd-pipelines.md` §8
- **Don't respond to failures with more approvals:** "adding more inspection steps and approval processes actually increases the likelihood of future failures"; "the further the distance between the person doing the work ... and the person deciding to do the work ... the worse the outcome". [DOH ch. 3, 18]
- **Separation of duties via code review plus automated tests,** not Dev → Ops handoffs; PRs and Git history give auditors a four-eyes record. [DOH ch. 12, 23; GOK ch. 1; CDep N26]
- **Earn standard-change status with data:** "If we can show high change success rates and low MTTR, we can assert that we have a control environment that is eﬀectively preventing deployment errors". Motability got continuous deployment "recorded as a risk mitigation control". [DOH ch. 23; CDep Motability]
- **Telemetry is a control too:** the ATM backdoor slipped past change approval and was caught by unscheduled maintenance-mode events. [DOH ch. 23]
- **Co-design controls with auditors,** one control per sprint, evidence in telemetry auditors can query themselves. [DOH ch. 23]
- **Cut bureaucracy deliberately:** publish "how many meetings and work tickets are mandatory to perform a release" and shrink it; Target removed an approval process nobody could explain. [DOH ch. 18]
- **Low-trust controls erode teams:** Etsy's PCI zone with one manager approving every deploy produced "fear and reluctance around deployment and maintenance". [DOH ch. 23]

## 6. Culture

- **Generative (Westrum) culture predicts delivery and organizational performance:** messengers trained, responsibilities shared, bridging rewarded, failure leads to inquiry, novelty implemented. Measure with Likert items. [Acc ch. 3; DOH ch. 4]
- **Culture over tooling:** "A good culture can work around broken tooling, but the opposite rarely holds true."; "DevOps isn’t about automation, just as astronomy isn’t about telescopes." [SRW ch. 1; DOH Preface]
- **Blameless at the org level:** the engineer who took Netflix down twice in eighteen months wasn't fired; monitoring findings can fuel finger-pointing — handle them with care. [DOH ch. 19; LiA App. D] → `incident-response-and-postmortems.md` §6
- **Build a safety net, then judge teams on using it:** "Our focus should be on catching errors early and fixing them quickly rather than trying to achieve absolute developer perfection". [CDep ch. 4]
- **High trust:** with review, the right expert consulted and confidence it works — "don’t ask me—just make the change!" [DOH ch. 18]
- **Make swarming cheap:** Excella's Andon bot was rarely pulled until the trigger became "whenever they needed the opinion of the team"; cycle time fell. [DOH ch. 3]
- **"If you see something, say something":** the most sophisticated breaches were found by engineers noticing oddities. [SDO ch. 9]
- **Done means working in production;** "dev done" is an antipattern. [CDep ch. 3; DOH ch. 2]
- **Improvement as experiments with target conditions** ("reduce lead time by 10% within the next two weeks"). [DOH ch. 4] → **tech-lead-coach**

## 7. Team ownership and SRE engagement

- **Teams build and run what they ship;** no separate ops team with hand-offs; platform teams provide the substrate. Merged build/run teams at CSG improved both speed and stability. [TT ch. 5; DOH ch. 7, 12; CDep ch. 4]
- **Embed QA, ops and security skills or provide them as self-service platforms** — a separate gatekeeping QA team at OTTO caused "immense" friction; embedding it let deploys grow to ~100 a day. [DOH ch. 7; CDep OTTO]
- **Convert gatekeeping infrastructure, DBA and tooling teams into platform or enabling teams.** [TT ch. 5] → `platform-and-cluster-operations.md` §1
- **SRE is DevOps made concrete:** "class SRE implements interface DevOps". [SRW ch. 1]
- **Shared goals:** SRE promises "We will support you in releasing as quickly as is safe"; developers commit time to reliability work and early design involvement. [SRW ch. 18]
- **SRE gets the power to say no:** engineers may change code and config, postmortems are blameless, and support can be withdrawn from "irredeemably operationally difficult" products — not in a 20-person single-product startup. [SRW ch. 1]
- **Earn SRE support:** developers self-manage a service for months; a readiness review gates handoff; teams that engaged SRE early pass fastest. [DOH ch. 16; SRE ch. 32] → `checklists/production-readiness.md`
- **Staffing ratios vary:** SRE:dev "around 1:5" for low-level infra to "around 1:50" for apps on standard frameworks. [SRW ch. 20]
- **Team maturity signals:** SLOs with an exercised policy, sustainable compensated on-call, bounded toil, postmortem culture, regular drills, devs in the rotation, quarterly stakeholder reports. [SRW ch. 20]
- **Pay the platform tax centrally** (broker, pipelines, monitoring, logging), not per team. [BEDM ch. 2]

## 8. Sustainability

- **Deployment pain and burnout are system problems:** fix the environment, not the person; Bing's work/life satisfaction rose from 38% to 75% after CD practices. [Acc ch. 9]
- **Deploys outside business hours signal architecture problems:** "if deployments have to be performed outside of normal business hours, that’s a sign of architectural problems". [Acc ch. 9]
- **Core hours:** no one changes production alone early or late; a problem may page whoever is on call. [CDep ch. 5]
- **Juniors can ship safely early** when the change process is automated (N26: week 2–3). [CDep N26]
- **Reserve improvement time** (≥ 20%). [DOH ch. 6] → `toil-and-automation.md` §2

## 9. Adopting incrementally

- **Fit practices to your stage:** a three-person startup with twelve microservices and Kubernetes is "paying a massive cost to solve problems they don’t have"; "always aim for the minimum effective dose of DevOps". [FDSD ch. 1]
- **Each step valuable on its own:** "every step brings its own value—even if the later steps never happen". The author saw dozens of mandated six-month migrations fail. [FDSD ch. 1]
- **Start with one or two teams, not the whole org;** fix the way of working before adding people. [Acc foreword; DOH ch. 5]
- **Legacy is no excuse:** COBOL, SAP and COTS teams have built CI/CD (American Airlines, CSG); systems of record set the pace, so make them safe to change. [DOH Preface, ch. 5]
- **Lift-and-shift alone buys nothing operationally;** adopt cloud operating practices. [CAAP ch. 9]
- **Build trust before removing gates:** grow CD maturity until manual testing feels redundant; "If we wait for our safety nets to be absolutely perfect, we might never end up taking the leap." [CDep ch. 4]
- **Know what firefighting already costs** before saying CI is unaffordable. [SEG ch. 23]

## 10. Disagreements and Apply lines

| Debate | Positions | Apply |
|---|---|---|
| Is CFR part of performance? | Acc ch. 3: outside the construct; DORA/FDSD: one of four | Track all four; read CFR next to restore time. |
| Activity metrics | DORA four vs Flow Framework vs SPACE | DORA four for delivery; add satisfaction and flow when judging productivity; never rank individuals. |
| Approval for high-risk changes | Acc: "not correlated"; DOH: extra review for named categories | Peer expert review for named high-risk categories; no external board. |
| Withdrawal of SRE support | SRW: SRE may hand back a service; startups can't | Use it where SRE is a separate team; in small orgs, raise reliability work in planning instead. |
| MTTR vs MTBF | OTTO/DOH: optimize recovery; SRE: both via error budgets | Invest first in detection and rollback; then in prevention where incidents repeat. |
| Release trains vs continuous deployment | SEG: trains for big binaries; CDep: per-commit | Trains for large or mobile releases; per-commit deploys for services with fast rollback. |
| Ordering of CI → delivery → deployment | LTDD reverses it; BM/DOH: delivery before deployment | Continuous delivery is a prerequisite of continuous deployment (LTDD's ordering is a source error). |
