# Architecture characteristics ("-ilities")

Which qualities the system must have, how to pick the few that matter, how to make them measurable, and how to keep them from eroding. Tuning techniques, budgets and percentile measurement → **performance** (`latency-budgets-and-compounding.md`, `measuring-and-percentiles.md`); SLO operations, chaos practice and alerting → **devops-sre** (`references/slos-and-error-budgets.md`, `capacity-and-load-testing.md` §7, `alerting-and-on-call.md`); security controls → **security-audit**.

Format: **Rule** → *Why* (the failure it prevents) → [source].

Contents: 1. What counts · 2. Find them · 3. Keep the list short · 4. Make them measurable · 5. Govern with fitness functions · 6. Scope them per quantum · 7. Common pairs that conflict · 8. Style scorecard

## 1. What counts as an architecture characteristic

- **Treat something as a characteristic only if it (1) is a non-domain design consideration, (2) affects structure, and (3) is critical to success.** Don't call it a "nonfunctional requirement". *Why:* "nonfunctional" invites neglect. A concern that needs only hygiene (encrypting a third-party payment call) isn't architectural. In-house payment processing may need an isolated module or service. [FoSA ch. 4]
- **Use the catalog as a prompt, not a checklist.**
  - Operational: availability, continuity, performance, recoverability, reliability, robustness, scalability, elasticity.
  - Structural: configurability, extensibility, maintainability, portability, upgradeability, reuse.
  - Cross-cutting: accessibility, archivability, authn/authz, legal, privacy, security, usability.
  - ISO/IEC 25010 groups (successor to 9126): performance efficiency, compatibility, usability, reliability, security, maintainability, portability.
  - Teams invent composites, e.g. "Italy-ility" = availability + recoverability + resilience.
  [FoSA ch. 4; SGS ch. 1]
- **Agree on one meaning per word across the organization.** Availability ≠ reliability (UDP is available but not reliable). Scalability (steady growth in concurrent users) ≠ elasticity (bursts; concert tickets). Interoperability (your published APIs) ≠ compatibility (industry standards). *Why:* without shared definitions "a proper conversation" is impossible. [FoSA ch. 4–6; HP ch. 3]
- **Know when a quality becomes a functional requirement.** Efficiency becomes functional "In performance-critical applications" (embedded timeouts) or "Whenever the efficiency is so bad that it affects normal operations". Internal qualities (maintainability) show up externally when a fix takes too long. [SGS ch. 1]

## 2. Find them

- **Derive characteristics from three sources: domain concerns, explicit requirements, and implicit domain knowledge.** *Why:* the important ones are often unwritten. A high-frequency trading firm never writes "low latency" in a spec. [FoSA ch. 4–5]
- **Translate business goals into composite characteristics, and don't collapse them into one.**
  - Time to market → agility, testability, deployability.
  - Mergers and acquisitions → interoperability, scalability, extensibility.
  - User satisfaction → performance, availability, fault tolerance, testability, deployability, security.
  - Time and budget → simplicity, feasibility.

  End-of-day fund pricing "on time" isn't only performance. It is also availability, scalability, reliability, recoverability (a crash at 85% must resume) and auditability. [FoSA ch. 5]
- **Design for the real load shape, not the average.** Example: 1,000 students and a 10-hour registration window means all of them arrive in the last 10 minutes. Concert ticketing goes "20 concurrent users to 3,000 concurrent users in a matter of seconds". [FoSA ch. 5; HP ch. 3]
- **Find business rules that have architectural impact.** "customer information should be no more than 30 seconds out of date" dictates synchronization. If the system won't grow, write that assumption down. [CCo ch. 3]
- **Surface characteristics hidden behind past incidents.** A past fraud lawsuit means ask how much security is needed instead of assuming hygiene is enough. [FoSA ch. 7]

## 3. Keep the list short

- **Ask stakeholders for their top three, in any order; don't force a full ranking.** *Why:* full prioritization rarely reaches consensus, and the top-3 discussion surfaces the real trade-offs. [FoSA ch. 5]
- **Support as few characteristics as possible.** "Never shoot for the best architecture, but rather the least worst architecture." *Why:* each one adds design effort and degrades others (security costs performance). Too many produce a generic design that "rarely work[s]". The warship Vasa, built both as troop transport and gunship, was top-heavy and capsized on its maiden voyage. [FoSA ch. 4–5]
- **Test necessity by asking which one you would drop** Explicit characteristics usually go before implicit ones. Over-specifying is as damaging as under-specifying. [FoSA ch. 5]
- **Divide demanding targets by area.** Does the whole trading system need five nines, or one part of it? *Why:* the expensive target often applies to a small slice. [FoSA ch. 23]
- **State the objective, because it shapes the design.** "A design for a system with a primary goal of modifiability will be different from one with a goal of uncompromised performance, even if both systems have the same function." [CCo ch. 3]

## 4. Make them measurable

- **Replace vague names with objective definitions and break composites down.** Example: agility → deployability, testability, cycle time. "Often, the lack of ability to measure an architecture characteristic indicates too vague a definition." [HP ch. 1; FoSA ch. 6]
- **Specify performance together with scale.** Give a baseline without load and an acceptable level at N users. Track tails (p95/p99/max), not averages: "if 1% of requests take 10× longer, averages hide them". Use budgets for parts, e.g. first-page render 500 ms, K-weight per page. [FoSA ch. 5–6]
- **Give estimates and say which ones are at risk.** The architecture "should provide estimates and explain why the architects believe the goals are achievable. If certain areas are at risk… say so". Estimate resources for nominal and extreme cases (threads, DB connections, handles, bandwidth). [CCo ch. 3]
- **Derive load-test parameters from the SLA.** 10,000 rps at 50 ms average → 20 rps per thread → 500 threads (e.g. 4 nodes × 125), plus ~1.5× headroom for tail outliers. [SMT ch. 5]
- **Measure process characteristics too.** Deployability: success ratio, duration, bugs found after deploy. Testability: coverage, but "100% coverage with poor assertions is meaningless". Deployability = ease + frequency + risk. [FoSA ch. 6; HP ch. 3]
- **Prefer statistical bands to arbitrary thresholds for scalability alerts.** Alarm when real-time metrics leave the predicted band. [FoSA ch. 6]
- **Make a slowly eroding characteristic a first-class metric traded on every change.** Web Search latency rose through thousands of small "quality" changes until it was measured against engagement per change. [SEG ch. 6]

## 5. Govern with fitness functions

- **Protect important-but-not-urgent characteristics with fitness functions.** A fitness function is "any mechanism that performs an objective integrity assessment of some architecture characteristic". *Why:* code reviews "happen too late". A week of unchecked imports does "serious damage". At Equifax, the Struts patch released 7 March 2017 wasn't applied until 29 July; a pipeline check could have failed every build on the bad version. [HP ch. 1; FoSA ch. 6]
- **Examples:** a build fails on package cycles (JDepend); layer rules (ArchUnit `mayOnlyBeAccessedByLayers("Controller")`, NetArchTest); a cap on dependencies per component; distance-from-main-sequence thresholds; a security scan "slot" in every pipeline; chaos and latency monkeys; a Janitor Monkey that removes orphaned paid-for services. [FoSA ch. 6; HP ch. 1, 5]
- **Fitness function or unit test?** "Is any domain knowledge required to execute this test?" Yes → unit/functional test; no → fitness function. Use atomic functions for one characteristic, holistic ones for interacting pairs, and dynamic thresholds where needed ("objective doesn't imply static"). Manual checks (legal review) can be pipeline stages too; "a validation that doesn't run can't validate anything." [HP ch. 1]
- **Write them with developers and keep them few.** They are "an executable checklist of important but not urgent principles". Avoid an "impossibly complex, interlocking set of fitness functions that merely frustrate developers". *Why:* esoteric ivory-tower checks get ignored or bypassed. [HP ch. 1; FoSA ch. 6]
- **Name the fitness function in each ADR's Compliance section,** e.g. an ArchUnit test that `@SharedService` classes live in the services layer. Note when it needs new work (creating the annotation). [FoSA ch. 19]
- **Enforce structure with the compiler where you can.** Use package-private visibility, module systems ("public vs published") and separate source trees. *Why:* review-only enforcement fails "when budgets and deadlines start looming". A newcomer who injected a repository into a controller bypassed the authorization in the service layer. [CA ch. 34]

## 6. Scope them per quantum, not per system

- **Assign characteristics to each architecture quantum.** A quantum is "an independently deployable artifact with high functional cohesion, high static coupling, and synchronous dynamic coupling", including its database. *Why:* the database or UI a part depends on limits it. Any system on one shared database is a quantum of one, however many services it has. [FoSA ch. 7; HP ch. 2]
- **Split into separate quanta where characteristics differ.** Bidders need thousands-scale elasticity; the single auctioneer needs high reliability (a dropped connection is "disastrous"). Separate components and quanta give each its own profile. [FoSA ch. 7–8]
- **Remember that synchronous calls bind characteristics for the duration of the call.** Ticketing at 10× Assignment's elastic scale: a sync call means "the whole workflow will bog down"; a queue lets them run "operationally independently". Async also improves responsiveness, not throughput: a comment post went from 3,100 ms to 25 ms acknowledged, but processing still took ~3,025 ms. [HP ch. 2; FoSA ch. 14]
- **Account for the coupling that keeps quanta together:** shared databases, an orchestrator, a monolithic UI. "any holistic coupling point necessary for the architecture to function forms an architecture quantum around it". Micro-frontends let services carry their own characteristics up to the UI. [HP ch. 2]

## 7. Common pairs that conflict

| Pair | Typical conflict | Source |
|---|---|---|
| Security ↔ performance | Every endpoint check adds latency; distributed systems multiply checks | [FoSA ch. 4, 9] |
| Consistency ↔ availability/scale | Atomic cross-service work vs eventually consistent async choreography | [HP ch. 2; SMT ch. 11] |
| Time ↔ space efficiency | Precomputing or caching trades memory for latency | [SGS ch. 1; SMT ch. 5] |
| Performance ↔ readability/maintainability | Low-level hacks hurt maintainability | [SGS ch. 1] |
| Flexibility ↔ complexity | Each extension point adds complexity to the code, the clients or the execution model | [SMT ch. 4] |
| Elasticity ↔ cost and simplicity | Fine granularity and fast startup buy elasticity at distributed cost | [HP ch. 3; FoSA ch. 15, 17] |
| Startup time ↔ first-request latency | Lazy init starts fast but delays error detection to live traffic; eager init catches errors during rollout | [SMT ch. 13] |
| Fault tolerance ↔ sync coupling | "if other services are synchronously dependent on a service that is failing, fault tolerance is not achieved" | [HP ch. 3] |

- **Degrade gracefully at integration points.** If the third-party traffic service is down, give slightly worse directions instead of failing. Set dependency timeouts explicitly from your SLA. *Why:* a 5,000 ms slow dependency blocks a thread that should serve ~50 requests at a 100 ms SLA, and high timeouts raise the risk of cascading failure. [FoSA ch. 5; SMT ch. 9]
- **Treat error handling as a system-wide characteristic, decided once.** Decide whether the system is corrective or detective, active or passive; how errors propagate; message conventions; who validates input. *Why:* by one estimate up to 90% of code is error handling and housekeeping; left to convention, the UI becomes a "macaroni-and-dried-bean collage". Define errors out of existence where the information isn't needed outside (`api-design.md`). [CCo ch. 3; PoSD ch. 10]

## 8. Style scorecard (FoSA, 1–5 stars; "cost": more stars = cheaper)

| | Layered | Pipeline | Microkernel | Service-based | Event-driven | Space-based | Orch. SOA | Microservices |
|---|---|---|---|---|---|---|---|---|
| Partitioning | tech | tech | domain+tech | domain | tech | domain+tech | tech | domain |
| Quanta | 1 | 1 | 1 | 1–many | 1–many | 1–many | 1 | 1–many |
| Deployability | 1 | 2 | 3 | 4 | 3 | 3 | 1 | 4 |
| Elasticity | 1 | 1 | 1 | 2 | 3 | 5 | 3 | 5 |
| Evolutionary | 1 | 3 | 3 | 3 | 5 | 3 | 1 | 5 |
| Fault tolerance | 1 | 1 | 1 | 4 | 5 | 3 | 3 | 4 |
| Modularity | 1 | 3 | 3 | 4 | 4 | 3 | 3 | 5 |
| Cost | 5 | 5 | 5 | 4 | 3 | 2 | 1 | 1 |
| Performance | 2 | 2 | 3 | 3 | 5 | 5 | 2 | 2 |
| Reliability | 3 | 3 | 3 | 4 | 3 | 4 | 2 | 4 |
| Scalability | 1 | 1 | 1 | 3 | 5 | 5 | 4 | 5 |
| Simplicity | 5 | 5 | 4 | 3 | 1 | 1 | 1 | 1 |
| Testability | 2 | 3 | 3 | 4 | 2 | 1 | 1 | 4 |

Read it as the authors' generalization, not a measurement. Ratings "quickly diminish" as a monolith grows. [FoSA ch. 10–17]
