# Boundaries and layers

Object-level structure only. Component and service boundaries, component principles (REP/CCP/CRP, ADP/SDP/SAP), monolith vs services and data ownership → **design-decisions** `references/modularity-and-boundaries.md`; distributed mechanics → **distributed-systems** (once built).

Format: **Rule** → *Why* (the failure it prevents) → [source].

Contents: 1. The dependency rule · 2. Layers and roles · 3. What crosses a boundary · 4. Read and write models · 5. Third-party code and frameworks · 6. Which objects get interfaces · 7. Partial boundaries

## 1. The dependency rule [CA ch. 5, 8, 20, 22]

- **Point source-code dependencies inward, toward higher-level policy.** Nothing in an inner layer names anything in an outer one: no class, function, data format or framework type. *Why:* otherwise a UI tweak or a database migration forces edits to, and redeploys of, the business rules. [CA ch. 22]
- **Entities know nothing of use cases; use cases know nothing of the UI, the database or frameworks.** *Why:* only then can the business rules be tested "without the UI, database, web server, or any other external element". [CA ch. 20–22]
- **Invert any dependency that would point outward** with an interface owned by the inner layer and implemented outside (the use case calls an output port; the presenter implements it). *Why:* the flow of control has to go outward (use case → presenter), while the source dependency must not. Polymorphism lets you point it either way. [CA ch. 5, 22]
- **Keep the direction rule even when the number of layers differs.** *Why:* the circles "are intended to be schematic"; the rule is what protects the core. [CA ch. 22]

## 2. Layers and roles [ODSG ch. 10; CA ch. 21–23]

| Layer | Contains | Depends on |
|---|---|---|
| Infrastructure / adapters | Controllers, CLI handlers, repository and gateway implementations, presenters/views, framework glue | Application, domain |
| Application | Application services (use cases), command DTOs, read models and their repository interfaces, event listeners | Domain |
| Domain | Entities, value objects, domain events, write-model repository interfaces | Nothing outward |

- **Keep all SQL in the adapter layer**, behind repository or gateway interfaces that offer the queries the application needs. *Why:* SQL in use cases ties business rules to one database and makes every test need it. [CA ch. 22–23]
- **Keep the application layer free of framework and database code.** *Why:* it then survives a framework or database switch, and its tests need no database. [ODSG ch. 10; CA ch. 21]
- **Name top-level packages after the domain and its use cases, not the framework** (not just `controllers/` and `models/`). *Why:* a newcomer should see a health care system in the top-level structure, not Rails or Spring; framework-shaped structure invites framework-shaped design. [CA ch. 21]
- *Disagreement on ceremony:* CA draws input/output boundaries, interactors and presenters for every use case; ODSG has controllers call application services directly. **Apply:** the dependency direction is non-negotiable. Use the full port/presenter ceremony only where several delivery mechanisms or heavy UI logic justify it.

## 3. What crosses a boundary [CA ch. 20, 22–23; ODSG ch. 3]

- **Pass simple, isolated data structures across boundaries** (DTOs, records, plain arguments), shaped for the inner layer. Never pass entities outward or database rows inward. *Why:* passing an entity or a row "would force an inner circle to know something about an outer circle"; a new UI field then changes the entity. [CA ch. 22]
- **Request and response models never reference entities.** *Why:* "they will change for very different reasons"; linking them produces "lots of tramp data, and lots of conditionals". [CA ch. 20]
- **Map at the boundary, in one place:** DTO → validated domain objects on the way in; entity → response DTO or view model on the way out. Presenters format dates, money and flags into strings and booleans so the view does nothing. *Why:* mapping scattered through the code duplicates the translation, and formatting logic in the view can't be unit-tested. [CA ch. 22–23]
- **Validate DTOs to collect all user errors at once; domain objects then fail fast on anything still wrong.** *Why:* users get the full list in one go, and invalid data still can't reach the domain. [ODSG ch. 3]

## 4. Read and write models [ODSG ch. 8]

- **Never hand a mutable entity to a client that isn't allowed to change it; give it a read model.** *Why:* "Even if the client doesn't modify it today, one day it might."
- **Build one read model per use case** (`StockReport`, `PurchaseOrderForStockReport`), with all its data up front. *Why:* a general-purpose read model grows getters for every screen and couples the screens to each other.
- **Build read models either directly from the data source or from domain events.** A single query is simple and fast, but weaker when raw data needs the domain's interpretation. Events give fast reads but "more moving parts": failed listeners need replays and tooling. Event sourcing is not required for either. *Why:* the trade-off decides the operational cost you take on.
- **Allow query methods on the write model** when its own clients need them to decide what to do. *Why:* the split is about not leaking mutability, not about banning every query.
- Consistency across services and CQRS at system scale → **distributed-systems** (`transactions-and-consistency.md`, `service-communication.md` §6).

## 5. Third-party code and frameworks [CC2 ch. 26; CA ch. 32; ODSG ch. 9]

- **Wrap each vendor or library behind an adapter you own**, referenced from very few places, exposing only what you use, with low-complexity code inside. Shape its interface around the application's needs (`broadcast`, `handleReply`), not the vendor's offering. *Why:* swapping a vendor that gets bought or dropped then touches only the adapter; in the book's IoT example, a vendor without broadcast only made the adapter thicker. [CC2 ch. 26]
- **When the other side doesn't exist yet, write "the interface we wished we had"** (`Transmitter.transmit(frequency, stream)`), work against a fake, and adapt to the real API later. *Why:* you aren't blocked, and the client code stays readable. Hardware abstraction layers "usually are not all that abstract from the application perspective". [CC2 ch. 26]
- **Cover each third-party boundary with learning and boundary tests** that call the API the way production does, and rerun them on every upgrade (→ **testing**). *Why:* the vendor will change behavior to meet its own needs; without the tests "we might be tempted to stay with the old version longer than we should". [CC2 ch. 26]
- **Don't marry the framework:** keep it in the outer layer, derive proxies there instead of having business objects extend its base classes, and wire with the DI framework only in `main`. *Why:* the commitment is one-sided. The framework may evolve in directions that don't help you, drop features you use, or be outgrown, and once it is in your entities "that framework isn't coming back out". Some frameworks you must marry (the standard library, the STL), but make it a decision. [CA ch. 32]
- **Don't extend framework classes to change their behavior; use their published public API.** *Why:* subclassing ties you to internals the framework is free to change. [ODSG ch. 9]

## 6. Which objects get interfaces [ODSG ch. 10; CA ch. 11; CC2 ch. 19]

- **Give an interface plus implementation to:** repositories, gateways, anything that reaches outside the application (network, filesystem, clock, queue, external API), and outputs from an inner layer to an outer one. *Why:* these are volatile, slow or nondeterministic, so they must be swappable for tests and for change.
- **Keep these concrete:** controllers, application services, entities, value objects, read models, DTOs. *Why:* an interface with one implementation inside the domain adds indirection with no second case to justify it.
- Full reasoning and the CA-vs-ODSG disagreement: `solid.md`, DIP section.

## 7. Partial boundaries [CA ch. 24]

- **Decide explicitly whether a boundary is full, partial, or absent.** *Why:* a full boundary (reciprocal interfaces, separate input/output data, separately deployable) "takes a lot of work" to build and maintain; YAGNI argues for none until it's needed.
- **Cheaper placeholders:** the same structure inside one deployable ("skip the last step"), a one-directional Strategy-style interface, or a Facade (which doesn't even invert the dependency).
- **If you keep a partial boundary, enforce its direction** with module visibility or an architecture test (reviewer judgment). *Why:* partial boundaries decay. With nothing but "the diligence and discipline of the developers" to stop backchannels, FitNesse's never-needed web/wiki split rotted until separating the two again was "a chore".
