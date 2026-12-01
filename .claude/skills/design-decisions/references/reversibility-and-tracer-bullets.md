# Reversibility, deferral, prototypes and tracer bullets

How much to decide now, how to keep decisions cheap to undo, and how to learn before committing. Rollout mechanics (feature flags, canaries, staged deploys) → **devops-sre** `references/deployment-strategies-and-release-safety.md` §3–5; experiments as A/B tests → same file §2, §11 / product.

Format: **Rule** → *Why* (the failure it prevents) → [source].

Contents: 1. Classify the door · 2. Keep options open · 3. How much design up front · 4. Prototypes · 5. Tracer bullets · 6. MVPs and experiments · 7. Revisit and roll back

## 1. Classify the door before spending effort

- **Decide first whether the decision is a one-way or a two-way door, then size the effort to match.** "For two-way doors, there's little point in debating the decision too much, or doing extensive prototyping. For one-way doors, do your homework: prototype or build a proof-of-concept… and try to make the first phase of work easy enough to reverse." *Why:* teams spend weeks on reversible choices (linter, test framework) and minutes on irreversible ones. [SWEG ch. 25]
- **Two-way doors** (cheap to reverse): A/B tests and feature-flagged changes, internal names, splitting/merging a class, CSS preprocessor, adding a new test framework for new tests only, a linter. [SWEG ch. 25]
- **One-way doors** ("at least as much work is needed to reverse a decision as went into implementing it"): monolith ↔ microservices, programming language, opinionated frontend framework, cloud vs on-prem, relational vs NoSQL, a native app's force-upgrade strategy, anything whose reversal means a rewrite. [SWEG ch. 25]
- **Watch for two-way doors that customers turn into one-way doors:** the protocol you expose (REST, GraphQL, Protobuf, Thrift), your versioning strategy, declaring an API stable, launching a customer-facing service (AWS treats GA as a long-term commitment). *Why:* once people depend on it, every change needs a migration or a compatibility adapter, and with enough users "all observable behaviors of your system will be depended on by somebody" (Hyrum's Law). See `api-design.md`. [SWEG ch. 25; SEG ch. 1]
- **Also weigh the blast radius:** how many teams and customers a later reversal would hit (retiring an endpoint used by 20 teams, or by 100,000 customers). "Good architecture decisions limit the blast radius of corrective future decisions." [SWEG ch. 25]
- **Few decisions are truly irreversible; the honest question is the cost of reversal.** "In reality, there are very few true one-way-door decisions because software is reversible enough by nature". The exceptions are hardware-bound, such as ROM and embedded. **Apply:** when stuck, prefer the option that is cheaper to undo; deadlock costs more than a reversible wrong choice. [SWEG ch. 15, 25; PP Topic 11]

## 2. Keep options open (defer details)

- **Separate policy (business rules) from details (database, web server, framework, protocol, DI container) and defer the details.** *Why:* "the longer you wait to make those decisions, the more information you have with which to make them properly". You can try several databases behind the boundary. "A good architect maximizes the number of decisions not made." [CA ch. 15; CC2 ch. 23]
- **FitNesse as evidence:** a `WikiPage` interface let the team run on in-memory pages for a year, then flat files. MySQL was "deferred… into nonexistence". A customer later wrote a MySQL adapter in a day. 18 months without a database meant no schema or connection issues and fast tests. [CA ch. 17]
- **If someone already made the decision (company-standard DB or framework), shape the code as if they hadn't.** *Why:* "You never know when decisions like that might suddenly change". PP's version: "We are 85% done coding… company decided to standardize on database PDQ… All of you will be working weekends". [CC2 ch. 23; CA ch. 15; PP Topic 11]
- **Hide third-party APIs behind your own abstraction and break code into components, even on one server.** *Why:* server-side "best practice" went from big iron through clusters, VMs, containers and serverless, and partly back. "How can you plan for this kind of architectural volatility? You can't. What you can do is make it easy to change." Splitting a monolith later is far harder ("We have the scars to prove it"). [PP Topic 11]
- **When you can't predict the direction of change, make the code replaceable.** *Why:* ETC is "a value, not a rule". If you can't tell which path is easier to change, "try to make what you write replaceable", and record the choice so you can learn from it later. [PP Topic 8, 27]
- **Choose binding time consciously.** Ask "What if I bound these values earlier? … later?" Binding early is simpler; binding late is more flexible (table-driven rules, external data). [CCo ch. 5]
- **When not to defer:** some choices must come first because everything depends on them, and for those you need a real decision record: the data model and its consistency/ownership, the external protocol, the deployment topology for strict latency or regulatory needs. CA's "the database is a detail" applies to the vendor behind a repository, not to the data model ("The data is significant. The database is a detail."). [CA ch. 30]

## 3. How much design up front

- **Neither "design everything" nor "design nothing".** "the alternative to BDUF isn't no design up front, it's a Little Design Up Front (LDUF) or Enough Design Up Front—ENUF." Designing every last detail and designing nothing "turn out to be the only two positions that are always wrong!" [CCo ch. 5]
- **Scale the detail and formality to the situation (Table 5-2):**

| Factor | Detail before coding | Formality |
|---|---|---|
| Team deeply experienced in this domain | Low | Low |
| Experienced team, new domain | Medium | Medium |
| Inexperienced team | Medium–high | Low–medium |
| High turnover | Medium | — |
| Safety-critical | High | High |
| Mission-critical | Medium | Medium–high |
| Small project / short lifetime (weeks–months) | Low | Low |
| Large project / long lifetime | Medium | Medium |

  When factors conflict, weigh them (an experienced team on safety-critical code still errs toward detail). [CCo ch. 5]
- **Match rigor to the kind of software.** For business/web systems, design and coding are interleaved. For mission-critical systems, architecture gets inspections. For life-critical systems, "more sequential approaches" and formal specs. *Why:* "requirements stability is part of what's needed to ensure ultrahigh levels of reliability." [CCo ch. 3]
- **Iteration lowers, but doesn't remove, the cost of skipping design.** McConnell's illustration: skipping prerequisites costs $1,000,000 sequential vs $875,000 iterative. Both cost more than doing the prerequisites. [CCo ch. 3]
- **Budget roughly 10–20% of effort for continual design investment, not one big phase.** PoSD suggests "about 10–20% of your total development time on investments". McConnell reports "10 to 20 percent of its effort and about 20 to 30 percent of its schedule" for requirements, architecture and planning. Both are rough figures; PoSD notes there are no empirical curves behind its chart. [PoSD ch. 3; CCo ch. 3]
- **Defer each abstraction until a feature needs it, then design it whole.** "the increments of development should be abstractions, not features". *Why:* designing an abstraction piecemeal, one feature at a time, accumulates complexity. [PoSD ch. 19]
- *Disagreement — upfront design vs evolve-as-you-go.* PoSD says big up-front design "won't be effective. This is the waterfall method" and CA says component structure "cannot be designed from the top down". CCo says the biggest design errors come from "areas I thought were easy and didn't create any designs for at all", and LST says skipping design thinking plants "the seeds of problems". **Apply:** decide one-way doors and system-wide policies (error handling, data ownership, external contracts, security, scaling assumptions) up front, in writing. Let component granularity and internal structure evolve with the code. Use the Table 5-2 factors for everything in between. [PoSD ch. 3; CA ch. 14; CCo ch. 5; LST ch. 7]
- **Don't over-anticipate.** "aren't we supposed to design for future maintenance? Yes, but only to a point: only as far ahead as you can see"; "Avoid Fortune-Telling". *Counterpoint:* CA says some boundaries are "very expensive to add in later" and the architect "must guess—intelligently". **Apply:** pre-build a boundary only when its later cost is known to be high (cross-team contract, data ownership, external API). Otherwise keep code replaceable and add the boundary "at the inflection point where the cost of implementing becomes less than the cost of ignoring", reviewing that call regularly. [PP Topic 27; CA ch. 25]
- **Build extension points only for growth on the roadmap.** A payment-method framework that cuts each new method from ~1 month to days pays off if the business plans 10 methods in 12 months, not if it plans one (Apple Pay) in two years. [SWEG ch. 25, ch. 13]

## 4. Prototypes (throwaway, to answer a question)

- **Prototype to answer one specific question, with the minimum throwaway code.** "Will this database framework support 1,000 transactions per second under assumptions X, Y, and Z?", not "Will this database framework work?". *Why:* vague questions and non-minimal code turn the prototype into the product. [CCo ch. 5; PP Topic 13]
- **Prototype anything risky:** architecture, new functionality, external data, third-party components, performance, UI. "Prototype to Learn": the value is the lessons, not the code. [PP Topic 13]
- **Architecture prototypes can be whiteboard or Post-its.** Check that responsibilities and collaborations are well defined, coupling is minimal, interfaces are acceptable, and "every module [has] an access path to the data it needs during execution… when it needs it". The last check "tends to generate the most surprises". [PP Topic 13]
- **Make throwaway status impossible to miss.** Use a different stack (a Node.js prototype in a Go shop), or a `prototype` prefix on names. Refuse to ship it: "stand your ground and refuse to ship a prototype". *Why:* sponsors "may insist on deploying the prototype", which has no tests, reviews or error handling. If your culture will misuse prototypes, build tracer bullets instead. [SWEG ch. 15; CCo ch. 5; PP Topic 13]
- **Use a short prototype to break a design deadlock.** A payments rewrite across ~10 teams produced two months and "hundreds of pages of RFCs" without consensus. One person per team spent two weeks prototyping, resolved the conflicts, and set the ownership and interfaces. [SWEG ch. 15]

## 5. Tracer bullets (thin, real, end-to-end)

- **For systems that have never been built, connect the riskiest end-to-end path first with production-quality code, then thicken it.** "Look for the important requirements, the ones that define the system… where you have doubts, and where you see the biggest risks." The first tracer can be "hello world" deployed; the next is one feature through every layer. [PP Topic 12]
- **Tracer code is kept; prototype code is thrown away.** "Tracer code is lean but complete, and forms part of the skeleton of the final system"; "Prototyping generates disposable code." *Why:* tracers give an integration platform (no big-bang integration), early demos, and honest progress instead of modules "95% complete week after week". [PP Topic 12]
- **Expect early tracers to miss, and adjust.** "a small body of code has low inertia". *Why:* the point is to see what you're hitting. [PP Topic 12]
- *Disagreement — robustness in early code.* PP prototypes skip correctness and robustness; an MVP must still be reliable ("Otherwise, your learnings from the MVP will be corrupted"); tracers carry full error handling. **Apply:** skip robustness only in code no real user or production system touches. [PP Topic 12–13; ACC ch. 3]

## 6. MVPs and experiments (product-level reversibility)

- **Validate the riskiest product hypothesis with the smallest thing users can touch.** A code-search MVP that relayed Google results showed that 90% of queries were error messages, which redirected the product before the engine was built. Dropbox validated with a video. *Why:* in stealth mode, wrong assumptions cost "tens, if not hundreds, of hours". [ACC ch. 3]
- **Ship features one at a time and keep only those that move a key metric.** *Why:* every feature taxes all future work (load time, bugs, interference checks, tests, onboarding), and bundled features hide which ones matter. [ACC ch. 3]
- **Optimize for learning when the choice is reversible; time-box spikes.** "adopt a 'two-way door' mentality… a good solution implemented quickly beats a perfect solution delivered too late". [ESE ch. 5]
- **Grow systems under enabling constraints.** Use "limits on growth or impact that enable the system to scale while still containing the impact of that scaling", so you can observe and adapt. Staged rollout is the engineering form; its mechanics belong to devops-sre (`references/deployment-strategies-and-release-safety.md` §10). [LST ch. 12]

## 7. Revisit, roll back, learn

- **Present a decision as reversible to avoid analysis paralysis.** "We're going to try this decision and see how it goes. Next month, we can undo the change or make a different decision." *Why:* teams that hunt for the perfect answer stall. [SEG ch. 6]
- **Concede when a disputed decision is cheap to reverse; insist only on one-way doors.** "So long as the decision is pretty easy to reverse, then going with one choice beats being stuck in a deadlock!" [SWEG ch. 15]
- **Every change ships with a rollback plan; migrations need a way back.** This is hardest when data or schema changes. When you do roll back, write down why the approach didn't work and share it. [SWEG ch. 15]
- **Revisit decisions when data or assumptions change; deciders must be able to admit mistakes.** "leaders who admit mistakes are more respected, not less." Record superseded ADRs rather than deleting them (`templates/adr.md`). [SEG ch. 1]
- **Keep change cheap by changing often.** Google's first compiler upgrade in five years was "extremely painful". Regular upgrades became routine; skipping them would have cost ~25% extra compute and left security gaps. "Stagnation is an option, but often not a wise one." [SEG ch. 1]
