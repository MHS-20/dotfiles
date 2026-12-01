---
name: object-design
description: "Design or review the object structure of code: which classes and objects exist, what each is responsible for, how they are constructed and wired, how they collaborate, and how they change. Covers services vs entities vs value objects vs DTOs, constructors and dependency injection, query/command methods, immutability and state, SOLID, inheritance vs composition, polymorphism vs switch, null modeling, the 23 GoF design patterns with their costs, layers and boundaries (dependency rule, adapters, read/write models). Use when adding or reshaping classes, interfaces or hierarchies, choosing or reviewing a design pattern, applying or questioning SOLID, deciding where behavior belongs, or reviewing a diff for object-design problems. Not for line-level code style (code-quality), refactoring mechanics (refactoring), test design (testing), or system/service architecture (design-decisions, distributed-systems)."
---

# Object Design

The standard in one sentence: **give each object one clear role, let it be created only in a valid state, make it hide its data behind behavior that clients need, and wire objects so the parts that change often depend on the parts that change rarely, never the reverse.** [ODSG ch. 2–4; CA ch. 8, 11]

Everyday short forms of these rules live in **code-quality** (`objects-and-data.md`, `dependencies-and-coupling.md`, `design-patterns-when-not.md`). This skill holds the depth: the roles, the trade-offs, the special cases and the full pattern catalog.

## When this applies

- Adding a class, interface, hierarchy or module boundary; splitting or merging classes.
- Choosing a design pattern, or reviewing one someone added.
- Deciding where a piece of behavior belongs, or how objects get their dependencies.
- Reviewing a diff whose risk is in its structure (new abstractions, inheritance, a growing switch, getters added "for the UI").

Not for: naming, function length, comments, error-handling style (**code-quality**); the step-by-step mechanics of moving code safely (**refactoring**); how to test (**testing**); service decomposition, data consistency across services (**distributed-systems**); architecture decisions and ADRs (**design-decisions**).

## Core rules

1. **Know the role of every object.** Services (do work; created once, immutable), entities (identity + lifecycle; mutable through commands), value objects (immutable, wrap primitives with meaning), DTOs (data at the edges, no invariants), events, read models. Rules differ by role; a class that mixes roles is a hybrid. [ODSG ch. 2, 4, 10; CC2 ch. 12]
2. **Objects are valid from birth to death.** Constructors take every required value, validate (together when related) and only assign. Every modifier keeps the object valid and checks that the state transition is allowed. [ODSG ch. 2–4; CCC ch. 3; CCo ch. 6]
3. **Inject dependencies through the constructor; pass task data as method arguments.** No service locators, no optional dependencies (use a null implementation), no setters that reconfigure a service after creation. [ODSG ch. 2, 7]
4. **Expose behavior, not data.** Add a getter only when a non-test client needs the information; prefer a smarter query or moving the decision into the object (tell, don't ask). Never return a mutable internal. [CC2 ch. 12; ODSG ch. 6; CCC ch. 3; RG Feature Envy]
5. **Separate queries from commands.** Queries return one type and change nothing; commands are imperative, return nothing, and push secondary effects to events. [ODSG ch. 6–7]
6. **Immutable unless it models change.** Services and values are immutable; entities change only through command methods; modifiers on values return a valid new copy. [ODSG ch. 4; CCC ch. 3; RG Change Reference to Value]
7. **SRP means one actor, not one method.** Separate code that different people ask to change for different reasons; don't split code that always changes together. [CA ch. 7; CC2 ch. 13, 19]
8. **Depend on abstractions only where something is volatile or crosses a boundary.** Domain objects stay concrete; repositories, external services, clocks and frameworks get an interface named after what the application needs. [CA ch. 11; CC2 ch. 19, 26; ODSG ch. 6, 10]
9. **Subtypes must be substitutable.** If a client would need an `if` to tell a subtype apart, it isn't a subtype: use composition. [CA ch. 9; CC2 ch. 19; CCo ch. 6; RG Refused Bequest]
10. **Prefer composition; inherit only for a real type hierarchy.** Classes final by default, data private, parents abstract, shallow trees, no subclassing just to reuse code or to change a framework's behavior. [GoF ch. 1; ODSG ch. 9; CCC ch. 19; CCo ch. 6]
11. **Choose polymorphism or a switch by what changes more often.** New types → polymorphism, created by one switch at the edge. New operations over stable types → functions over data, or Visitor. [CC2 ch. 12; GoF ch. 2, 28; RG Switch Statements]
12. **Model absence on purpose.** An empty collection, a null object that is correct for every caller, a real "unknown" object, or an `Option`; never an ambiguous null or a magic value. [CCC ch. 15; RG Introduce Null Object; GCBC ch. 6]
13. **A pattern needs a named problem and an accepted cost.** Name the aspect that varies and the cost the pattern adds (indirection, more objects, harder debugging); generalize after about three real cases. [GoF ch. 1; ODSG ch. 7, 9; CCC ch. 19; SGS ch. 9]
14. **Dependencies point inward, toward business rules.** Entities know nothing of use cases; use cases know nothing of web, database or framework; simple data structures cross boundaries, never entities or DB rows. [CA ch. 20, 22; ODSG ch. 8, 10]
15. **Change structure, not code.** Extend behavior by adding or swapping objects (a new strategy, a decorator, a listener) rather than editing or subclassing existing classes; count how many existing classes each feature forced you to open. [ODSG ch. 9; CC2 ch. 13; CA ch. 8]

Where the books disagree (DIP strictness, bijection vs role-specific models, DTOs, empty hooks, inheritance depth thresholds), the reference files state both sides and an **Apply** line.

## Workflow

1. **Name the roles.** For each class you add or touch, say which role it plays (rule 1). If one class plays two roles, split it or say why not.
2. **Find the axis of change.** Ask who requests changes to this code and what will vary (new types? new operations? new providers?). That decides SRP splits, polymorphism vs switch, and where an interface goes. [CA ch. 7; GoF ch. 1 "Designing for Change"]
3. **Design construction and wiring.** Constructor arguments, named constructors, where objects get created (one composition root / `main`). [CA ch. 26; ODSG ch. 2–3]
4. **Design the methods** as queries or commands, with domain names and specific types.
5. **Pick a pattern only now**, from `references/patterns-catalog.md`, by the problem it solves; read its pitfalls.
6. **Check** with `checklists/class-design-review.md` before reporting done or approving a diff.
7. **Report** the design choice in a few words plus the trade-off accepted (e.g. "Strategy for fee schemes: one more interface, no edits to `Holding` when schemes change").

## References (load on demand)

| Topic | File |
|---|---|
| Object roles: services, entities, values, DTOs, events, read models; objects vs data structures; anemic vs rich; value vs reference | `references/object-roles.md` |
| Constructors, named constructors, dependency injection, factories, composition root | `references/construction-and-dependencies.md` |
| Methods: queries, commands, method template, exceptions, tell-don't-ask, Demeter, getters, equality | `references/methods-queries-commands.md` |
| Immutability, modifiers, entity state and transitions, modeling absence (null) | `references/state-and-absence.md` |
| SOLID: what each principle says, failure symptoms, when not | `references/solid.md` |
| Inheritance vs composition, hierarchies, polymorphism vs switch, type checks | `references/inheritance-and-composition.md` |
| All GoF patterns plus Null Object and Humble Object: problem → pattern → cost → pitfalls | `references/patterns-catalog.md` |
| Layers, dependency rule, boundaries, adapters, read/write models, frameworks | `references/boundaries-and-layers.md` |
| Review checklist | `checklists/class-design-review.md` |
| Good/bad pairs | `examples/good-bad.md` |

## Related skills

- **code-quality**: the everyday bar on every change; its short forms point here for depth.
- **code-review**: the review report; use this skill's checklist for the design section.
- **refactoring**: mechanics for Move Method, Replace Conditional with Polymorphism, Replace Inheritance with Delegation, etc.
- **testing** (`references/mocks-and-test-doubles.md`): depth on stubs for queries, mocks for commands, testing through public behavior.
- **design-decisions**: component and service boundaries, granularity, data ownership, API contracts, trade-off analysis, design docs and ADRs.
- **distributed-systems**: sagas, consistency, messaging, service decomposition mechanics (aggregates as the unit of ownership: `references/service-decomposition.md` §4).

Sources and chapter mapping: `sources.md`. Change history: `CHANGELOG.md`.
