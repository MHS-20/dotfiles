# Object roles

Format: **Rule** → *Why* (the failure it prevents) →.

Contents: 1. The roles · 2. Objects vs data structures · 3. Rich vs anemic objects · 4. Value vs reference · 5. One real-world thing, how many objects?

## 1. The roles

| Role | It is one if… | Mutable? | Gets |
|---|---|---|---|
| **Service** (controller, application service, repository, listener, adapter) | it does work and can be called any number of times with the same behavior | No, neither from outside nor inside | dependencies + config via constructor; task data via method args |
| **Entity** | it has an identity (ID given at construction) and a lifecycle | Yes, only through command methods | values only, no services; records domain events |
| **Value object** | it wraps primitives with meaning and rules (`EmailAddress`, `Money`, `Quantity`) | No | values; validation in constructor; "attractor of useful behavior" |
| **DTO / command object** | it carries data across an edge (HTTP, queue, DB row, form) | Public read-only fields fine | primitives or nested DTOs; no invariants; may collect validation errors |
| **Event** | it records something that happened (`UserPasswordChanged`) | No | only the data a listener needs today |
| **Read model** | it answers one use case's query | No | all its data up front, straight from the data source |

- **Give every class exactly one of these roles.** *Why:* the rules conflict across roles (a DTO has public fields and no invariants; an entity must protect both), so a class with two roles breaks one set of rules.
- **Application services handle one use case per method, read like a recipe, and contain no infrastructure code.** *Why:* SQL or HTTP inside the use case ties it to a framework and makes it untestable without a database.
- **Services are an immutable object graph with a few entry points** (controllers, CLI commands, listeners). *Why:* a service that keeps state between calls behaves differently on the second call. A `Mailer` that remembers last call's recipients mails them again. Test: "Would it be possible to reinstantiate the service for every method call, and would it still show the same behavior?"
- **Move per-call state out of a service into a value passed as an argument** (`Recipients`). *Why:* same failure as above, and the value can hold its own invariant (no duplicate recipients).
- **Entities get values, not services.** If one operation needs a service, pass it to that method (`money.convert(exchangeRates, to)`), or pass in its result (`ExchangeRate`). Pick whichever keeps the behavior near the data without exposing internals. *Why:* injected services make entities impossible to build without a container and couple the domain to infrastructure.
- **Events carry only what a listener needs today.** *Why:* every field becomes a contract that listeners start depending on; "just in case" data can never be removed.
- *Special case:* GUIs, games and some frameworks need mutable services (listeners added at runtime). Allow it locally, but never let one object reconfigure another's behavior through public methods. *Why:* behavior then depends on the order in which unrelated code ran.

## 2. Objects vs data structures

- **Decide per type: an object (private data, public behavior) or a data structure (public data, no behavior).** *Why:* that is what tells readers whether Demeter applies and whether changes go inside the type or outside it. ORMs load data structures ("data mappers"); they don't produce objects.
- **Choose by which side is more volatile.** Data structures plus functions make new *operations* cheap and new *types* expensive. Objects plus polymorphism do the reverse. *Why:* a `Shape` hierarchy protects you from new shapes, but a new `renderDropShadow()` operation forces edits to every shape class. Enterprise schemas are stable while business rules change; an IDE's operations are stable while new languages (data) keep arriving. "We hide the volatile so that the changes don't affect the static."
- **No hybrids** (real behavior *and* public fields or setters). *Why:* they make adding a function and adding a type both hard: "the worst of both worlds".
- **Apply Demeter to objects, not to data structures**, and make the two easy to tell apart (data: public fields, no methods; objects: private fields). *Why:* `ctxt.options.scratchDir.absolutePath` on plain records is harmless. On objects it couples the caller to three internal structures.

## 3. Rich vs anemic objects

- **Move the behavior that uses a class's data into that class** (Move Method), then remove its setters and over-broad getters. *Why:* in a getter/setter-only class, the rules live in the clients and get duplicated there. When one copy changes, the others drift.
- **Expose the essence of the data, not its fields:** `Point.setCartesian(x, y)` sets both coordinates atomically and hides whether polar or cartesian is stored; `percentFuelRemaining()` replaces gallons + capacity getters. *Why:* per-field accessors leak the representation, so changing it breaks every client.
- **Write accessors by hand, only for clients that need them**, never generated for every field (IDE wizards, Lombok-style, metaprogramming, AI assistants). *Why:* generated accessors produce anemic classes by default and hand every field to every client.
- **Declare every attribute; enable strict mode against dynamic properties.** *Why:* an undeclared `nightmare.presentaton` typo silently creates a new field, and the bug only shows up at runtime.
- **Model only the behavior the system needs.** *Why:* models padded with "realistic" but unused detail are overdesign: more code to keep consistent, no benefit.
- *Special case:* a getter that matches a real responsibility is fine (`window.color()`); the smell is `getX()` for every field. The naming convention (`color()` vs `getColor()`) follows the language, so don't fight Java bean conventions in a Java codebase.
- *Special case:* separating data from behavior on purpose, so the behavior can change at runtime (Strategy, Visitor), is not feature envy.

## 4. Value vs reference

- **Make it a reference (entity) when changes must be visible to everyone holding it**: one program object per real-world thing (user, order). *Why:* copies of a changeable thing diverge; the price is lookup, identity and lifecycle management ("much harder to implement").
- **Make it a value when it never changes** (date, money, address, color). Many equal copies are then harmless. *Why:* no lifecycle to manage and safe to share across threads and machines. A *mutable* value forces you to update every copy.
- **Convert a reference to a value** when it is "too small and infrequently changed to justify managing its life cycle". *Why:* every reference needs lookup from storage and is awkward in memory and on distributed and parallel systems; for a small, stable thing that cost buys nothing.
- **Compare values by content (`equals`) and entities by identity (ID).** *Why:* two `Money(5, EUR)` are the same money. Two customers named "Jo Smith" are not the same customer.

## 5. One real-world thing, how many objects? (disagreement)

- *Clean Code Cookbook*: "Each domain object must be represented by a single object in the computable model and vice versa" (the bijection). Jane Doe modeled as two objects, competitor and judge, leads to inconsistencies: responsibilities assigned to one don't show in the other. Using the number `10` for both meters and inches is how units get mixed (Mars Climate Orbiter).
- *Clean Architecture* / *ODSG*: split one concept by who changes it (`PayCalculator`, `HourReporter`, `EmployeeSaver` over `EmployeeData`) and by use (a write model vs read models per use case).
- **Apply:** give each real-world entity one *identity* and one owner for each of its invariants (one `Person` with an ID, not two people). Give each concept a dedicated type (no bare `double` for meters). Several role- or use-case-specific classes over that identity are fine when they change for different reasons, but they must not each hold their own copy of mutable state.
