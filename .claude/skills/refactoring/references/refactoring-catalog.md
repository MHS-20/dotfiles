# Refactoring catalog

Contents: 1. Composing methods · 2. Moving features · 3. Organizing data · 4. Conditionals · 5. Method calls · 6. Generalization · 7. Big refactorings

Per entry: **use when** · **don't / precondition** · **risky step**. Mechanics follow one pattern: add the new thing, make the old one delegate, move callers one at a time with tests between, delete the old. "If I run into a bug, I back out the step and take the smaller steps." [Fowler ch. 5] Why-this-design for OO moves → object-design.

## 1. Composing methods

- **Extract Method.** Use: a fragment you can name by *what* it does. Don't: no better name than the code. Risky: locals — read-only → params; one modified and used after → return it; several → pick a different fragment, Split Temp, or Method Object; name clash with a superclass method silently overrides; parameter types (double→int "merrily rounding"). Reassigned parameter → Remove Assignments to Parameters first. [Fowler ch. 1, 6; RG; WELC ch. 22; SGS ch. 7]
- **Inline Method.** Use: body as clear as name; badly factored group (inline all, re-extract); needless delegation. Don't: polymorphic method (subclasses override); recursion, multiple returns, inlining into another object — "you shouldn't do this refactoring". [Fowler ch. 6; RG]
- **Extract Variable (Introduce Explaining Variable).** Use: complex conditions or formulas; when locals block Extract Method. Risky: extracting parts of `a() || b()` evaluates both — slower, and wrong if `b()` relies on `a()` (null guards) or has side effects. [Fowler ch. 6; RG; TF ch. 8]
- **Inline Temp.** Use: a temp in the way of other refactorings. Don't: the temp caches an expensive result reused several times. Check single assignment by making it `final`. [Fowler ch. 6; RG]
- **Replace Temp with Query.** Use: before Extract Method; expression reused. Precondition: assigned once, expression side-effect-free (else Separate Query from Modifier). Don't: readable expression used once; computation must happen before a later mutation (SGS `amountAfterMerge`); truly expensive — stop after extracting the method and keep the temp. [Fowler ch. 6; RG; SGS ch. 7]
- **Split Temporary Variable.** Use: temp reassigned for different meanings. Don't: loop counters, collecting variables (`+=`, append). [Fowler ch. 6; RG]
- **Remove Assignments to Parameters.** Use: parameter reassigned. Risky: call-by-reference languages — check the caller still sees what it expects. [Fowler ch. 6; RG]
- **Replace Method with Method Object.** Use: long method with tangled locals; locals become fields of a class named for the method with `compute()`. Cost: one more class. [Fowler ch. 6; RG; WELC ch. 22, 25]
- **Substitute Algorithm.** Use: clearer algorithm or a library does it. Precondition: decompose first. Risky: on mismatch, compare with the old version — the bug is usually in the new one. A requirements-driven replacement is a behavior change, not this. [Fowler ch. 6; RG]

## 2. Moving features between objects

- **Move Method.** Use: method uses another class more. Precondition: check super/subclass declarations — if overridden, you can't move unless polymorphism moves too. Steps: move fields used only here too; old method delegates; then redirect callers. "If it is difficult to make the decision, it probably does not matter that much." [Fowler ch. 7; RG]
- **Move Field.** Field first, then methods. Public → Encapsulate Field first; many accessors → Self Encapsulate. Remove the old field so the compiler proves redirection; non-private fields: check subclasses. [Fowler ch. 7; RG]
- **Extract Class.** Use: data + methods that change together; subtyping that only affects some features. Steps: link one-way (back link only when needed); move fields, then methods, private/lower-level first, test after each; decide exposure (reference, immutable value, or hidden). **Concurrency:** splitting a class splits its lock — if both parts must be updated atomically you now need a transaction/shared lock. Overdone → Inline Class. [Fowler ch. 7; RG; WELC ch. 20]
- **Inline Class.** Rename the source class so the compiler catches stragglers. [Fowler ch. 7; RG]
- **Hide Delegate / Remove Middle Man.** Opposites; adjust as the system changes. "Refactoring means you never have to say you're sorry—you just fix it." [Fowler ch. 7; RG]
- **Introduce Foreign Method / Local Extension.** Can't modify the class. Wrapper: `equals` must stay symmetric — expose wrapping (`equalsDate`) instead of overriding; subclass extension needs control of creation; mutable shared originals need a wrapper. [Fowler ch. 7; RG]

## 3. Organizing data

- **Self Encapsulate Field.** Use: subclass needs to override access. Pitfall: setters in constructors run "change" logic during initialization. [Fowler ch. 8; RG]
- **Replace Data Value with Object** (phone, money, range); make values immutable; Change Value to Reference only for real-world identities (customer, order), never dates/money. [Fowler ch. 8; RG; CCC ch. 4]
- **Change Value ↔ Reference.** Reference: factory method first, registry, precreate vs lazy, missing-object errors. Value: must be (made) immutable, else abandon; override equals *and* hashCode. [Fowler ch. 8; RG]
- **Replace Array with Object; Encapsulate Field; Encapsulate Collection** (read-only view, add/remove, copy the incoming collection in the initializer); then move client loops into the owner. Encapsulate Field can be skipped for measured hot data (Java `Point`). [Fowler ch. 8; RG]
- **Duplicate Observed Data.** Domain data trapped in GUI → domain object + observer. Use direct field access inside the event handler and `update` (setters cause recursion); same type first, convert later. Not for request-scoped web apps. [Fowler ch. 8; RG]
- **Uni ↔ Bidirectional association.** Bidirectional: pick the controlling side, add a test (rare refactoring that adds one). To unidirectional: hardest part is proving no reader needs the back link; beware "zombies". [Fowler ch. 8; RG]
- **Replace Magic Number** — check each occurrence means the same thing; prefer `array.length`/type classes when they fit. [Fowler ch. 8; RG; TF ch. 9]
- **Type codes:** info only → Replace Type Code with Class/enum; drives behavior and fixed for object's life, no existing hierarchy → Subclasses; changes at runtime or class already subclassed → State/Strategy. Leaves one switch in the factory. Subclasses with only constant methods → Replace Subclass with Fields. [Fowler ch. 8; RG]

## 4. Simplifying conditionals

- **Decompose Conditional** — extract condition, then, else; even short conditions (`notSummer(date)`). [Fowler ch. 9; RG]
- **Consolidate Conditional Expression.** Precondition: no side effects in conditions. Don't: checks that are genuinely independent. [Fowler ch. 9; RG]
- **Consolidate Duplicate Fragments** — middle fragments only if moving them doesn't change what follows; common code after try/catch → finally. [Fowler ch. 9; RG]
- **Remove Control Flag** — break/continue or extract + return; if the flag carries a result, return it. [Fowler ch. 9; RG]
- **Guard Clauses** — for unusual cases only; normal alternatives keep if/else. Remove side effects first (reordering conditions changes behavior). Not seven of them. [Fowler ch. 9; RG; TF ch. 1]
- **Replace Conditional with Polymorphism** — needs the hierarchy first; one leg at a time; trap the old leg with a throw; one hierarchy per type code. Keep switches that state a business rule or sit in a factory. [Fowler ch. 9; RG; object-design `inheritance-and-composition.md`]
- **Introduce Null Object** — only when most clients want the same default; replacing every `== null` is hard to do in small steps; "nothing ever breaks" can hide errors; separate "missing" vs "unknown". [Fowler ch. 9; RG; WELC ch. 9]
- **Introduce Assertion** — behavior-preserving; only for programmer-error invariants; if code works with the assertion false, delete the assertion; user-caused conditions get exceptions. [Fowler ch. 9; RG]

## 5. Making method calls simpler

- **Rename Method** — every implementation in the hierarchy; old delegates; published → deprecate. [Fowler ch. 10; RG]
- **Add Parameter** — last resort (ask existing params, move behavior, Parameter Object). Placeholder value in the delegating old method should be obviously odd, not 0. [Fowler ch. 10; RG]
- **Remove Parameter** — not if another implementation in the hierarchy uses it. [Fowler ch. 10; RG]
- **Separate Query from Modifier** — modifier call goes on the line before the query at each call site. **Concurrency:** keep a third synchronized method doing both when check-then-act must be atomic; hide the unsynchronized parts. Deleting rows and reporting the count is a fair exception. [Fowler ch. 10; RG]
- **Parameterize Method / Replace Parameter with Explicit Methods** — opposites. Don't parameterize into one long conditional; don't make explicit methods when values change often. [Fowler ch. 10; RG]
- **Preserve Whole Object / Replace Parameter with Method Call / Introduce Parameter Object** — not when it creates an unwanted dependency or the value depends on caller parameters; parameter objects immutable, then move behavior in. [Fowler ch. 10; RG]
- **Remove Setting Method; Hide Method** — as private as possible. [Fowler ch. 10; RG]
- **Replace Constructor with Factory Method** — needed for subclass choice and Change Value to Reference. Reflection-based factories lose compile-time checking. [Fowler ch. 10; RG]
- **Replace Error Code with Exception** — unchecked when the caller should have checked (`canWithdraw`), checked otherwise; migrate via a temporary new method, one caller at a time. **Replace Exception with Test** — expected conditions (empty pool) get a test; leave an assertion in the catch, then remove it. [Fowler ch. 10; RG]

## 6. Dealing with generalization

- **Pull Up Field/Method/Constructor Body** — verify same *use*, not just same name; look at differences ("often they show up behavior that I forgot to test"); late common constructor code → extracted `initialize()`. **Push Down Method/Field** — used by some subclasses only. [Fowler ch. 11; RG]
- **Extract Subclass vs Extract Class** — subclassing can't vary at runtime and supports one axis only; methods first, fields last; replace the controlling flag with polymorphism. [Fowler ch. 11; RG]
- **Extract Superclass** (shared interface + behavior; fields first) / **Extract Interface** (role per client; doesn't remove duplicate code). [Fowler ch. 11; RG]
- **Collapse Hierarchy; Form Template Method** (decompose until steps are identical or completely different, then pull up). [Fowler ch. 11; RG; WELC ch. 21]
- **Replace Inheritance with Delegation** — subclass uses part of the parent or breaks LSP; can't convert methods that call `super` for a method the subclass defines (infinite recursion). **Replace Delegation with Inheritance** — only when delegating to *all* methods and the delegate isn't shared mutable state; remove every simple delegation or get infinite recursion. [Fowler ch. 11; RG]

## 7. Big refactorings (weeks–months, nibbled with feature work, team agreement)

- **Tease Apart Inheritance** — hierarchy doing two jobs (subclass names share an adjective at one level): grid the jobs, keep the main one, Extract Class for the other, move behavior, delete empty subclasses. Expect more classes before fewer. [Fowler ch. 12]
- **Convert Procedural Design to Objects; Separate Domain from Presentation** (domain class per window; UI-only data stays; shared data via Duplicate Observed Data; move SQL into domain; go where the risk is first); **Extract Hierarchy** (special-case flags → subclasses; only if conditions are fixed for the object's life). [Fowler ch. 12]
- **Duplication across classes** — start with tiny pieces (`writeField`), extract differences until methods become identical, pull up; designs emerge. [WELC ch. 21]
- Planning and rollout of large ones → `large-scale.md`.
