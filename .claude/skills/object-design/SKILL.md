---
name: object-design
description: "Use when adding or reshaping classes, interfaces or hierarchies, deciding where behavior belongs, wiring dependencies, choosing or reviewing a design pattern, applying or questioning SOLID, or reviewing a diff for object-design problems."
---

# Object Design

The standard in one sentence: **give each object one clear role, let it be created only in a valid state, make it hide its data behind behavior that clients need, and wire objects so the parts that change often depend on the parts that change rarely, never the reverse.**

Everyday short forms of these rules live in **code-quality** (`objects-and-data.md`, `dependencies-and-coupling.md`, `design-patterns-when-not.md`). This skill holds the depth: the roles, the trade-offs, the special cases and the full pattern catalog.

## When this applies

- Adding a class, interface, hierarchy or module boundary; splitting or merging classes.
- Choosing a design pattern, or reviewing one someone added.
- Deciding where a piece of behavior belongs, or how objects get their dependencies.
- Reviewing a diff whose risk is in its structure (new abstractions, inheritance, a growing switch, getters added "for the UI").

Not for: naming, function length, comments, error-handling style (**code-quality**); the step-by-step mechanics of moving code safely (**refactoring**); how to test (**testing**); service decomposition, data consistency across services (**distributed-systems**); architecture decisions and ADRs (**design-decisions**).

## Core rules

1. **Know the role of every object.** Services (do work; created once, immutable), entities (identity + lifecycle; mutable through commands), value objects (immutable, wrap primitives with meaning), DTOs (data at the edges, no invariants), events, read models. Rules differ by role; a class that mixes roles is a hybrid.
2. **Objects are valid from birth to death.** Constructors take every required value, validate (together when related) and only assign. Every modifier keeps the object valid and checks that the state transition is allowed.
3. **Inject dependencies through the constructor; pass task data as method arguments.** No service locators, no optional dependencies (use a null implementation), no setters that reconfigure a service after creation.
4. **Expose behavior, not data.** Add a getter only when a non-test client needs the information; prefer a smarter query or moving the decision into the object (tell, don't ask). Never return a mutable internal.
5. **Separate queries from commands.** Queries return one type and change nothing; commands are imperative, return nothing, and push secondary effects to events.
6. **Immutable unless it models change.** Services and values are immutable; entities change only through command methods; modifiers on values return a valid new copy.
7. **SRP means one actor, not one method.** Separate code that different people ask to change for different reasons; don't split code that always changes together.
8. **Depend on abstractions only where something is volatile or crosses a boundary.** Domain objects stay concrete; repositories, external services, clocks and frameworks get an interface named after what the application needs.
9. **Subtypes must be substitutable.** If a client would need an `if` to tell a subtype apart, it isn't a subtype: use composition.
10. **Prefer composition; inherit only for a real type hierarchy.** Classes final by default, data private, parents abstract, shallow trees, no subclassing just to reuse code or to change a framework's behavior.
11. **Choose polymorphism or a switch by what changes more often.** New types → polymorphism, created by one switch at the edge. New operations over stable types → functions over data, or Visitor.
12. **Model absence on purpose.** An empty collection, a null object that is correct for every caller, a real "unknown" object, or an `Option`; never an ambiguous null or a magic value.
13. **A pattern needs a named problem and an accepted cost.** Name the aspect that varies and the cost the pattern adds (indirection, more objects, harder debugging); generalize after about three real cases.
14. **Dependencies point inward, toward business rules.** Entities know nothing of use cases; use cases know nothing of web, database or framework; simple data structures cross boundaries, never entities or DB rows.
15. **Change structure, not code.** Extend behavior by adding or swapping objects (a new strategy, a decorator, a listener) rather than editing or subclassing existing classes; count how many existing classes each feature forced you to open.

Where the guidance conflicts (DIP strictness, bijection vs role-specific models, DTOs, empty hooks, inheritance depth thresholds), the reference files state both sides and an **Apply** line.

## Workflow

1. **Name the roles.** For each class you add or touch, say which role it plays (rule 1). If one class plays two roles, split it or say why not.
2. **Find the axis of change.** Ask who requests changes to this code and what will vary (new types? new operations? new providers?). That decides SRP splits, polymorphism vs switch, and where an interface goes.
3. **Design construction and wiring.** Constructor arguments, named constructors, where objects get created (one composition root / `main`).
4. **Design the methods** as queries or commands, with domain names and specific types.
5. **Pick a pattern only now**, from `references/patterns-catalog.md`, by the problem it solves; read its pitfalls.
6. **Keep the change to what the task needs.** Reshape only the code the new behavior touches. When a rule moves into an object, every existing caller must behave as before; if one would change, keep its extra condition at the call site, or ask first.
7. **Check** with `checklists/class-design-review.md` before reporting done or approving a diff.
8. **Report** the design choice in a few words plus the trade-off accepted (e.g. "Strategy for fee schemes: one more interface, no edits to `Holding` when schemes change"). Answer the question asked; put anything else you noticed in one line, or leave it out. Don't draft a message or reply for someone else unless asked.

## References (load on demand)

Open only what the task needs: usually one or two files, none when this file is enough. When a pointer names a section (§), find its heading with Grep and read only that part. Do the same in any other long file; read a short one whole.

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

