# Methods: queries, commands, collaboration

Format: **Rule** → *Why* (the failure it prevents) →.

Contents: 1. Method template · 2. Queries · 3. Commands · 4. Exceptions · 5. Tell, don't ask; Demeter; getters · 6. Equality and binary methods

## 1. Method template

`[precondition checks] → [failure scenarios] → [happy path] → [postcondition checks] → [return]`

- **Check preconditions first, or better, replace a check with a type** (an `EmailAddress` parameter instead of a string plus a check). Still check for null where the language allows it. *Why:* a type check runs at compile time and can't be forgotten; an assertion runs only when it is reached.
- **Throw a runtime exception for failures you can't rule out in advance** (record not found, mail bounced), and let lower-level exceptions bubble up to a handler that can act. *Why:* catching where you can't act hides the failure from the code that could recover.
- **Add postcondition checks only where types and tests can't guarantee the result** (legacy code with implicit conversions). *Why:* everywhere else they repeat the method and add noise.
- **Return as soon as you know the result.** *Why:* code after the answer only adds paths a reader has to rule out.

## 2. Queries

- **A query returns information and changes nothing observable.** Split `increment()`-that-returns into a command plus a query, or make the object immutable (`incremented()`). *Why:* "the object changes even if you just want to look at it"; logging or debugging the value then changes behavior.
- **Give each query one return type.** For a result that may be missing, throw if the caller expects the thing to exist (`getById()`), or return an empty list, a null object or an `Option`. Signal it in the name: `find…` may return nothing, `get…` throws. *Why:* a `string|false` or nullable return makes every caller branch, and the caller who forgets crashes far from the cause. Wrap a legacy `findOneByType()` that returns null in a `getOneByType()` that throws.
- **Give each question clients ask its own query method and return type** (`exchangeRateFor(from, to): ExchangeRate`). *Why:* raw HTTP plus JSON parsing at each call site duplicates the protocol and can't be stubbed.
- **Put queries that cross a system boundary behind an interface with a domain name** (`ExchangeRates`), not an `HttpClient` interface. *Why:* an interface named after the technology still leaks it, so the implementation can't be swapped without touching clients. Not every question needs a service: first try a better variable name or a private method, and introduce a class only when it grows, needs its own tests, or crosses a boundary.
- **Give repository and gateway interfaces the queries the application needs** (`lastNamesOfUsersWhoLoggedInAfter(date)`), with no SQL above the adapter. *Why:* SQL in use cases ties business rules to the database and forces database tests.
- **Queries call queries, never commands.** *Special case:* `nextIdentity()` and atomic operations (pop, compare-and-set) combine the two. *Why:* splitting those races under concurrency.
- **Test queries with stubs; never assert how often a query was called** (→ **testing**). *Why:* counting calls to a side-effect-free method pins the implementation, not the behavior.

## 3. Commands

- **Give commands an imperative name and no return value** (`addLine()`, `cancel()`); on an entity, modifiers are commands. *Why:* a command that also returns data invites callers to use it as a query, with side effects they didn't intend.
- **Limit a command to its main job and push secondary tasks to events.** Questions to ask: does the name need "and"? does every line serve the main job? could part of it run later? For example, `changePassword()` dispatches `UserPasswordChanged`, and a listener sends the email. *Why:* otherwise the command grows a new step for every stakeholder, and a mail-server outage fails the password change. *Cost:* the effect now lives elsewhere, so dispatch events explicitly and agree on the convention as a team.
- **A query followed by a command on the same object belongs inside that object** (tell, don't ask). *Why:* the caller is making the object's decision for it, and every caller makes it again.
- **Put commands that cross a system boundary behind an abstraction** (`Queue` over RabbitMQ), and generalize after about three real cases. *Why:* a generalization built from one case fits only that case.
- **Verify commands with mocks or spies, and only commands** (→ **testing**). *Why:* the effect of a command is the call itself; for queries, check what they return instead.

## 4. Exceptions in object APIs

- **Use a logic or invalid-argument exception for programming errors** (bad argument, forbidden state transition), and fail hard. **Use a runtime exception for failures you couldn't know up front** (duplicate ID on save, a network error). *Why:* callers must handle the second kind and must never catch the first, which only hides bugs.
- **Create a custom exception class only if** callers catch it specifically, it is created in several ways, or you want named constructors that build the message (`CouldNotFindProduct.withId(id)`). Name logic errors `Invalid…` (`InvalidEmailAddress`) and runtime failures `CouldNot…`; no `Exception` suffix is needed. Naming style follows the codebase. *Why:* named constructors keep message formatting out of call sites, and the names say which kind of failure it is.

## 5. Tell, don't ask; Demeter; getters

- **Move a decision to the object that owns the data:** `calculateNetAmount()` instead of clients branching on `discountPercentage()`; `itemCount()` instead of `getItems().size()`; `holding.isLate()` instead of a service comparing two of its dates. *Why:* each client re-implements the rule, and they drift apart.
- **Move a method that uses another object's data more than its own (feature envy) to that object.** A method touching several classes goes to the one with most of the data, or gets split. *Why:* "if things change at the same time, you should keep them in the same place"; otherwise one change means edits in two classes.
- **Replace trainwrecks by asking why the caller navigates**, then tell the first object to do the job. Example: `ctxt.getOptions().getScratchDir().getAbsolutePath()` becomes `ctxt.createScratchFileStream(name)`. *Why:* the caller depends on three internal structures, and any change in between breaks it.
- **Don't hide every delegate.** Remove a middle man whose methods only forward; keep middle men that break a dependency or that a pattern needs (Proxy, Decorator, Facade). *Why:* hiding too aggressively makes it "hard to see where the functionality is actually occurring", and each new delegate feature needs a new forwarding method.
- **No getter added only for a test**; compare whole objects with `equals`, or assert on recorded events (→ **testing**). *Why:* test-only getters become production API that other clients then use.
- **Never return internal mutable state** (the list, the map). Return a copy or an unmodifiable view, or answer the question directly. *Why:* clients can then bypass every invariant, which can be a security hole.
- **Couple to protocol, not data:** `origin.distanceTo(destination)` rather than a `DistanceCalculator` reading `x` and `y`. *Why:* the calculator breaks as soon as `Point` switches to polar coordinates.
- **Fix inappropriate intimacy** (two classes using each other's internals) by moving members, extracting a class, or making the association one-directional. *Why:* each class becomes unchangeable without the other and impossible to reuse alone.

## 6. Equality and binary methods

- **Override equality, never overload it:** override `equals(Object)` together with `hashCode`, or implement the language's typed equality interface (`IEquatable<T>`). *Why:* adding `equals(Employee)` next to the inherited `equals(Object)` gives two equalities. `alex.equals(beth)` compares content while `alex.equals((Object) beth)` compares identity, so a collection lookup silently disagrees with your own comparison.
- **Pick the type of a binary method's parameter** (`equals`, `compareTo`, `connectTo(other)`) knowing that Java and C# can't express the constraint that the argument has the same class as the receiver. The options: an `Object` parameter plus a runtime check (no type safety); an interface parameter plus a downcast (some safety); or a self-type parameter like `Comparable<T>` (safest, though it still allows `Apple implements Comparable<Orange>`). *Why:* the wrong choice either moves errors to runtime casts or lets mismatched types compile.
- **Add `equals` to production code only when a non-test client needs it**, typed to the same class. Values compare by content, entities by ID. *Why:* an unneeded `equals` is one more contract to keep consistent with `hashCode` and with mutation.
- **Put features that are always used together in one interface.** *Why:* if every client has to combine two interfaces, the split only adds casts and generic parameters.
