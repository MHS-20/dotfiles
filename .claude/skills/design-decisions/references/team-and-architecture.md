# Team structure and architecture (Conway)

How team boundaries and architecture boundaries shape each other, and what to do about it at decision time. Team types, interaction modes, reorganizing, staffing and running design discussions → **tech-lead-coach**. Platform teams → **devops-sre** `references/platform-and-cluster-operations.md` §1.

Format: **Rule** → *Why* (the failure it prevents) → [source].

Contents: 1. Conway's law as a design constraint · 2. Size boundaries to a team · 3. Fracture planes · 4. Hidden monoliths · 5. Communication paths · 6. Who decides

## 1. Conway's law as a design constraint

- **Treat the org's communication structure as an input to every architecture decision.** "Organizations which design systems . . . are constrained to produce designs which are copies of the communication structures of these organizations." *Why:* "If the architecture of the system and the architecture of the organization are at odds, the architecture of the organization wins." [TT ch. 1–2; CA ch. 16]
- **Don't design the architecture in isolation and hand it to "any group of teams".** *Why:* that view is "fundamentally wrong". An organization of functional silos (QA, DBA, security) "is unlikely to ever produce software systems that are well-architected for end-to-end flow". [TT ch. 1–2]
- **Use the reverse Conway maneuver deliberately.** Shape teams and communication paths for the architecture you want. Example: four FE/BE teams sharing one DBA will produce one shared database. If you want services with their own data, put the data skill inside each team. *Why:* "Team assignments are the first draft of the architecture" (Nygard). [TT ch. 2]
- **Expect team count to show up as component count.** Five teams of seven "cannot make progress unless the system is divided into well-defined components with reliably stable interfaces". Left alone, the system tends toward "five components—one for each team", which may be the wrong shape for deployment and operation. *Why:* schedule pressure picks the org's shape by default. [CA ch. 15]
- **A five-person team can work in a monolith without formal components.** *Why:* strict boundaries are "something of an impediment during the early days" of a small team. Add them as teams multiply (§2). [CA ch. 15]

## 2. Size boundaries to a team

- **Don't let a subsystem grow beyond the cognitive load of the one team that owns it.** "Instead of choosing between a monolithic architecture or a microservices architecture, design the software to fit the maximum team cognitive load." *Why:* an overloaded team "starts to behave like a loosely associated group of individuals" and becomes the delivery bottleneck. [TT ch. 3]
- **Measure load by domain complexity, not lines of code.** Ask: "Do you feel like you're effective and able to respond in a timely fashion to the work you are asked to do?" Heuristics: one domain per team (split the domain before splitting it across teams); two or three simple domains at most; a complex domain gets nothing else; never two complicated domains on one team. *Why:* LOC and module counts mislead across languages and abstraction levels. These are the authors' starting points, "not a definitive path". [TT ch. 3]
- **Split when one team is really running two products.** IKEA's mobile team had "two products in the same codebase" and its releases blocked each other. *Why:* even high-performing teams slow down under cognitive overload. [TT ch. 3]
- *Disagreement — granularity.* TT pushes toward "small, decoupled services" sized to teams. PoSD favors deep modules with simple interfaces. CA prefers to "leave the components in the same address space as long as possible". **Apply:** draw team and service boundaries by cognitive load and independent flow of change. Inside a boundary, build deep modules. Make something a separate deployable only when a team, cadence, scaling or isolation reason exists (see `modularity-and-boundaries.md`). [TT ch. 3; PoSD ch. 4; CA ch. 16]

## 3. Fracture planes (where to split)

- **Prefer business-domain bounded contexts as boundaries, then check the other fracture planes:** regulatory compliance (put PCI DSS card handling in its own subsystem to reduce "the blast radius of regulatory oversight"), change cadence ("every piece moves at the speed of the slowest part"), team location (full colocation or true remote-first; otherwise split by location), risk profile, performance isolation (tax-day submission peak), user personas. *Why:* combining fracture planes yields parts that can evolve independently. [TT ch. 6]
- **Split by technology layer only for exceptional cases.** Valid examples: legacy/COTS, embedded vs cloud vs mobile; there, one side becomes a platform for the others. *Why:* FE/BE/DB teams "introduce more constraints and reduce flow" because every feature needs all of them. [TT ch. 6]
- **Test a proposed boundary with two questions.** "Does the resulting architecture support more autonomous teams (less dependent teams) with reduced cognitive load (less disparate responsibilities)?" and "Could we, as a team, effectively consume or provide this subsystem as a service?" [TT ch. 6]
- **Expect to get bounded contexts wrong at first; plan to revise them.** Nygard: "a concept may appear to be atomic just because we have a single word to cover it." *Why:* domain knowledge arrives late, so the split is "piecemeal". [TT ch. 6]
- **Account for the costs of splitting before you split.** Splitting "can reduce the consistency… lead to accidental data duplication… [degrade] UX… [add] complexity… [in] a distributed system." [TT ch. 6]

## 4. Hidden monoliths (coupling that the service diagram doesn't show)

- **Check for every kind of monolith, not just the application:** joined-at-the-database (several services on one schema, usually with a DBA bottleneck), monolithic builds, coupled releases (a shared static test environment where everything ships together), monolithic model (one domain language forced across many contexts), forced standardization. *Why:* "If you have microservices but you wait and do end-to-end testing of a combination of them before a release, what you have is a distributed monolith." [TT ch. 6]
- **Treat a shared database between teams as an organization smell as well as a technical one.** Monolithic databases "become magnets for small-business logic changes at the database level". One database talking straight to another, "skipping the logic (software) layer", is a sign of low conceptual integrity. *Why:* the coupling blocks replacing parts and keeps teams in lockstep. [TT ch. 2; LST ch. 2]
- **Don't impose one tech stack on every team by default.** *Why:* "enforcing standardization upon teams actually reduces learning and experimentation, leading to poorer solution choices". *Counterweight:* SWEG's "old schooler" and boring tech reduce surprises. **Apply:** standardize what crosses team boundaries (protocols, observability, deploy pipeline); leave inside-the-boundary choices to the team unless there's a clear operational cost. [TT ch. 6; SWEG ch. 25]

## 5. Communication paths

- **Read unexpected inter-team communication as a boundary bug.** If two teams that shouldn't need to talk keep talking, ask "Is the API not good enough? Is the platform not suitable? Is a component missing?" *Why:* Conway predicts that many-to-many communication "will tend to produce monolithic, tangled, highly coupled, interdependent systems". [TT ch. 2]
- **Define a team API: code and endpoints, versioning, docs, practices, communication channels, roadmap.** Version changes as a "team promise" not to break consumers. At the extreme (AWS), assume every other team "becomes a potential DOS [denial of service] attacker requiring service levels, quotas, and throttling". *Why:* consumers need to know how to use you without a meeting. [TT ch. 3]
- **Match tools to the intended relationship.** "Have separate tools for independent teams, and use shared tools for collaborative teams." *Why:* a production-only tool that some teams can't access creates the communication gap it reflects. [TT ch. 2]
- **"Independent" teams are still related.** Decoupling frontend from backend "so that the two teams can work independently" leaves a relationship that still needs design. *Why:* fortress teams push integration problems downstream. [LST ch. 2]

## 6. Who decides

- **Get technical leaders into team-boundary decisions.** "if we have managers deciding . . . which services will be built, by which teams, we implicitly have managers deciding on the system architecture." *Why:* deciding boundaries without technical input is "very ineffective (perhaps irresponsible)". [TT ch. 2]
- **Architects stay hands-on and avoid becoming the decision bottleneck.** Architects "cannot do their jobs properly if they are not experiencing the problems that they are creating". As staff+, "help other engineers make future-proof decisions by challenging and coaching them" rather than making every call. *Why:* a walk-away or ivory-tower architect's assumptions break during implementation with nobody accountable. [CA ch. 15; SWEG ch. 25]
- **Own cross-system relationships at the level above; let teams own their capabilities.** For example, the architect owns the integration with an external system like Salesforce, and each team owns its capability; "higher-level functions serve the needs of lower-level activities". [LST ch. 11]
- **Fix a broken purpose with collaborative modeling, not a target diagram.** *Why:* "Trying to fix social relationships with a technology model" and leading change top-down both failed in practice; "A bad system will beat a good person every time." [LST ch. 10]
