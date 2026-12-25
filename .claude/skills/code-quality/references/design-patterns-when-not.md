# Design patterns: when, and when not

Short form. Full catalog (all 23 GoF patterns with implementation pitfalls, look-alikes, Null Object, Humble Object): **object-design** `references/patterns-catalog.md`.

A pattern is a known solution to a recurring problem. State the problem first; name the pattern second. Patterns help consistency because readers recognize them, but applying one where it doesn't fit adds complexity.

## When not to

- **The flexibility isn't needed yet.** Patterns buy variability with extra indirection, which complicates the design and can cost performance; apply one "only when the flexibility it affords is actually needed". Composition-heavy, highly parameterized designs are harder to understand than static ones: use delegation only where it simplifies more than it complicates.

- **One real use case** and the pattern adds more code than it removes.
- **Speculative flexibility**: a Strategy with one strategy, a Factory with one product, an interface with one implementation and no test seam. Exception: an interface a framework requires, or one modelling a real protocol.
- **To look sophisticated.** Over-use of patterns is a recognized trend that adds classes without adding depth (classitis).
- **Singleton** almost never: it is global state with a nice name. Pass the dependency explicitly.
- **Factory Method as the default way to create objects** isn't necessary when the instantiated class never changes.
- **Deep inheritance hierarchies** (Template Method chains): prefer composition. Program to an interface, and favor object composition over class inheritance. If you do use Template Method, mark which steps are hooks (optional) and which are abstract (required), instead of overrides that must remember to call `super`.
- **Decorators** that only forward most methods are shallow; consider adding the behavior to the class or merging.

## When to, by problem

| Problem | Pattern |
|---|---|
| The same `switch` on a type in several places; new types keep arriving | Polymorphism (Strategy / State), created by one factory at the edge |
| Several interchangeable algorithms chosen at runtime | Strategy; only when the variation matters to clients (they must understand the options), and keep strategies stateless so they can be shared |
| Behavior depends on an internal state with transitions | State machine / State: the same multi-branch conditional on state in several operations; makes transitions explicit |
| Creation logic varies by concrete type or config | Factory |
| Complex object with many optional parts | Builder with required values in its constructor, or named/keyword arguments |
| Modified copy of an immutable value | Copy-on-write `withX()` methods |
| Object valid only after a setup sequence | Private constructor + static factory that returns only valid instances |
| Incompatible interface from a library or legacy code | Adapter (object adapter by composition; adapted objects no longer pass as the adaptee) |
| Add behavior around an object without changing it | Decorator (if it adds real depth; don't rely on object identity, and many look-alike small objects are hard to debug): caching, logging, retries, env-variable substitution wrapped around any implementation of one interface |
| Hide a complex subsystem behind one simple entry | Facade (a deep module); clients that need more can still reach the subsystem |
| Control or defer access (lazy, remote, cached) | Proxy |
| Notify listeners of changes | Observer (beware invisible control flow and update cascades: an innocent change can trigger expensive chains); a dedicated notifications interface (`ImportNotifications.whenHeaderImported()`) when a generic `dispatch()` hides too much |
| Actions as data: undo, queues, retries, a replayable change log | Command |
| A request passed through a series of handlers | Chain of Responsibility / middleware; receipt isn't guaranteed, so end the chain with a default handler or an explicit failure |
| Tree of parts and wholes treated uniformly | Composite (the type system can no longer restrict which children are allowed: runtime checks) |
| A family of related objects that must be used together (one look-and-feel, one DB dialect) | Abstract Factory (adding a new kind of product changes every factory) |
| New operations over a stable set of types (ASTs, compilers) | Visitor; not if element types change often, and it forces public access to element state |
| Many objects talking to each other in tangled ways | Mediator, watching that the mediator doesn't become the monolith |
| Very many fine-grained objects dominate memory | Flyweight, only with measured storage cost and no reliance on identity |
| Save and restore an object's state (undo) without exposing internals | Memento (snapshots can be expensive) |
| Absent value with real default behavior | Null Object, only if the do-nothing behavior is correct for every caller (an empty collection usually is; a zero-size object or empty ID is not) |

## If you use one

- Make the reasoning visible where it's introduced (a short comment or the status update): "Strategy here so pricing rules can change without touching checkout". *Disagreement:* recognizable patterns help readers, so many codebases put the pattern in the name (`PricingStrategy`); *Clean Code Cookbook* names classes after the domain concept instead (`FileSystem`, not `FileTreeComposite`). **Apply:** domain name for the class; the pattern name in a role suffix only where the codebase already does so, or in the comment.
- Implement it the way the codebase already does, if it already uses the pattern.
