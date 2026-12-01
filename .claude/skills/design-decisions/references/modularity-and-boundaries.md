# Modularity, boundaries, granularity and data ownership

Where to draw module, component and service boundaries, how big the parts should be, and when to make them separate deployables. Object-level layers and the dependency rule inside one codebase → **object-design** `boundaries-and-layers.md`. Sagas, distributed transactions, messaging semantics and migration mechanics → **distributed-systems**. Refactoring steps for extraction → **refactoring**.

Format: **Rule** → *Why* (the failure it prevents) → [source].

Contents: 1. Draw boundaries on axes of change · 2. Component principles · 3. Partitioning: domain vs technical · 4. Monolith, modular monolith or services · 5. Granularity: split vs keep together · 6. Data ownership · 7. Reuse across boundaries · 8. Crossing a boundary · 9. Enforcing boundaries

## 1. Draw boundaries on axes of change

- **Draw a boundary wherever two sides change at different rates or for different reasons.** "Boundaries are drawn where there is an axis of change." "Gather together those things that change at the same times and for the same reasons. Separate those things that change at different times or for different reasons." [CA ch. 13, 17]
- **Keep business rules independent of details: UI, database, web, frameworks.** The low-level side depends on the policy side, plugin-style. *Why:* "we don't want cosmetic changes to the GUI to have an impact on our business rules". The ReSharper team can't break Visual Studio because the dependency runs only one way. [CA ch. 14, 17, 19]
- **Isolate the things most likely to change.** Business rules, hardware or vendor dependencies, formats. Identify them, separate them, and design interfaces "insensitive to the potential changes". *Why:* "a study of great designers found that one attribute they had in common was their ability to anticipate change". [CCo ch. 5]
- **Make interfaces "somewhat general-purpose": today's functionality behind an interface that isn't tied to today's caller.** *Why:* a text class with `backspace()` and `deleteSelection()` leaked UI concepts and needed a new method for every UI feature; `insert(position, text)` / `delete(start, end)` served all of them. [PoSD ch. 6]
- **Hide what callers don't need, but don't hide what they do.** "One of the most important elements of software design is determining who needs to know what, and when." Hiding the backspace semantics the UI needs was a "false abstraction". [PoSD ch. 6]
- **Distinguish true from accidental duplication before merging similar parts.** Two similar screens or a DB record shaped like a view model "will diverge". "Resist the temptation to commit the sin of knee-jerk elimination of duplication." *Why:* "It's usually easier to merge two concepts into one if they turn out to be the same rather than to separate them if they turn out to be different." [CA ch. 16; SMT ch. 2]

## 2. Component principles (packaging and dependencies)

- **Cohesion forces pull against each other.** REP ("The granule of reuse is the granule of release") and CCP ("change for the same reasons and at the same times") make components bigger. CRP ("Don't force users of a component to depend on things they don't need") makes them smaller. Early in a project favor CCP, because developability beats reuse; shift toward reuse as other projects depend on you. "the partitioning that is appropriate today might not be appropriate next year." [CA ch. 13]
- **Allow no cycles in the component dependency graph.** *Why:* an Entities → Authorizer dependency made Entities, Authorizer and Interactors "in effect, become one large component". Testing Entities then required building the others, and there was no correct build order. Break cycles with an interface (DIP) or a new shared component. Monitor continuously; the structure "jitters". [CA ch. 14]
- **Depend in the direction of stability, and keep stable components abstract.** *Why:* "a module that you have designed to be easy to change can be made difficult to change by someone else who simply hangs a dependency on it." Instability I = Ce/(Ca+Ce); abstractness A; distance D = |A+I−1|. The zone of pain (stable + concrete + volatile) includes database schemas, "why schema updates are generally painful". Caveat: "a metric is not a god". Track D over time with a control limit rather than chasing a value. [CA ch. 14; FoSA ch. 3; HP ch. 4]
- **Let component structure evolve rather than designing it top-down.** "The component structure cannot be designed from the top down"; dependency diagrams are "a map to the buildability and maintainability" of the code, not its function. *Disagreement:* FoSA and HP ask for an early choice of style and top-level partitioning. **Apply:** decide style and top-level partitioning early; let component granularity emerge and iterate on it ("Iteration is the only way to ensure good service design"). [CA ch. 14; FoSA ch. 8, 17]
- **Use connascence to judge coupling across boundaries.** Prefer weak forms (name, type) to strong ones (meaning, position, algorithm, timing, values), and keep strong forms local. Connascence of values across separate databases (distributed transactions) is the expensive case. [FoSA ch. 3]

## 3. Partitioning: domain vs technical

- **Choose top-level partitioning explicitly; prefer domain partitioning unless there's a reason not to.** *Why:* technical layers smear one workflow (CatalogCheckout) across every layer, and a domain change needs UI, backend and DB teams. Domain partitioning matches the business, supports cross-functional teams, and migrates to services more easily. Its cost: customization code appears in several places. The industry trend is toward domain partitioning, but neither is "more correct". [FoSA ch. 8; HP ch. 3]
- **Make the architecture show the system's purpose.** "A shopping cart application with a good architecture will look like a shopping cart application." Package by component, not just web/service/repository. *Why:* package-by-layer looks "eerily similar" across domains and lets controllers bypass the business layer. [CA ch. 16, 34]
- **Avoid the entity trap (one "Manager" component per table).** *Why:* that's an ORM mapping, not an architecture. It mistakes DB relationships for workflows and gives no structural guidance. If you only need CRUD, use a scaffolding framework. [FoSA ch. 8]
- **Treat layered architecture as a starting point or for simple apps, and watch the sinkhole ratio.** If ~80% of requests just pass through layers, layered is the wrong style; ~20% is fine. [FoSA ch. 10]

## 4. Monolith, modular monolith or services

- **Count quanta first.** If one set of characteristics fits the whole system, a monolith "offers many advantages". If parts need different scalability, availability or security, distribute along those lines. [FoSA ch. 8, 18]
- **Don't break a system apart without a business driver mapped to a modularity driver:** maintainability, testability, deployability, scalability, fault tolerance. *Why:* "Architects shouldn't break a system into smaller parts unless clear business drivers exist." [HP ch. 3]
- **If the drivers are maintainability, testability and deployability, try a modular monolith or microkernel first.** "architectural modularity does not always have to translate to a distributed architecture." Elasticity and fault tolerance are what require separate deployables. [HP ch. 3]
- **Prefer service-based architecture (4–12 coarse domain services, often a shared DB) as the pragmatic distributed default and the stepping stone to microservices.** *Why:* it gets most of the agility and fault-tolerance gains without a database split, containers or distributed transactions. It shows which domains actually need finer granularity. "Too many teams make the mistake of starting out too fine-grained, and as a result must embrace all of the trappings of microservices… without the need". [FoSA ch. 13; HP ch. 4–5]
- **Keep components separable in the code even while they run in one process.** "push the decoupling to the point where a service could be formed… but then to leave the components in the same address space as long as possible". Keep separate table groups per domain even in a modular monolith. Break code into components "even if you end up deploying them on a single massive server". *Why:* a monolith that depends on its monolithic structure "cannot easily be upgraded"; splitting it later leaves "scars". [CA ch. 16; FoSA ch. 18; PP Topic 11]
- **Consider the operational cost before choosing services.** Service registry, deregistration, request tracing, per-service CI/CD, on-call and security per endpoint. Monolith if "you don't have high flexibility regarding scalability and your team of developers is small". Choosing micro-services for development ease, then finding "the number of micro-services has become daunting", is a classic failure. "Dealing with service boundaries where none are needed is a waste of effort, memory, and cycles." [SMT ch. 1; CA ch. 15–16]
- **Watch for the opposite debt too.** A monolith that outgrew its teams brings merge conflicts on the same files and coupled deploys between teams that want to ship and teams that don't. Also watch for the "standalone service" habit: building a new service to avoid negotiating with an owning team leaves many services, languages and dependency versions. [SWEG ch. 25]
- **Name the decoupling mode as a decision:** source-level (one process; calls "can be very chatty"), deployment-level (jars/DLLs), local processes ("Chattiness should be carefully limited"), services ("tens of milliseconds to seconds… avoid chatting"). The mode can change over time, including back toward a monolith. [CA ch. 16, 18]
- **Size team-owned parts to team cognitive load.** See `team-and-architecture.md` §2. [TT ch. 3]

## 5. Granularity: when to split, when to keep together

- **Decide service size with explicit forces, not gut feel or "single responsibility".** *Why:* "The key to getting service granularity right… is to remove opinion and gut feeling". Teams over-weight the reasons to split and ignore the reasons to keep together. Both too small (transactions, orchestration) and too large (scale, distribution) fail. [HP ch. 2, 7]

| Split when… (disintegrators) | Question | Example |
|---|---|---|
| Scope/cohesion is weak | "Is the service doing too many unrelated things?" | Profile + preferences + comments → split; SMS/email/letter notification is cohesive |
| Code volatility differs | "Are changes isolated to only one part of the service?" | Letter changes weekly, SMS/email every six months |
| Scalability differs | "Do parts… need to scale differently?" | SMS 220,000/min vs email 500/min vs letter 1/min |
| Fault isolation matters | "Are there errors that cause critical functions to fail within the service?" | Email out-of-memory crash takes SMS down |
| Security access differs | "Do some parts of the service need higher security levels than others?" | Credit-card maintenance vs profile |
| Extensibility is planned | "Is the service always expanding to add new contexts?" | Payment types; only if expansion is known, "wait… until a pattern can be established" |

| Keep together when… (integrators) | Question | Example / threshold |
|---|---|---|
| An ACID transaction is required | "Is an ACID transaction required between separate services?" | "We absolutely cannot have… a customer record without a corresponding credit card or password record. Ever." |
| Workflow is chatty | "Do services need to talk to one another?" | 5 hops × 300 ms = +1,500 ms; if ~70% of requests need cross-service workflow, consolidate (unless the 30% is critical) |
| Shared domain code is large or volatile | "Do services need to share code?" | e.g. >40% of the codebase shared, or rules that must change everywhere at once |
| Data relationships are tight | "can the data it uses be broken apart as well?" | B needs C's table on every operation and vice versa → merge |

  [HP ch. 7]
- **Turn the conflicting forces into a business choice.** "Which is more important—isolating the assignment functionality for change control purposes, or combining… for better performance, error handling, and workflow control?" Let the product owner weigh it, and record it in an ADR. [HP ch. 7]
- **After a split, check that what's left is a cohesive, nameable service.** Splitting only Email left "SMS-Letter Service"; split all three or none. "if a service is too hard to name because it's doing multiple things, then consider breaking apart the service." [HP ch. 7]
- **Satisfy change isolation or security with design inside one service when that's enough.** Use separate namespaces, or a security library at the gateway/mesh. "security can be controlled through design… rather than architecture". [HP ch. 7]
- **If you need cross-service transactions everywhere, your services are too small.** "Don't do transactions in microservices—fix granularity instead!" Compensating sagas more than double design and testing effort; "if it's the dominant feature of the architecture, mistakes were made!" Mechanics → distributed-systems `sagas-and-distributed-transactions.md`. [FoSA ch. 17]
- **Build services from components, not classes, and size components evenly.** Aim for one to two standard deviations of the mean component size. *Why:* most migration difficulty "comes from poorly defined architectural components". [HP ch. 4–5]
- **Size the migration from the component dependency graph before committing.** A golf ball (few dependencies) can be refactored. For an airliner, "turn around and run in the opposite direction as fast as they can!" Don't migrate "one bite at a time" without a plan ("elephant migration") into a "big ball of distributed mud". [HP ch. 4–5]
- **For a messy codebase with no definable components, consider tactical forking.** Clone the system per team and delete what isn't needed. You can start "right away" and deleting is safer than extracting, but the services keep dead code and the code is no better, "there's just less of it". [HP ch. 4]

## 6. Data ownership

- **Make data a first-class architectural concern.** *Why:* data and transactionality move inside service boundaries and outlive the code. "The data is significant. The database is a detail." The data model and ownership are architecture; the vendor behind the repository isn't, unless its guarantees leak. [HP ch. 1; CA ch. 30]
- **Owner = the service that writes the data; others go through the owner.** "When data from other domains is needed, do not reach into their databases." Common data (audit) gets one dedicated writer that others message. [HP ch. 6, 9; CCo ch. 3]
- **Count the cost of a shared database between services.** A breaking schema change means coordinating every sharing service ("42 separately deployed services for a single breaking database change"). The real danger is the forgotten service that fails in production. Connection pools multiply (see the numbers in `tradeoff-analysis.md` §5). A shared DB is a single point of failure and collapses everything into one quantum. [HP ch. 2, 6]
- **Split a database only with a justification.** It is "much harder… than breaking apart application functionality". Weigh the six data disintegrators (change control, connections, scalability, fault tolerance, quanta, DB-type fit) against the two integrators (relationships, transactions). Bring the data team in early. Mechanics → distributed-systems `service-decomposition.md` §5. [HP ch. 6]
- **Expose data through a contract that differs from the schema.** A `DATE` column becomes an `exp_dt` epoch in the API, so dropping the column changes one service. Keep network API schema and storage schema separate. Sharing them "achieves great initial velocity at the cost of long-term flexibility". [HP ch. 6; SMT ch. 12]
- **Don't pass entities or DB rows across boundaries.** *Why:* "This duplication is almost certainly accidental. Creating the separate view model is not a lot of effort." Rows passed around "couples the use cases, business rules, and in some cases even the UI to the relational structure". [CA ch. 16, 30]
- **Treat a joined-at-the-database "integration" as a smell.** "One database talks directly to another database, skipping the logic (software) layer". [LST ch. 2; TT ch. 6]

## 7. Reuse across boundaries

- **Treat reuse as coupling and reuse only what changes slowly.** "Reuse is derived via abstraction but operationalized by slow rate of change." *Why:* the SOA-era enterprise `CustomerService` reused by every division became "an architectural disaster": too complex for simple uses, and every change rippled everywhere. We reuse operating systems and OSS frameworks because they change slowly. [HP ch. 8; FoSA ch. 16]
- **Choose the reuse mechanism deliberately:** replication (simple static code), versioned shared library (homogeneous stack, low–moderate change; prefer small functional libraries over one "SharedStuff.jar"), shared service (polyglot, volatile code; runtime and latency risk), sidecar or mesh (operational concerns only, never domain classes). Table in `tradeoff-analysis.md` §9. [HP ch. 8; SMT ch. 2]
- **Duplicate in microservices; couple in service-based.** "Duplication is preferable to coupling" when independence is the goal; with coarse services "the correct answer is likely couple." Exception: security-critical logic should be shared early. [HP ch. 8; SMT ch. 2]
- **Run a shared library like a product.** Give it an owner, a release process, docs, tests and internal advertising. Keep its dependencies minimal (transitive version clashes fail at runtime with "method not found"). Always version it; never depend on LATEST. Set deprecation windows by rate of change (Security.jar 2–3 versions, Calculators.jar ~10). [SMT ch. 2; HP ch. 8]

## 8. Crossing a boundary

- **Pass only what the consumer needs.** Avoid stamp coupling: a field added "just in case" means a change to `state` breaks Wishlist, which only needed `name`. See the bandwidth numbers in `tradeoff-analysis.md` §5. [HP ch. 13; FoSA ch. 9]
- **Expect the bottleneck to move when you add a remote call.** Each call adds network and security latency, a failure mode, and a scaling dependency. If the logic behind the API is trivial, "the extra cost of an HTTP call is higher than the cost of executing the logic clientside". [SMT ch. 2]
- **Decide the business fallback when a dependency is down** (retry, circuit breaker, defer). "must be a conscious business decision". Mechanics → distributed-systems `resilience-patterns.md`. [SMT ch. 2]
- **Introduce a queue (pub/sub) when many producers talk to many consumers or a consumer's failure must not cascade.** It buffers only if the consumer has headroom: a producer at 50 rps and a consumer at 100 rps after a 5 s outage → 250 buffered events, +2.5 s to catch up. [SMT ch. 11]
- **Name the integration point's contract type** (strict vs loose): see `api-design.md` §8.

## 9. Enforcing boundaries

- **Enforce boundaries with the compiler and fitness functions, not discipline alone.** See `architecture-characteristics.md` §5 and the "Périphérique" anti-pattern: one infrastructure source tree lets controllers call repositories directly. [CA ch. 34; HP ch. 5]
- **Watch the hidden monoliths:** shared DB, coupled releases, one shared test environment. See `team-and-architecture.md` §4. "If your microservices must be deployed as a complete set in a specific order, please put them back in a monolith and save yourself some pain." [TT ch. 6; HP ch. 3]
