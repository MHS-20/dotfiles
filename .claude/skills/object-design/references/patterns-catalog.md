# Patterns catalog

Each pattern: *Why it exists* (the failure from its Motivation section), the problem it fits, its cost, its pitfalls, and what to use instead.

Contents: 1. Before you pick one · 2. Find a pattern by what varies · 3. Creational · 4. Structural · 5. Behavioral · 6. Beyond GoF (Null Object, Humble Object) · 7. Look-alikes

## 1. Before you pick one [GoF ch. 1, 29; ODSG ch. 7, 9; CCC ch. 19; CC2 ch. 13]

- **A pattern "should only be applied when the flexibility it affords is actually needed."** *Why:* patterns buy flexibility with indirection, which costs understanding and sometimes performance; unneeded flexibility is pure cost. [GoF ch. 1]
- **Name the aspect that varies and the change you expect** (e.g. new fine schemes arrive every month), then pick from section 2. *Why:* a pattern chosen without a named variation usually varies the wrong thing. [GoF ch. 1]
- **Wait for real cases**: generalize after about three, or when a concrete change request arrives. *Why:* an abstraction with one implementation is "premature classification" and is shaped by guesses. [ODSG ch. 7; CCC ch. 19; CC2 ch. 13]
- **Use patterns as refactoring targets too.** *Why:* you often see the pattern only after the code exists; "the pattern can still show you how to change it". [GoF ch. 29]
- **Be a critical consumer.** *Why:* patterns make trade-offs explicit precisely so you can argue with them; applying one uncritically imports costs you didn't weigh. [GoF ch. 29]
- **Name the pattern in reviews and docs** ("a Decorator around `FileLoader` for caching"). *Why:* otherwise readers reverse-engineer the intent from the class structure. [GoF ch. 29]
- **Name classes after their domain role, not the pattern** (`ImportNotifications`, not `ImportObserverImpl`). *Why:* the domain name survives a change of implementation. The disagreement and Apply line are in code-quality `design-patterns-when-not.md`.

## 2. Find a pattern by what varies [GoF ch. 1 Table 1.2, "Designing for Change"]

| Cause of redesign / what must vary | Patterns |
|---|---|
| Creating objects by naming a concrete class | Abstract Factory, Factory Method, Prototype |
| A hard-coded way to satisfy a request | Chain of Responsibility, Command |
| Platform (OS, window system, DB dialect) | Abstract Factory, Bridge |
| How an object is represented, stored, located | Abstract Factory, Bridge, Memento, Proxy |
| An algorithm | Builder, Iterator, Strategy, Template Method, Visitor |
| Tight coupling between classes | Abstract Factory, Bridge, Chain, Command, Facade, Mediator, Observer |
| Extending by subclassing (class explosion) | Bridge, Chain, Composite, Decorator, Observer, Strategy |
| A class you can't change | Adapter, Decorator, Visitor |

How much flexibility is worth depends on what you build: an application values maintainability and low coupling; a toolkit or framework must serve unknown callers and pays more for flexibility. [GoF ch. 1]

## 3. Creational

**Abstract Factory** [GoF ch. 4, 2] — *Why it exists:* widgets hard-coded for one look-and-feel make it "hard to change the look and feel later", and a Motif scroll bar can end up next to a PM button. *Problem:* a family of related products must be used together (one look-and-feel, one DB dialect). *Use when* the number and kinds of products stay constant and families differ. *Cost:* adding a new kind of product changes the factory interface and every factory. *Pitfalls:* a single `make(kind)` is extensible but loses type safety (clients downcast). Implement products via factory methods, or via prototypes to avoid one factory class per family; usually one factory instance per family. *Instead:* if vendor hierarchies have no common abstract products, AF "won't work": use Bridge.

**Builder** [GoF ch. 5; GCBC via code-quality] — *Why it exists:* the number of RTF conversions is open-ended; without builders, each new output format means editing the reader. *Problem:* build a complex object step by step, or one construction algorithm for several representations (RTF → ASCII/TeX/widget). *Pitfalls:* required values go in the builder's constructor so an incomplete product can't be built; build steps default to no-ops so concrete builders override only what they need; products usually share no base class. *Related:* often builds a Composite.

**Factory Method** [GoF ch. 6; RG Replace Constructor with Factory Method] — *Why it exists:* the framework "only knows about abstract classes, which it cannot instantiate". *Problem:* a class knows *when* to create but not *which* class (framework creating app documents). *Cost:* clients may subclass the creator just to pick a product. *Pitfalls:* never call it from the creator's constructor; a parameterized factory method (`create(kind)`) can be extended by overriding; generics avoid creator subclasses; "isn't necessary when the class that's instantiated never changes". *Also:* static factory methods return subclasses, cached instances, and read better.

**Prototype** [GoF ch. 7] — *Why it exists:* without it, a framework tool must be subclassed once per music object it creates, producing "lots of subclasses that differ only in the kind of music object they instantiate". *Problem:* classes chosen at runtime, or a few state combinations cloned instead of configured. *Cost:* every class needs a correct `clone`; hard with existing classes, non-copyable parts, or cycles. *Pitfalls:* decide shallow vs deep copy explicitly; clones usually need an `initialize(...)`; keep a registry when prototypes come and go.

**Singleton** [GoF ch. 8; CCC, GCBC, PP via code-quality] — *Why it exists:* a global variable gives access but "doesn't keep you from instantiating multiple objects". *Problem:* exactly one instance with a well-known access point. *Cost:* a global in disguise: hidden dependency, shared mutable state, hard to test. *Pitfalls:* relying on static initialization (order across modules is undefined, can't take runtime config); lazy init must be thread-safe. *Instead:* create one instance in the composition root and inject it; GoF itself notes the pattern makes it "easy to change your mind and allow more than one instance", which injection does better.

## 4. Structural

**Adapter** [GoF ch. 10; CC2 ch. 26] — *Why it exists:* you can't change the toolkit's `TextView` (no source), and it "shouldn't have to adopt domain-specific interfaces just to make one application work". *Problem:* an existing class's interface doesn't match what clients need (library, legacy, vendor). *Pitfalls:* adapt the *narrowest* interface that does the job; define the target interface from your application's needs, not the vendor's offering; adapted objects no longer pass as the adaptee. *Variants:* subclass, delegate object, or lambdas (pluggable adapters).

**Bridge** [GoF ch. 11, 2] — *Why it exists:* inheritance alone needs `XIconWindow` and `PMIconWindow` for every new window kind, and "makes client code platform-dependent". *Problem:* an abstraction and its implementation must vary independently (window API × window systems) and subclassing both explodes. Designed up front, unlike Adapter. *Pitfalls:* with one implementor, no abstract implementor class is needed; choose the implementor by parameter (list for small, hash table for large collections).

**Composite** [GoF ch. 12] — *Why it exists:* otherwise "code … must treat primitive and container objects differently" everywhere. *Problem:* part-whole trees treated uniformly. *Cost:* "overly general": the type system can't restrict which children are allowed; runtime checks. *Pitfalls:* decide **transparency vs safety** (child management on Component vs on Composite); adding to a leaf is probably a bug, so fail loudly; keep the invariant that "all children of a composite have as their parent the composite" if you keep parent links; cache child-derived data (bounding box) only with invalidation; a composite owns and frees its children unless leaves are immutable and shared.

**Decorator** [GoF ch. 13; ODSG ch. 9] — *Why it exists:* a border added by inheritance "is made statically. A client can't control how and when to decorate", and every combination needs its own subclass. *Problem:* add responsibilities (caching, logging, retries, metrics) around any implementation of one interface without subclassing. *Cost:* many small look-alike objects, harder to debug; don't rely on object identity. *Pitfalls:* the decorated interface must stay lightweight (interface, not data); one decoration → no abstract Decorator class. *Instead:* when the component is heavyweight, change its guts with Strategy rather than its skin.

**Facade** [GoF ch. 14; CA ch. 7, 24] — *Why it exists:* most compiler clients "merely want to compile some code" and shouldn't have to learn scanners and parsers. *Problem:* a simple default entry to a subsystem. *Pitfalls:* clients can still reach subsystem classes (that's intended, and also how backchannels creep in); a Facade doesn't invert dependencies: clients depend transitively on everything behind it. Configure it with subsystem objects (or make it abstract) to reduce coupling further.

**Flyweight** [GoF ch. 15] — *Why it exists:* one object per character means "hundreds of thousands of character objects … unacceptable run-time overhead". *Problem:* huge numbers of fine-grained objects dominate memory. *Use only when all hold:* many objects, high storage cost, most state can be made extrinsic, no reliance on identity. *Pitfalls:* clients get flyweights from a factory, never `new`; it saves nothing if extrinsic state is as varied as the objects. Measure first (→ **performance**).

**Proxy** [GoF ch. 16] — *Why it exists:* "opening a document should be fast", so the expensive images shouldn't all be created up front. *Problem:* control access: remote, virtual (lazy), protection, smart reference (ref counting, locking, copy-on-write). *Pitfalls:* same interface as the subject (a protection proxy may refuse some calls); a proxy that creates the subject must know its class; remote/lazy proxies hide latency and failure, so callers must still handle them.

## 5. Behavioral

**Chain of Responsibility** [GoF ch. 18] — *Why it exists:* the object that will answer a help request "isn't known explicitly" to the button that sent it. *Problem:* the handler isn't known in advance (middleware, help, event bubbling). *Cost:* "Receipt isn't guaranteed". *Pitfalls:* end the chain with a default handler or an explicit failure; reuse existing links (parent pointers) where they exist; request codes are open-ended but lose type safety.

**Command** [GoF ch. 19] — *Why it exists:* a toolkit's menu "can't implement the request explicitly … only applications that use the toolkit know" what it does. *Problem:* requests as objects: queue, schedule, log, undo/redo, replay after a crash. *Pitfalls:* decide how smart a command is (binds to a receiver vs does everything); undo needs the receiver, arguments and original values; copy a command before putting it in history; repeated undo/redo can drift ("hysteresis"), so store enough to restore exact state. *Related:* Composite = macro command; Memento for undo state.

**Interpreter** [GoF ch. 20] — *Why it exists:* rather than a custom algorithm for every string-matching need, express each pattern in a small language (regular expressions). *Problem:* a simple language evaluated repeatedly. *Use when* the grammar is simple and efficiency isn't critical; otherwise a parser generator / compiler. It doesn't cover parsing. Put operations in a Visitor if new ones keep coming.

**Iterator** [GoF ch. 21] — *Why it exists:* without it you "bloat the List interface with operations for different traversals" or expose the list's structure. *Problem:* traverse without exposing representation; several traversals at once. Usually built into the language: use it. *Pitfalls:* modifying a collection while iterating skips or repeats elements: use a robust iterator, collect changes and apply after, or iterate a snapshot; internal iterators (callbacks) are easier over trees; polymorphic iterators only when needed; a null iterator for leaves.

**Mediator** [GoF ch. 22] — *Why it exists:* when "every object ends up knowing about every other", the system "acts as though it were monolithic" (a dialog where an empty field disables a button and a list selection changes an entry field). *Problem:* many objects interacting in tangled many-to-many ways (dialog widgets). *Cost:* "can make the mediator itself a monolith". *Pitfalls:* one mediator → no abstract class; colleagues can notify it via Observer. *vs Facade:* Mediator is multidirectional and colleagues know it; Facade is one-way.

**Memento** [GoF ch. 23] — *Why it exists:* undo by reversing the operation fails ("slack in the connection" leaves objects elsewhere), and the public interface is "insufficient to allow precise reversal". *Problem:* snapshot and restore state (undo) without exposing internals. *Cost:* snapshots may be expensive; caretakers hold memory. *Pitfalls:* narrow interface to everyone but the originator; store increments when restore order is predictable.

**Observer** [GoF ch. 24; ODSG ch. 7, 9; PoSD via code-quality] — *Why it exists:* a spreadsheet and a chart over the same data must stay consistent without knowing about each other. *Problem:* dependents must update when a subject changes, without the subject knowing them. *Cost:* invisible control flow and update cascades; "a seemingly innocuous operation … may cause a cascade of updates". *Pitfalls:* notify only after the subject is consistent (a subclass calling an inherited notifying method notifies too early: notify last, in a template method); decide who triggers (every setter → many updates; client calls notify → forgotten); unsubscribe or reset on subject deletion (dangling references, leaks); push (send details; assumes what observers need) vs pull (observers query; more calls); subscribe to specific aspects; a change manager for complex graphs. Prefer a dedicated notification interface (`ImportNotifications.whenHeaderImported()`) over a generic `dispatch()` when each event has one kind of listener.

**State** [GoF ch. 25; RG Replace Type Code with State/Strategy] — *Why it exists:* `TCPConnection` behaves differently when Established, Listening or Closed, and every method repeats the state switch. See `state-and-absence.md` §3. *Pitfalls:* who owns transitions (context for fixed rules, states for flexible ones); table-driven alternative; create states on demand vs up front; stateless state objects can be shared (flyweights).

**Strategy** [GoF ch. 26, 2; CC2 ch. 13] — *Why it exists:* hard-wired line-breaking algorithms make clients "bigger and harder to maintain" and make it "difficult to add new algorithms". *Problem:* interchangeable algorithms chosen per context. *Cost:* clients must understand the options ("use … only when the variation in behavior is relevant to clients"); more objects. *Pitfalls:* pass the data the strategy needs (decoupled, may pass unused data) or the context (strategy pulls; tighter coupling); design strategy and context interfaces general enough that a new algorithm doesn't change them; keep shared strategies stateless; make the strategy optional with a default; compile-time strategy → generic parameter.

**Template Method** [GoF ch. 27; ODSG ch. 9] — *Why it exists:* a framework fixes the steps of `OpenDocument` while each application supplies `CanOpenDocument` and `DoCreateDocument`. See `inheritance-and-composition.md` §2 and §7. *Pitfalls:* mark hooks vs abstract steps; final template method; minimal primitives. *Instead:* Strategy/composition can do everything it does without inheritance.

**Visitor** [GoF ch. 28, 2; CC2 ch. 12] — *Why it exists:* type-checking mixed with pretty-printing in every AST node class, and "adding a new operation usually requires recompiling all of these classes". *Problem:* many unrelated operations over a stable set of element types (AST: type-check, optimize, print). *Ask first:* "Which class hierarchies change most often?" *Cost:* adding an element type changes every visitor; elements must expose enough state ("breaking encapsulation"). *Pitfalls:* decide who traverses (structure, visitor, or iterator). *Instead:* in languages with sealed types + exhaustive pattern matching, a function per operation does the same with less ceremony (reviewer judgment).

## 6. Beyond GoF

**Null Object** [RG Introduce Null Object; CCC ch. 15; GCBC via code-quality] — see `state-and-absence.md` §4: only when doing nothing is right for every caller; prefer a real empty instance to a new class.

**Humble Object** [CA ch. 23] — *Problem:* code that is hard to test (UI, DB, network, hardware) mixed with logic. *Use:* strip the hard part to the barest essence (a View that only copies strings and flags from a ViewModel; a gateway implementation that only runs SQL), and move all logic to a testable object (Presenter, interactor). Boundaries usually sit right at these splits.

**Method object** [CC2 ch. 2; RG Temporary Field] — a long algorithm with many locals becomes a class whose fields live for one invocation; the fix for "temporary fields" that are empty most of the time.

## 7. Look-alikes [GoF Related Patterns sections]

| Pair | Difference |
|---|---|
| Adapter vs Decorator vs Proxy | Adapter changes the interface; Decorator keeps it and adds responsibilities; Proxy keeps it and controls access |
| Adapter vs Bridge | Adapter fits existing classes after the fact; Bridge is designed up front to vary both sides |
| Decorator vs Strategy | Skin vs guts: decorator wraps from outside, transparent to the component; strategy is known to the component and can have its own narrow interface |
| Decorator vs Composite | A decorator is a one-child composite that adds responsibility, not aggregation |
| Strategy vs State | Strategy picks an algorithm; State represents the whole condition of the object and its transitions |
| Strategy vs Template Method | Delegation, whole algorithm, runtime vs inheritance, part of the algorithm, compile time |
| Facade vs Mediator | One-way simplification vs multidirectional coordination |
| Abstract Factory vs Builder | Families returned at once vs one complex product step by step |
| Factory Method vs Prototype | Subclass the creator vs clone an instance (no creator hierarchy, needs `initialize`) |
