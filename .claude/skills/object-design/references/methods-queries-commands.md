# Methods: queries, commands, collaboration

Format: **Rule** → *Why* (the failure it prevents) → [source].

Contents: 1. Method template · 2. Queries · 3. Commands · 4. Exceptions · 5. Tell, don't ask; Demeter; getters · 6. Equality and binary methods

## 1. Method template [ODSG ch. 5]

`[precondition checks] → [failure scenarios] → [happy path] → [postcondition checks] → [return]`

- **Check preconditions first, or better, replace a check with a type** (an `EmailAddress` parameter instead of a string plus a check). Still check for null where the language allows it. *Why:* a type check runs at compile time and can't be forgotten; an assertion runs only when it is reached.
- **Throw a runtime exception for failures you can't rule out in advance** (record not found, mail bounced), and let lower-level exceptions bubble up to a handler that can act. *Why:* catching where you can't act hides the failure from the code that could recover.
- **Add postcondition checks only where types and tests can't guarantee the result** (legacy code with implicit conversions). *Why:* everywhere else they repeat the method and add noise.
- **Return as soon as you know the result.** *Why:* code after the answer only adds paths a reader has to rule out.

## 2. Queries [ODSG ch. 6; CA ch. 23]

- **A query returns information and changes nothing observable.** Split `increment()`-that-returns into a command plus a query, or make the object immutable (`incremented()`). *Why:* "the object changes even if you just want to look at it"; logging or debugging the value then changes behavior. [ODSG ch. 6]
- **Give each query one return type.** For a result that may be missing, throw if the caller expects the thing to exist (`getById()`), or return an empty list, a null object or an `Option`. Signal it in the name: `find…` may return nothing, `get…` throws. *Why:* a `string|false` or nullable return makes every caller branch, and the caller who forgets crashes far from the cause. Wrap a legacy `findOneByType()` that returns null in a `getOneByType()` that throws. [ODSG ch. 6]
- **Give each question clients ask its own query method and return type** (`exchangeRateFor(from, to): ExchangeRate`). *Why:* raw HTTP plus JSON parsing at each call site duplicates the protocol and can't be stubbed. [ODSG ch. 6]
- **Put queries that cross a system boundary behind an interface with a domain name** (`ExchangeRates`), not an `HttpClient` interface. *Why:* an interface named after the technology still leaks it, so the implementation can't be swapped without touching clients. Not every question needs a service: first try a better variable name or a private method, and introduce a class only when it grows, needs its own tests, or crosses a boundary. [ODSG ch. 6]
- **Give repository and gateway interfaces the queries the application needs** (`lastNamesOfUsersWhoLoggedInAfter(date)`), with no SQL above the adapter. *Why:* SQL in use cases ties business rules to the database and forces database tests. [CA ch. 23]
- **Queries call queries, never commands.** *Special case:* `nextIdentity()` and atomic operations (pop, compare-and-set) combine the two. *Why:* splitting those races under concurrency. [ODSG ch. 6]
- **Test queries with stubs; never assert how often a query was called** (→ **testing**). *Why:* counting calls to a side-effect-free method pins the implementation, not the behavior. [ODSG ch. 6]

## 3. Commands [ODSG ch. 4, 7]

- **Give commands an imperative name and no return value** (`addLine()`, `cancel()`); on an entity, modifiers are commands. *Why:* a command that also returns data invites callers to use it as a query, with side effects they didn't intend. [ODSG ch. 4, 7]
- **Limit a command to its main job and push secondary tasks to events.** Questions to ask: does the name need "and"? does every line serve the main job? could part of it run later? For example, `changePassword()` dispatches `UserPasswordChanged`, and a listener sends the email. *Why:* otherwise the command grows a new step for every stakeholder, and a mail-server outage fails the password change. *Cost:* the effect now lives elsewhere, so dispatch events explicitly and agree on the convention as a team. [ODSG ch. 7]
- **A query followed by a command on the same object belongs inside that object** (tell, don't ask). *Why:* the caller is making the object's decision for it, and every caller makes it again. [ODSG ch. 7]
- **Put commands that cross a system boundary behind an abstraction** (`Queue` over RabbitMQ), and generalize after about three real cases. *Why:* a generalization built from one case fits only that case. [ODSG ch. 7]
- **Verify commands with mocks or spies, and only commands** (→ **testing**). *Why:* the effect of a command is the call itself; for queries, check what they return instead. [ODSG ch. 7]

## 4. Exceptions in object APIs [ODSG ch. 3, 5, 7]

- **Use a logic or invalid-argument exception for programming errors** (bad argument, forbidden state transition), and fail hard. **Use a runtime exception for failures you couldn't know up front** (duplicate ID on save, a network error). *Why:* callers must handle the second kind and must never catch the first, which only hides bugs.
- **Create a custom exception class only if** callers catch it specifically, it is created in several ways, or you want named constructors that build the message (`CouldNotFindProduct.withId(id)`). Name logic errors `Invalid…` (`InvalidEmailAddress`) and runtime failures `CouldNot…`; no `Exception` suffix is needed. Naming style follows the codebase. *Why:* named constructors keep message formatting out of call sites, and the names say which kind of failure it is. [ODSG ch. 5]

## 5. Tell, don't ask; Demeter; getters [CC2 ch. 12–13; ODSG ch. 3–4, 6; CCC ch. 3; RG Feature Envy, Message Chains, Middle Man, Inappropriate Intimacy]

- **Move a decision to the object that owns the data:** `calculateNetAmount()` instead of clients branching on `discountPercentage()`; `itemCount()` instead of `getItems().size()`; `holding.isLate()` instead of a service comparing two of its dates. *Why:* each client re-implements the rule, and they drift apart. [ODSG ch. 6; CC2 ch. 13]
- **Move a method that uses another object's data more than its own (feature envy) to that object.** A method touching several classes goes to the one with most of the data, or gets split. *Why:* "if things change at the same time, you should keep them in the same place"; otherwise one change means edits in two classes. [RG Feature Envy; CC2 ch. 13]
- **Replace trainwrecks by asking why the caller navigates**, then tell the first object to do the job. Example: `ctxt.getOptions().getScratchDir().getAbsolutePath()` becomes `ctxt.createScratchFileStream(name)`. *Why:* the caller depends on three internal structures, and any change in between breaks it. [CC2 ch. 12; RG Message Chains]
- **Don't hide every delegate.** Remove a middle man whose methods only forward; keep middle men that break a dependency or that a pattern needs (Proxy, Decorator, Facade). *Why:* hiding too aggressively makes it "hard to see where the functionality is actually occurring", and each new delegate feature needs a new forwarding method. [RG Hide Delegate, Middle Man]
- **No getter added only for a test**; compare whole objects with `equals`, or assert on recorded events (→ **testing**). *Why:* test-only getters become production API that other clients then use. [ODSG ch. 3–4]
- **Never return internal mutable state** (the list, the map). Return a copy or an unmodifiable view, or answer the question directly. *Why:* clients can then bypass every invariant, which can be a security hole. [CCC ch. 3]
- **Couple to protocol, not data:** `origin.distanceTo(destination)` rather than a `DistanceCalculator` reading `x` and `y`. *Why:* the calculator breaks as soon as `Point` switches to polar coordinates. [CCC ch. 3]
- **Fix inappropriate intimacy** (two classes using each other's internals) by moving members, extracting a class, or making the association one-directional. *Why:* each class becomes unchangeable without the other and impossible to reuse alone. [RG Inappropriate Intimacy]

## 6. Equality and binary methods [SGS ch. 9; ODSG ch. 4]

- **Override equality, never overload it:** override `equals(Object)` together with `hashCode`, or implement the language's typed equality interface (`IEquatable<T>`). *Why:* adding `equals(Employee)` next to the inherited `equals(Object)` gives two equalities. `alex.equals(beth)` compares content while `alex.equals((Object) beth)` compares identity, so a collection lookup silently disagrees with your own comparison. [SGS ch. 9]
- **Pick the type of a binary method's parameter** (`equals`, `compareTo`, `connectTo(other)`) knowing that Java and C# can't express the constraint that the argument has the same class as the receiver. The options: an `Object` parameter plus a runtime check (no type safety); an interface parameter plus a downcast (some safety); or a self-type parameter like `Comparable<T>` (safest, though it still allows `Apple implements Comparable<Orange>`). *Why:* the wrong choice either moves errors to runtime casts or lets mismatched types compile. [SGS ch. 9]
- **Add `equals` to production code only when a non-test client needs it**, typed to the same class. Values compare by content, entities by ID. *Why:* an unneeded `equals` is one more contract to keep consistent with `hashCode` and with mutation. [ODSG ch. 4]
- **Put features that are always used together in one interface.** *Why:* if every client has to combine two interfaces, the split only adds casts and generic parameters. [SGS ch. 9]
