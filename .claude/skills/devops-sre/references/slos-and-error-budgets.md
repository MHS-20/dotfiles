# SLOs and error budgets

Choosing SLIs, setting SLO targets and windows, writing the error budget policy, SLAs, dependencies, and using SLOs to decide what to work on. Burn-rate alerting lives in `alerting-and-on-call.md` §3. Percentile theory (tails, coordinated omission) is owned by **performance** `references/measuring-and-percentiles.md`.

Format: **Rule** → *Why* → [source]. Quotes are verbatim from the book; unquoted text is paraphrase.

Contents: 1. Vocabulary · 2. Choosing SLIs · 3. Measuring SLIs · 4. Choosing targets · 5. Windows and reporting · 6. The error budget policy · 7. Using the budget to decide · 8. Dependencies, platforms, SLAs · 9. Special systems (pipelines, storage, low traffic) · 10. Adoption · 11. Disagreements and Apply lines

## 1. Vocabulary

- **Keep SLI, SLO and SLA distinct.** SLI = a quantitative measure of service level; SLO = a target for an SLI; SLA = a contract with consequences. Test: "what happens if the SLOs aren’t met?" — no explicit consequence means it's an SLO. *Why:* "Most people really mean SLO when they say “SLA.”" and an "SLA violation" talk hides that nobody agreed on a consequence. [SRE ch. 4; BM ch. 10]
- **Express every SLI as good events / total events (0–100%); error budget = 100% − SLO.** *Why:* one shape lets tooling expect numerator, denominator, threshold. Example: 99.9% over four weeks, 3,000,000 requests → 3,000 bad allowed; a 1,500-error outage costs 50% of the budget. [SRW ch. 2]
- **Prefer request-based availability (yield) over time-based uptime** for distributed services; time-based works for single boxes and is what users of downtime tables picture. *Why:* a globally distributed service is rarely fully up or fully down; 99.99% on 2.5M requests/day allows 250 errors that day. [SRE ch. 3, App. A]

## 2. Choosing SLIs

- **Start from what users care about, not from what's easy to measure; work backward from objectives to indicators.** *Why:* "if you simply start with what’s easy to measure, you’ll end up with less useful SLOs." [SRE ch. 4; SRW ch. 2]
- **Use five or fewer SLI types per service; a handful of representative indicators.** *Why:* too many dilute attention; too few leave behavior unexamined. [SRE ch. 4; SRW ch. 2]
- **Pick SLIs by component type:** request-driven → availability, latency, quality (share served undegraded); pipelines → freshness, correctness, coverage, end-to-end latency; storage → durability, latency, availability; everything → correctness. [SRE ch. 4; SRW ch. 2]
- **Write SLOs around critical user journeys** (search, add to cart, purchase), joining log events or client instrumentation. *Why:* journeys raise recall without hurting precision. [SRW ch. 2; CDep AutoScout24]
- **Latency SLIs are percentiles or *share faster than X*, never means; use multi-grade thresholds for the tail** (e.g., 90% < 100 ms and 99% < 400 ms). *Why:* a mean hides a slow 5–9% (EG's example: averages improve while 9% of ops become extremely slow); "people typically prefer a slightly slower system to one with high variance". [SRE ch. 4; SRW ch. 2–3; EG ch. 6]
- **Bucket SLIs by labels when users differ** (premium 99.99% vs free 99.9%; interactive *90% in 100 ms* vs CSV download *90% start within 5 s*). [SRW ch. 2, ch. 5]
- **Standardize error signaling: a 2xx must not carry an error in the body; service faults are 5xx, client faults 4xx; the SLO counts 5xx.** Decide explicitly how 4xx count (a broken authz service can turn into 403s). *Why:* inconsistent codes make every SLI a custom script with false positives. [SRW ch. 3–4; DDS ch. 2]
- **Don't set SLOs on utilization; do monitor it.** *Why:* users don't care about CPU while their requests are served. [SRW ch. 3]

## 3. Measuring SLIs

- **Separate the SLI specification (what users experience) from its implementation (where measured) and compare implementations on quality, coverage and cost:** server logs miss requests that never arrive; LB metrics are closer to users; synthetic probers catch total failures but miss subsets; client instrumentation is most accurate and most expensive. [SRW ch. 2; SRE ch. 4]
- **First SLI = least engineering work** (logs you already have), then move closer to the user. *Why:* weeks of probe work delays every other benefit. [SRW ch. 2]
- **Measure client-side when server metrics can't see the pain.** *Why:* Gmail client-side measurement lowered assessed availability and drove fixes from ~99.0% to over 99.9%. [SRE ch. 4, App. B]
- **Measure from outside, from several regions, with a confirming second probe.** *Why:* in-house tooling can die in the same outage; Evernote marks "Unconfirmed Down" and re-checks from another geography before counting it. [SRW ch. 3; FDSD ch. 10]
- **Decide "user-impacting error" once, at request time, in a shared library that writes the log and the metric.** *Why:* per-service log scripts diverged and produced false positives. [SRW ch. 4]
- **Retain months of SLI data as monotonically increasing counters.** *Why:* burn-rate and 30-day compliance need long windows; gauges miss events between scrapes. [SRW ch. 4; SRE ch. 10]
- **Treat SLI pipelines and alert channels as attack surface.** *Why:* forged measurements can fake a violation and induce mistakes under stress; paging tools can leak data. [HK ch. 10]

## 4. Choosing targets

- **Never target 100%.** *Why:* each nine costs exponentially more (one step "may cost 100x more than the previous increment"); users behind a 99% phone or ISP can't see beyond it; "An SLO of 100% means you only have time to be reactive." Exceptions are safety-critical systems (pacemakers, anti-lock brakes). [SRE ch. 1, 3; SRW ch. 2; FDSD ch. 10]
- **The target is a product decision with an owner who can trade velocity for reliability** (product owner/PM in larger orgs, CTO in small ones). Ask: user expectations, revenue link, paid vs free, competitors, consumer vs enterprise. [SRE ch. 3; SRW ch. 2]
- **Do the cost math for one more nine.** 99.9 → 99.99% on $1M revenue is worth $900; spend more than that and you lose money. [SRE ch. 3]
- **Offer a small menu of levels.** e.g., 99.5% internal/MVP · 99.9% most non-revenue systems · 99.95% revenue paths · 99.99% shared infrastructure. Over four or five nines is unrealistic for most services. [SRW ch. 3; FDSD ch. 10]
- **Know the downtime per window** (30-day month): 99% ≈ 7.2 h · 99.9% ≈ 43.2 min · 99.95% ≈ 21.6 min · 99.99% ≈ 4.32 min · 99.999% ≈ 25.9 s. 99.99% ≈ 12.96 min/quarter. [SRE App. A; FDSD ch. 10]
- **Start loose and tighten; current performance is an acceptable first guess if you iterate** (round down: two significant figures of availability, latency to the next ~50 ms). *Why:* a too-strict SLO must be relaxed publicly; a loose one can tighten quietly. See Apply in §11. [SRE ch. 4; SRW ch. 2]
- **Keep an internal SLO tighter than the external promise/SLA.** *Why:* room to fix chronic problems before customers notice. [SRE ch. 3–4]
- **Don't overachieve by much.** *Why:* users build on what you deliver, not what you promise (Chubby's planned outages flushed out hidden hard dependencies). Remedies: planned outages, throttling, not being faster under light load. [SRE ch. 4]
- **Get three-party agreement:** PM says it's good enough, devs agree to act when the budget is gone, operators say it's defensible "without Herculean effort, excessive toil, and burnout". If any party disagrees, the SLO isn't fit yet. [SRW ch. 2]
- **Validate against user happiness** (support tickets, forums, surveys) and investigate outliers (many tickets with no budget burn = SLI blind spot). Add an aspirational SLO that is tracked but triggers no policy when you're unsure. [SRW ch. 2]
- **Set cross-functional requirements per service, not one number for everything** (payments durable; recommendations may be down 10 min; no autoscaling for a twice-a-month report). [BM ch. 9, 12]

## 5. Windows and reporting

- **Default window: four-week rolling (whole weeks), with weekly summaries and quarterly reports.** *Why:* rolling matches user experience; whole weeks keep the weekend count constant; calendar windows align with planning but hide mid-period budget state. Mature services above 99.99% may use a quarter. [SRW ch. 2; SRE App. B]
- **Rank incidents by budget consumed** ("this outage consumed 30% of my quarterly error budget") and show SLI trend and burn dashboards; include live SLO status in the weekly ops review. [SRW ch. 2; SRE App. F]
- **Write an SLO document** with owners, approvers, review date, service overview, SLI implementations, budget math, caveats and whether numbers are experimental. Review monthly at first, then quarterly to yearly. → `templates/slo-document.md` [SRW ch. 2, App. A]

## 6. The error budget policy

- **Write the policy before you need it and get PM, dev and SRE sign-off.** *Why:* without approval "SLO compliance will simply be another KPI"; and "the decision to stop releases ... might not be embraced ... unless mandated by their management". [SRW ch. 2; SRE ch. 1]
- **Default action when the four-week budget is spent: halt changes except P0 bug fixes and security fixes until back within SLO.** Softer alternatives: slow releases, reliability bugs first, roll back when nearly spent. [SRW App. B; SRE ch. 3, App. B]
- **Force learning from big burns:** an incident using > 20% of four-week budget requires a postmortem with at least one P0 action item; one class of outage > 20% of a quarter's budget gets a P0 item in quarterly planning. [SRW App. B]
- **State who decides and how to escalate disagreement** (e.g., to the CTO), and which burns don't freeze the team: company-wide network outages, another team's frozen dependency, out-of-scope traffic (load tests, pen tests), miscategorized errors with no user impact. [SRW ch. 2, App. B]
- **Escalate proportionally when ground rules slip:** named engineers drop low-priority work → reliability hackathon → feature freeze → all hands. With budget left, spend it on velocity. [SRW ch. 18]
- **Exit an "emergency" only on explicit criteria:** back within SLO and changes made that reduce the chance of the next miss. [SRW ch. 2]
- **Template:** `templates/error-budget-policy.md`.

## 7. Using the budget to decide

- **Prioritize reliability work by expected budget cost.** *Why:* bad API pushes (2–3/year at 13% each) cost twice what a once-in-5-years DB failure (65%) costs, so fix the release process first. [SRW ch. 2]
- **Use the decision matrix (SLO met?, toil, customer satisfaction):** met/low toil/high satisfaction → release faster or relax process; met + low satisfaction → tighten SLO; missed + high satisfaction → loosen SLO; missed + low toil + low satisfaction → raise alert sensitivity; missed + high toil → offload toil and fix the product or automated mitigation. [SRW ch. 2]
- **Use SLO math to settle release arguments** ("I'm pushing back because the error budget we set for releases is exhausted", not "the tests are bad"). Evernote cut release windows from five to two by quantifying impact. [SRE ch. 30; SRW ch. 3]
- **If an SLO never wins a priority argument, delete it.** [SRE ch. 4]
- **Error budgets fund risk-taking**, e.g., trying a new language or a riskier launch while budget remains. [BM ch. 10; SRE ch. 3]
- **Gate releases on budget automatically** (Adidas replaced three-VP approvals with a go/no-go dashboard checking budget and event calendar). [DOH ch. 18]
- **Pause changes when change rate outruns confidence.** *Why:* "If you make too many changes too quickly, the predicted reliability approaches the acceptability limit." [SRE ch. 17]

## 8. Dependencies, platforms and SLAs

- **Each critical dependency multiplies unavailability.** "A four 9s service that adds nine critical four 9s dependencies is now a three 9s service." A critical dependency's SLO must be ≥ the dependent journey's SLO, or engineer around it (cache, store-and-forward, degrade). [SRW ch. 2, ch. 6]
- **Don't "math your way out" with independence assumptions** (two 99.9% zones ≠ 99.9999%). *Why:* shared fate, common dependencies and global control planes. [SRW ch. 2]
- **Every internal service publishes availability and latency SLOs for its API** so callers can check they fit. [SRW ch. 3; DOH ch. 13]
- **Platforms: reliability is a partnership.** A customer at 99% on your 99.999% sees ~98.999%. Speak SLOs with key customers, audit their alerts (up to half may not affect their SLOs), measure 1–2 months and renegotiate. "in the absence of a stated SLO, your customer will inevitably invent one". [SRW ch. 19]
- **Share SLOs and live SLI dashboards with your cloud provider.** *Why:* the provider's global green dashboard can hide a regional 5% hit to your SLO. [SRW ch. 3]
- **If you need more than a dependency's SLA promises, replicate (multi-region) or loosen your own promise.** [SRW ch. 13]
- **SLAs belong to business and legal; engineers supply SLIs that measure them objectively and the likelihood of meeting them. Be conservative: SLAs are hard to change once broad.** [SRE ch. 4]
- **Offer explicit service tiers on shared infrastructure** (low-latency vs throughput clusters at 10–50% of the cost). *Why:* making every client ultra-reliable is unaffordable; tiers expose cost. [SRE ch. 3]

## 9. Special systems

- **Pipelines:** freshness ("X% of data processed in Y"), correctness via golden data, coverage; measure end to end, not per stage; prefer stale over incorrect ("Stale data is almost always better than incorrect data"). [SRW ch. 13]
- **Data availability:** set a "too long" threshold for users not seeing their data (24 h is a starting point for productivity apps). → `backups-and-disaster-recovery.md` [SRE ch. 26]
- **Low traffic:** one failure can be a 1,000× burn. Use synthetic traffic, combine services, make clients retry with backoff, or lengthen the window / lower the target. [SRW ch. 5]
- **Extreme targets need design, not alerting:** at 99.999% a full outage burns the monthly budget in 26 s; only small blast radius (1% rollouts) defends it. At 90%, a 1-hour full outage spends only 1.4%, so standard pages never fire — tune. [SRW ch. 5]

## 10. Adoption

- **An SLO is the first lever for a team stuck in reactive ops.** "An SLO is probably the single most important lever for moving a team from reactive ops work to a healthy, long-term SRE focus." [SRE ch. 30]
- **Minimum viable SRE without SREs:** accept that 100% is wrong, pick a user-centric SLO, agree a budget policy with leadership, measure. "an implicit 100% SLO means a team can only ever be reactive." [SRW ch. 20]
- **Define SLOs before general availability**; a production readiness review checks dashboards cover SLO metrics. [SRW ch. 18; SRE ch. 32]
- **Scale adoption with automation and executive backing,** but writing SLOs down has value before any tooling. [SRW ch. 3]

## 11. Disagreements and Apply lines

| Debate | Positions | Apply |
|---|---|---|
| First SLO from current performance | SRE ch. 4: don't, it locks in heroics; SRW ch. 2: fine as a start | Start from current numbers rounded down, write *observational, to be revisited* in the SLO doc, review within a quarter. |
| Window | SRE: quarterly targets; SRW: four-week rolling; Evernote: calendar month | Four-week rolling for operations, quarterly for business reporting; calendar month only if an SLA forces it. |
| Planned maintenance | SRE (Ads): planned downtime excluded; Evernote: counts as downtime | Count it unless users are told in advance and the SLA excludes it. |
| SLO on traffic volume | SRE: can't set an SLO on demand; THD: volume SLO sized for peak | Use a capacity target (*serve Black Friday peak at SLO*), not an SLO on user demand. |
| Dependency-caused misses | SRW ch. 2: freeze anyway; App. B: keep shipping if the other team froze or the network was company-wide | Write the exemption list into the policy before the first incident. |
| Review cadence | monthly→quarterly (SRW ch. 2); six months (Evernote); yearly (App. A) | Monthly until two reviews in a row change nothing, then quarterly. |
| Temporarily loosening an SLO | SRE ch. 6 (Bigtable): drop to p75 to escape alert debt | Allowed as a time-boxed decision with an owner and a date to restore. |
| 99.99% everywhere | — | Not dogma: an internal tool at 99.5% is correct if its users agree. |
