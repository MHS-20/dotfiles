# State, immutability and absence

Format: **Rule** → *Why* (the failure it prevents) →.

Contents: 1. Immutable by default · 2. Modifiers · 3. Entity state and transitions · 4. Modeling absence

## 1. Immutable by default

- **By default, services are immutable, entities are mutable, and everything else is immutable.** *Why:* "It'll always be safe to keep a reference to an immutable object". An `Appointment.time()` that returns a mutable time, which a reminder calculation then shifts back an hour, moves the appointment itself.
- **Make it impossible to drop the result of a value "modification"** (must-use return annotations, linters). *Why:* `year.next()` does nothing unless the result is stored, and the bug is silent.
- **No setters on domain objects:** state changes through a method whose purpose is that change (`order.cancel()`, `payment.defer(date)`). *Why:* setters scatter the invariant checks across every caller and let one caller change an object's essence under everyone else.
- **Copy or wrap mutable third-party types that can leave a method** (`java.util.Date`); live with them when they can't escape (a query builder inside a repository). *Why:* a shared mutable library object reintroduces exactly the aliasing bug above.
- *Special case:* UIs, games and frameworks may force mutability; keep it local.

## 2. Modifiers

- **Give a mutable object's modifiers command names (imperative, void), and an immutable object's modifiers declarative names that return a copy.** Template: "I want this …, but …" → `toTheLeft(4)`, `withHeader(h)`, `multipliedBy(n)`. *Why:* `moveLeft()` returning a value reads as a mutation, so callers discard the result.
- **Prefer domain modifiers to setter-like ones:** `position.toTheLeft(4)` rather than `position.withX(position.x() - 4)`. *Why:* the setter-like form makes every client do the arithmetic, and some will get it wrong.
- **Make every modifier produce a valid object:** assert its arguments (a distance traveled can't decrease) and go through the constructor rather than a raw clone. *Why:* `Range.withMinimum()` that clones and skips the "max > min" check is the classic bug.
- **No fluent interface on mutable objects.** *Why:* if `queryBuilder.where(...)` mutates and returns `this`, reusing an intermediate stage corrupts both queries. Fluent interfaces are safe when each call returns a new immutable object.

## 3. Entity state and transitions

- **Check in every command that the requested transition is valid** (a delivered order can't be cancelled: `CanNotCancelOrder`); a repeated idempotent command (cancel twice) can simply be ignored. *Why:* otherwise invalid histories become possible, like a refund for a delivered and cancelled order.
- **Record domain events inside the entity** (`PlayerMoved`) and expose them, instead of adding getters for every field. *Why:* tests and listeners need to know what changed, and events tell them without exposing internals.
- **Choose the state model by how state is used:**
  - a few states with the rules in one place → an enum field plus a transition check in each command;
  - the same multi-branch conditional on state in several operations, or states with their own behavior → **State** objects. *Why:* `TCPConnection` behaves differently when Established, Listening or Closed, and every method repeating that switch is one more place to miss a new state. The context decides transitions when the criteria are fixed; the state objects decide when the criteria are flexible, at the cost of dependencies between state classes;
  - many states and inputs whose transitions should change as data → a **transition table**. *Why:* the rules change without a code change; *cost:* harder to attach actions to transitions, and less explicit;
  - a type code that changes during the object's lifetime → State/Strategy, never subclasses. *Why:* an object can't change its class;
  - *option:* model state as membership in collections (`pendingOrders`, `confirmedOrders`) when the domain thinks in sets. Not for incidental attributes like a widget's color.
- **Don't use the State pattern for a simple flag.** *Why:* "many extra (and unneeded) classes".

## 4. Modeling absence

Null means too many things (absent, undefined, an error), and it "is not polymorphic with real objects", so every use is a possible null-pointer exception. Pick a model deliberately:

| Situation | Model |
|---|---|
| Zero or more items | An empty collection. An optional attribute can be a collection of 0..1 when that reads naturally |
| Absence has a correct do-nothing behavior for *every* caller (no logger, no discount, a leaf with no children) | A null object: `NullLogger`, `NullIterator`, a context with no strategy falling back to default behavior |
| A real instance can behave as empty | A real instance (`new Address("", "", "")`, zero `Money`) instead of a new `NullX` class; never a global or singleton null instance |
| "Unknown" is a domain state with its own rules | An explicit type (`UnknownLocation`, whose `distanceTo` throws), never a magic value |
| The caller must decide what absence means | An `Option`/`Optional`/nullable type in the signature, plus `find…` naming |
| The caller expects it to exist | Throw (`getById`) |

- **Never use a magic value for "missing".** *Why:* coordinates 0,0 ("Null Island") pass every check and put people in the Atlantic; the error surfaces far from its cause.
- **Don't use a null object when doing nothing is wrong for some caller.** *Why:* an empty card-transaction ID passes silently and corrupts accounting.
- **Don't create a null-object class per type by reflex.** *Why:* each one is another class to maintain and can duplicate behavior; "Don't abuse design patterns, including the null object pattern."
- *Disagreement:* CCC says "remove all nulls … never need optionals" and calls optional chaining "the bad". GCBC and ODSG use the language's null safety and `Optional` as the normal signal of absence. **Apply:** use the type system (`Option`, non-null types) at boundaries and wherever the caller must decide. Use null objects or empty collections where one behavior fits every caller. Avoid long `?.` chains, which usually hide a Demeter problem.
