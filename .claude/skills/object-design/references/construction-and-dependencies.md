# Construction and dependencies

Format: **Rule** → *Why* (the failure it prevents) → [source].

Contents: 1. Services · 2. Other objects · 3. Named constructors and factories · 4. Where objects are created · 5. Framework constraints

## 1. Constructing services [ODSG ch. 2, 9; GoF ch. 6]

- **Inject dependencies through the constructor only, with every argument required.** *Why:* with setter injection you can forget a dependency and get a half-built object that fails later. Setters also make the service mutable. [ODSG ch. 2]
- **No optional dependencies.** Inject a `NullLogger` or `Configuration.createDefault()` instead of `?Logger` plus `if (logger)` checks. *Why:* every call site grows null checks, and one forgotten check is a crash in production. [ODSG ch. 2]
- **No hidden defaults** (`logPath = '/tmp/app.log'`). *Why:* you can no longer see how an object is configured by looking at where it's instantiated; logs end up somewhere nobody looks. [ODSG ch. 2]
- **Inject what you need, not where to get it from:** no container, registry or service locator as a dependency. *Why:* it hides the real dependencies (a controller "actually has three") and adds noise to every call. Test: an injected dependency is used directly, never to fetch another one. [ODSG ch. 2]
- **Inject only the configuration values a class uses**, grouped when they belong together (`Credentials`, `ConnectionConfiguration`), never the whole config object. *Why:* injecting the whole config couples the class to every key in it and hides which ones it needs. [ODSG ch. 2, 9]
- **Turn hidden dependencies into injected objects or method arguments:** static accessors (`Cache::get()`), the system clock, randomness, environment reads. Use a `Clock` (with a `FixedClock` in tests) or pass `now`. *Why:* a hidden clock makes time-dependent code untestable and nondeterministic. A static cache can't be replaced. [ODSG ch. 2]
- **Wrap a library function in an injected object only** when you'd want to replace or enhance it, it is complex, or it deals with objects (`JsonEncoder`). Don't wrap `strpos`. *Why:* wrapping trivial functions adds indirection with nothing gained. [ODSG ch. 2]
- **Pass task data as method arguments, not constructor arguments.** *Why:* a service built around the current user can't be reused in a batch or across requests. Test: "Could I run this service in a batch, without requiring it to be instantiated over and over again?" The word *current* marks contextual data. [ODSG ch. 2]
- **Constructors only assign.** No I/O, no directory creation, no calls on dependencies. Move setup to a factory or bootstrap. *Why:* a `FileLogger` that creates a directory "will leave a trace on the filesystem" just by being built, including in tests. If the assignments must happen in a particular order, the constructor is doing work. [ODSG ch. 2]
- **Never call an overridable method, including a factory method, from a constructor**; create the object lazily in an accessor instead. *Why:* the subclass override runs before the subclass's own fields are initialized. [GoF ch. 6]
- **Reject invalid arguments with an exception, but only those that break behavior.** *Why:* over-validation rejects legitimate input. An empty route list is a valid (if useless) router; non-string keys are not. [ODSG ch. 2]
- **Make behavior configurable or replaceable through constructor arguments**: inject a value (`logPath`), or an abstraction for a higher-level concept (`FileLoader` → `JsonFileLoader`). Not through subclassing, and not through a flag every caller must pass. *Why:* subclassing ties you to the parent's internals, and a per-call flag spreads the decision across every client. [ODSG ch. 9]

## 2. Constructing other objects [ODSG ch. 3; CCC ch. 3; CCo ch. 6]

- **Require all the data needed for a consistent object, at once.** *Why:* a `Position` with `setX()`/`setY()` is inconsistent until both have been called. Every reader in between sees a bogus point. [ODSG ch. 3]
- **Require meaningful data and validate related arguments together** (latitude −90..90; rooms ≤ guests; at least one adult). Prefer a redesign that removes the cross-check: drop a derivable `totalAmount`; use `Line.dotted(distance)` / `Line.solid()` instead of `Line(isDotted, distance)`. *Why:* any combination the constructor accepts will eventually be built, and then trusted. [ODSG ch. 3]
- **Fix essential attributes at creation.** To "change" one, the holder swaps in a new value through a domain operation (`payment.defer(newDate)`). *Why:* changing a date's month turns it into a different date, and a payment due on that date silently moves with it. [CCC ch. 3]
- **No empty constructors for domain objects** (stateless objects excepted). *Why:* an object created empty is invalid until someone remembers to fill it, and it stays mutable after that. [CCC ch. 3]
- **Extract a value object** when the same validation would appear in several places ("Would any string, int, etc., be acceptable here?") or when values travel together (`Amount` + `Currency` → `Money`). *Why:* the same check repeated in several places drifts apart, and amounts without a currency get added across currencies. [ODSG ch. 3]
- **Fail at the first invalid argument; don't collect errors inside domain objects.** To show users all their errors at once, validate a DTO first (`validate()` returns a list). *Why:* a half-validated domain object that "collects" errors can escape. Users still need the full list, and DTO validation gives it to them. [ODSG ch. 3]
- **Use standard invalid-argument exceptions for bad arguments; give custom exception types only to runtime failures a caller handles or translates.** *Why:* a bad argument is a programming mistake nobody should catch, so a custom class for it is ceremony. [ODSG ch. 3, 5]
- **No property fillers** (`fromArray()`, reflection hydration) on entities and value objects; they're fine on DTOs. *Why:* a filler makes the internals public and skips constructor validation. [ODSG ch. 3]
- **Test only the ways a constructor must fail, and assert that the exception message names the failing field** (depth → **testing**). *Why:* otherwise a test can pass on the wrong exception, e.g. a reused invalid latitude when you meant to test longitude. [ODSG ch. 3]

## 3. Named constructors and factories [ODSG ch. 3; RG Replace Constructor with Factory Method; GoF ch. 1, 4–8]

- **Use named constructors with a private constructor** (`EmailAddress.fromString()`, `SalesOrder.place()`, `Line.dotted()`). *Why:* call sites read in domain language, and every entry point funnels into one validated, normalized form that clients can't bypass. Don't add `toString()`/`toInt()` until a client needs them. [ODSG ch. 3]
- **Use a static factory method when creation must choose a subclass or reuse an instance.** *Why:* a constructor can't return a subclass (needed after replacing type code with subclasses) and always allocates a new object. A factory method can also carry a better name. [RG Replace Constructor with Factory Method]
- **Use abstract factories, factory methods or prototypes only when the concrete class really varies.** *Why:* "People often use Factory Method as the standard way to create objects, but it isn't necessary when the class that's instantiated never changes"; the extra classes are then pure cost. Costs per pattern: `patterns-catalog.md`. [GoF ch. 1, 6]

## 4. Where objects are created: the composition root [CA ch. 11, 26, 32; CC2 ch. 19, 26]

- **Gather concrete object creation in a few places**, ideally one `main`/composition root. *Why:* "DIP violations cannot be entirely removed, but they can be gathered into a small number of concrete components". Scattered `new` of volatile classes ties high-level code to details. [CA ch. 11]
- **Main creates the factories, strategies and global facilities, then hands control to the high-level code.** If you use a DI framework, use it only there and pass dependencies on normally; no framework annotations (`@Autowired`) on business objects. *Why:* annotations in domain classes marry the domain to the framework. [CA ch. 26, 32]
- **Treat Main as a plugin: one per environment, region or customer** if configurations differ. *Why:* configuration then lives in one swappable place instead of `if (env == …)` branches in business code. [CA ch. 26]
- **Bind objects during initialization, "on a need-to-know basis"; keep creation separate from use.** *Why:* when every object creates its own collaborators, nothing can be replaced (by a fake, another vendor or another environment) without editing it. [CC2 ch. 26]
- **The only switch that picks which class to instantiate belongs in a factory at this edge.** *Why:* the same switch copied into business code has to be found and updated for every new type. [CC2 ch. 12; RG Switch Statements]

## 5. Framework constraints

- **When an ORM needs a no-argument constructor or setters,** make them non-public (protected or package-private) where the ORM allows it. Keep invariant checks in the public constructor and the commands, and never call the framework-only constructor from application code. When the mapping fights the model, map rows into separate persistence classes in the adapter layer. *Why:* a public no-arg constructor is "a backdoor for bad models" (CCC). Letting the framework shape the domain classes puts it in the innermost layer, where you can never get it out again (CA). [CCC ch. 3; CA ch. 22–23, 32]
