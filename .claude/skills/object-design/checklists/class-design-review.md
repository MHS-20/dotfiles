# Class design review

Run on every class, interface or hierarchy added or reshaped. Each "no" is fixed or named as an accepted trade-off.

**Roles and responsibilities**
- [ ] Each new/changed class has one role (service, entity, value, DTO, event, read model), and its mutability matches that role.
- [ ] Code requested by different actors (finance vs HR vs DBA) isn't in one class; code that always changes together isn't split.
- [ ] Behavior sits next to the data it uses (no feature envy, no data class whose rules live elsewhere), unless deliberately pluggable.

**Construction**
- [ ] Every required value is a constructor argument; the object can't exist invalid; related arguments are validated together.
- [ ] Constructors only validate and assign (no I/O, no calls on dependencies, no overridable calls).
- [ ] Services get dependencies by constructor injection: no locator, no optional dependency, no post-construction reconfiguration.
- [ ] Concrete wiring happens in the composition root; DI-framework annotations stay out of domain classes.

**Methods**
- [ ] Each public method is a query (one return type, no side effects) or a command (imperative, no return), with stated exceptions (ID generation, atomic ops).
- [ ] No getter exists only for a test or to let a client make the object's decision; no mutable internal is returned.
- [ ] Every modifier leaves the object valid and rejects forbidden state transitions.
- [ ] Absence is modeled deliberately (empty collection, correct null object, explicit unknown type, `Option`), not an ambiguous null or magic value.

**Abstractions and hierarchies**
- [ ] Every new interface marks a boundary, a volatile dependency, or a variation with real implementations; none exists "for later".
- [ ] Every subclass is substitutable: no override that throws or does nothing, no `instanceof` in clients.
- [ ] Inheritance is a behavioral type hierarchy, ≤ 2–3 levels, parents abstract, leaves final, fields private; otherwise composition.
- [ ] A type-code switch appears once (at the edge, creating objects) or is replaced by polymorphism, whichever matches what changes more.

**Patterns**
- [ ] Each pattern answers a named variation; its cost (extra objects, indirection, debugging) is accepted in the PR description.
- [ ] The pattern's known pitfalls are handled (see `patterns-catalog.md`: e.g. Observer notifies after state is consistent; Chain has a terminal handler; Composite rejects adding to leaves).

**Boundaries**
- [ ] Domain and use-case code import nothing from web, DB or framework packages; SQL lives in adapters.
- [ ] Entities and DB rows don't cross boundaries; DTOs/read models do, mapped in one place.
- [ ] Third-party APIs sit behind an adapter shaped by the application's needs.

**Change test**
- [ ] For the feature at hand: how many existing classes had to be opened? If many, is there a structure where the next similar feature is a new class?
