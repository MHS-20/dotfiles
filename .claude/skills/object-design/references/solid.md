# SOLID

For each principle: the rule → *Why* (the failure it prevents) → when not to push it. Clean Architecture ch. 7–11 and Clean Code 2e ch. 19 carry the same core text; both are cited. [CA ch. 7–11; CC2 ch. 19]

## SRP: one actor

- **Separate code by actor:** "A module should be responsible to one, and only one, actor" (a group of people who ask for the same kind of change). It doesn't mean "do one thing"; that rule is for functions. [CA ch. 7]
  - *Why, failure 1 (accidental duplication):* `Employee.calculatePay()` (finance) and `reportHours()` (HR) share `regularHours()`. Finance's tweak silently corrupts HR's reports and costs "millions". [CA ch. 7]
  - *Why, failure 2 (merges):* two teams editing the same file for different reasons produce risky merges. [CA ch. 7]
- **Fix by giving each actor its own class** (`PayCalculator`, `HourReporter`, `EmployeeRepository` over a shared `EmployeeData`), optionally behind a thin Facade, or keep the most important method in `Employee` and delegate the rest. *Why the classes aren't trivially small:* each keeps its own family of private methods; SRP doesn't mean one-method classes. [CA ch. 7]
- **Extract a policy hidden in a method body into a named predicate, then move it next to its data.** *Why:* one `if (returned.after(due))` encodes a lateness policy that will grow (grace periods, VIPs), and it's invisible from the class's interface. [CC2 ch. 13]
- **A service either orchestrates (states the policy and delegates) or implements details, never both.** *Why:* a policy change and a detail change are two different reasons to edit the same code. [CC2 ch. 13]
- **When not:** don't speculate about where change will come from; split when a real second reason to change appears. Don't split code that always changes together. *Why:* tiny classes that add nothing are the opposite failure (Beck's rule "minimize the number of elements"; classitis, see **code-quality** `complexity-and-deep-modules.md`). [CC2 ch. 13]

## OCP: extend by adding code

- **Make extension possible without modifying existing code** by separating what changes for different reasons (SRP) and pointing dependencies at what must be protected (DIP): "If component A should be protected from changes in component B, then component B should depend on component A." *Why:* "if simple extensions to the requirements force massive changes to the software", each change risks breaking working behavior. [CA ch. 8]
- **Use interfaces for two jobs:** to invert a dependency (protect business rules from the database), and to hide internals. *Why:* without the hiding interface, clients depend transitively on things they don't use and change with them. [CA ch. 8]
- **Measure OCP per change:** how many existing classes did this feature force you to open? Move toward the design that would have needed only new classes. *Why:* every opened class can break its existing behavior. [CC2 ch. 13]
- *Worked example:* late fines per material type in a `switch` become a `LateStrategy` attached to each `MaterialType`. Adding a fine scheme is then one new class plus one enum line, and needs no edit at all once types come from configuration. [CC2 ch. 13]
- **When not:** "Speculative cleanup creates unnecessary risk": wait for the change that needs the extension point, then prefactor. *Why:* taken to the extreme (a class per route, every conditional polymorphic), newcomers find "all these objects and none of 'em are doing anything". Treat SRP and OCP as directions to move in, not targets. [CC2 ch. 13]
- **Keep `if`s that state a business rule** (an age limit); replace `if` chains on a type code. *Why:* the first is the rule itself and the readable way to state it. The second has to be edited for every new type. [CCC ch. 14]

## LSP: substitutable

- **A subtype must leave every program written against its supertype unchanged.** [CA ch. 9]
  - *Why:* with `Square extends Rectangle` and independent setters, `r.setW(5); r.setH(2); assert r.area() == 10` fails for a square. Clients start writing `if (r instanceof Square)`, and "every violation of the LSP is a latent violation of the OCP." [CA ch. 9; CC2 ch. 19]
- **Apply it to any interface with several implementations** (duck-typed classes, REST services), not just class inheritance. *Why:* one taxi company using `dest` instead of `destination` forced a URL-keyed special case, then a configuration-driven mechanism. One substitutability break polluted the architecture. [CA ch. 9]
- **Treat these as LSP warnings:** an override that throws `UnsupportedOperation` or does nothing; a subclass using only part of its parent (refused bequest); a weakened contract (the sign flip on `AutoLoanAccount.interestRate()`). *Why:* each one forces clients to know the concrete type. [CCo ch. 6; RG Refused Bequest; CCC ch. 19]
- **Fix with composition** (Square *has* a shape) **or a hierarchy built on behavior** ("behaves-as-a", not "is-a"). *Why:* in math a real number is a complex number, yet it can't `setImaginaryPart`. [CCC ch. 19]
- **Immutability removes some violations:** an immutable `Square` can be a `Rectangle`, because nothing can set one side alone. (Reviewer judgment, following CA ch. 9's stated cause: the sides are "independently mutable".)

## ISP: don't depend on what you don't use

- **Split a fat interface so each client depends only on the operations it calls.** *Why:* in statically typed languages, a change to `op2` recompiles and redeploys clients that only use `op1`. At larger scale, a framework that drags in a database means failures in features you never use can break your system. [CA ch. 10]
- *Language caveat:* in dynamically typed languages there is no compile-time dependency, but the design concern (unneeded baggage, transitive coupling) remains. [CA ch. 10]
- **Extract a role interface when a class plays different roles for different clients.** *Why:* it makes each role explicit. It does not remove duplicated code; use Extract Class or a superclass for that. [RG Extract Interface]
- **When not:** don't split interfaces that every client uses together. *Why:* every client then has to combine the parts again. [SGS ch. 9]

## DIP: high-level policy doesn't depend on details

- **Point source-code dependencies at abstractions owned by the high-level policy;** details implement them, so the dependency runs against the flow of control. *Why:* the UI and the database become plugins to the business rules, which can then be tested, built and deployed without them. [CA ch. 5, 11]
- **Don't refer to, derive from, or override *volatile* concrete classes; create volatile objects through a factory or in `main`.** *Why:* "inheritance is the strongest, and most rigid, of all the source code relationships". Overriding a concrete function inherits all of its dependencies. [CA ch. 11]
- **Ignore DIP for stable concretions** (`String`, the standard library, the OS). *Why:* they rarely change; "It is the volatile concrete elements … that we want to avoid depending on." [CA ch. 11]
- **Treat the DIP "rules" as warnings and conform gradually as needs arise,** with a test suite you trust. *Why:* "Slavishly obeying this principle can lead to an explosion of interfaces that no one really needs." [CC2 ch. 19]
- *Disagreement:* CA ch. 11 says "refer only to abstractions … enforces the use of Abstract Factories". ODSG ch. 10 keeps controllers, application services, entities, value objects and read models concrete, and gives interfaces only to repositories and anything reaching outside the application. GoF: "Factory Method … isn't necessary when the class that's instantiated never changes". **Apply:** add an interface where the implementation is volatile, crosses a process or system boundary, or must be swapped in tests (clock, repository, gateway, external API); keep classes concrete elsewhere. An interface with one implementation that will never get a second is cost without benefit, unless it marks a boundary. [CA ch. 11; ODSG ch. 10; GoF ch. 6; CC2 ch. 19]
- Grenning's form: "It's better to depend on something you control than on something you don't control, lest it end up controlling you." [CC2 ch. 19, 26]
