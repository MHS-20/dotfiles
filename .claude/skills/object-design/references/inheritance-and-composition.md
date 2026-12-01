# Inheritance, composition and polymorphism

Format: **Rule** → *Why* (the failure it prevents) → [source].

Contents: 1. When inheritance is right · 2. Rules when you do inherit · 3. Hierarchy smells · 4. Delegation vs inheritance · 5. Polymorphism vs switch · 6. Type checks · 7. Three ways to vary behavior

## 1. When inheritance is right [GoF ch. 1; ODSG ch. 9; CCC ch. 19; CCo ch. 6; CA ch. 32]

- **Favor object composition over class inheritance.** *Why:* inheritance is fixed at compile time and exposes the parent's implementation ("inheritance breaks encapsulation"), so a change in the parent forces changes in its subclasses. Composition swaps parts at runtime behind interfaces. *Cost of composition:* more objects, and behavior spread across their relationships. [GoF ch. 1]
- **Inherit only to define a strict hierarchy of types that behave alike** ("behaves-as-a", e.g. `Paragraph` and `Image` extend `ContentBlock`), never to reuse code. *Why:* a hierarchy built for shared code puts `Dog` under `Chair` because both have four legs, then breaks LSP the first time they diverge. [ODSG ch. 9; CCC ch. 19; RG Refused Bequest]
- **Inherit when you want the base class to control your interface; contain when you want to control it yourself.** If you want a class's implementation but not its interface, contain it. *Why:* inheriting drags in public methods that don't fit (an `Employee` list that also exposes `NextItemInList`). [CCo ch. 6]
- **Don't extend framework or library classes to change their behavior**; use their published extension points (constructor arguments, listeners, decorators). If a framework requires your business objects to derive from its base classes, derive proxies in the adapter layer instead. *Why:* you would depend on internals the vendor may change, and the framework moves into your innermost layer for good. [ODSG ch. 9; CA ch. 32]
- *Special case:* inheritance and composition work together. Reuse by inheritance makes it easy to build new components that compose with old ones. GoF's finding is that designers *overuse* inheritance, not that it's never right. [GoF ch. 1]

## 2. Rules when you do inherit [CCo ch. 6; CCC ch. 19; CA ch. 11; ODSG ch. 9; GoF ch. 1, 5, 27; RG]

- **Make every class either abstract or final; mark classes final by default** (services, entities, values). An intentional hierarchy is the exception. *Why:* concrete classes make bad parents. Overriding a concrete method inherits its dependencies and invites LSP breaks. [CCC ch. 19; ODSG ch. 9; CA ch. 11]
- **Keep data private, not protected.** *Why:* protected fields let subclasses depend on the parent's representation, and they signal subclassing for code reuse. Extract the shared behavior into its own object or a trait instead. [CCo ch. 6; CCC ch. 19]
- **Make methods private by default.** *Why:* that keeps the freedom to change internals without breaking any contract. [ODSG ch. 9]
- **Design and document for inheritance, or prohibit it.** Mark which operations are hooks (may override) and which are abstract (must override); keep the template method itself non-overridable; minimize the primitives a subclass must supply. *Why:* overriding and calling the parent "is easy to get wrong", and an undocumented base class gets overridden in ways it can't survive. [CCo ch. 6; GoF ch. 27]
- **Keep hierarchies shallow (two or three levels).** *Why:* that is what people can hold in their heads; deep trees correlate with more defects and make readers yo-yo up and down to find an implementation. [CCo ch. 6; CCC ch. 19]
- **Don't create a base class with only one subclass.** *Why:* it is premature classification, a guess about future variations that usually turns out wrong (a `ClassicalSong`/`PopSong` split breaks on the first crossover). [CCo ch. 6; CCC ch. 19]
- **Inherit from abstract classes only.** *Why:* that avoids binding subclasses to a parent's implementation. [GoF ch. 1; CCC ch. 19]
- **Replace an override that does nothing with containment**, and make a "not implemented yet" placeholder throw. *Why:* an empty override (`ScratchlessCat.scratch()`) means the parent's contract doesn't fit; contain a `Claws` object instead. A silent placeholder looks like success and fails far away. *Disagreement:* GoF Builder and Template Method define empty default hooks on purpose. **Apply:** documented optional hooks may be no-ops; anything else that does nothing either throws or doesn't belong in the parent. [CCo ch. 6; CCC ch. 19; GoF ch. 5, 27]
- **Place members by use:** shared fields and methods move up; a member used by only some subclasses moves down (or to an intermediate class). Push a field down only if the subclasses will really use it differently. *Why:* a member in the wrong class is misleading and, when pushed down too eagerly, duplicated. [RG Dealing with Generalization]

## 3. Hierarchy smells [RG; CCC ch. 19; CCo ch. 6; GoF ch. 6]

| Smell | Sign | Fix | When to leave it |
|---|---|---|---|
| Refused bequest | The subclass ignores parts of its parent, or overrides them to throw | Replace Inheritance with Delegation, or Extract Superclass with only the shared part | — |
| Two axes in one hierarchy | `LargeSmoothDog`… and an object can only have one class | Compose: `Dog(size, fur)` with strategy fields | — |
| Parallel hierarchies | Every new `Figure` needs a new `Manipulator` | Make one hierarchy refer to the other, then move the behavior | When de-duplicating produces uglier code: "revert … and get used to that code" [RG]. Factory Method can also connect the two on purpose [GoF ch. 6] |
| Subclasses differ only in constants | Each subclass's `getRate()` returns a literal | Replace Subclass with Fields | — |
| Empty classes | Classes that differ only in the data they return | One class with fields [CCC ch. 19] | — |
| Subclass ≈ superclass | No real difference left | Collapse Hierarchy (keep LSP intact when deciding which class survives) | — |
| Yo-yo / deep tree | Reading one call means visiting four classes | Flatten by composition | — |

## 4. Delegation vs inheritance [GoF ch. 1; RG Replace Inheritance with Delegation, Replace Delegation with Inheritance]

- **Delegate (Window *has* a Rectangle) when the behavior should be swappable or only partly reused.** *Why:* the delegate can change at runtime. But "Delegation is a good design choice only when it simplifies more than it complicates", which happens most often in standard patterns (State, Strategy, Visitor). [GoF ch. 1]
- **Replace inheritance with delegation** when the subclass breaks LSP, inherited only to share code, or uses only part of its parent. *Why:* clients can call inherited methods that make no sense for the subclass. *Cost:* forwarding methods. [RG]
- **Replace delegation with inheritance only when** you forward to *all* public methods of one class and the class has no other parent. *Why:* turning partial delegation into inheritance exposes the methods you didn't forward, which breaks LSP. [RG]

## 5. Polymorphism vs switch [CC2 ch. 12; RG Switch Statements, Replace Conditional with Polymorphism, Replace Type Code; CCC ch. 14; CCo ch. 6, 18]

- **Choose by what this part of the system adds more often:** polymorphism makes new *types* cheap, a switch over plain data makes new *operations* cheap. *Why:* the wrong choice turns every routine change into edits across many classes, or across many switches. [CC2 ch. 12]
- **Have one switch per type code, at the edge, creating the polymorphic objects.** *Why:* every copy of the switch needs the new case, and "clever" copies hide where (a `rotate` switch that skips CIRCLE because circles are symmetric). In a large system "we'll almost certainly miss one". [CC2 ch. 12]
- **Turn a type code that drives behavior into State/Strategy objects if the type can change during the object's life or the class already has a hierarchy; otherwise subclasses. Turn a type code that only labels data into a type class or enum.** *Why:* a raw string or int code accepts `"admin"` where the code expects `"ADMIN"`, and the compiler can't help. [RG Replace Type Code ×3]
- **Leave a switch alone** when its cases are simple, when it selects a class inside a factory, or when a polymorphic method would be "so diluted as to be meaningless" (a command dispatcher). *Why:* polymorphism there adds classes and no safety. [RG Switch Statements; CCo ch. 6]
- **Use explicit methods, not polymorphism, when a few cases call the same method with different parameters.** *Why:* polymorphism "will be superfluous". [RG Switch Statements]
- **Keep essential conditionals; replace accidental ones.** *Why:* an age-restriction `if` *is* the business rule and reads naturally. An `if` chain over string-coded ratings grows with every new rating and invites typos. [CCC ch. 14]
- **Give methods that perform the same action the same name and signature.** *Why:* only then can the objects be swapped polymorphically instead of switched on. [CCC ch. 14]
- **Confine performance-motivated switches to the measured hot loop** (→ **performance** `when-not-to-optimize.md` §4). *Why:* switches can beat virtual dispatch by nanoseconds, but "Don't abandon OO design throughout the entire system just because a few time-critical inner loops must use switches." [CC2 ch. 12]
- **Consider a lookup table before either.** *Why:* a table of field descriptions plus one interpreter per field type replaced 20 message classes. "The fact that a design uses inheritance and polymorphism doesn't make it a good design." [CCo ch. 18]

## 6. Type checks [CCC ch. 24; CA ch. 9]

- **Trust collaborators; don't check who they are** (`instanceof`, `getClass()`, reflection on domain objects). *Why:* a type check means a missing polymorphic method or an LSP break, and every new subtype forces a hunt through these checks. [CCC ch. 24; CA ch. 9]
- *Special cases:* equality implementations, deserialization and adapters at a boundary, and pattern matching over a closed set of data types (sealed classes or sum types, where the compiler checks exhaustiveness). The last one is the data-structures-plus-functions side of the trade-off, not a smell. (Reviewer judgment, from CC2 ch. 12's antisymmetry.)

## 7. Three ways to vary behavior [GoF ch. 1, 26, 27; ODSG ch. 9]

| Mechanism | Pattern | Changes at runtime? | Use when |
|---|---|---|---|
| A subclass overrides a step | Template Method | No | The steps are fixed, a few hooks vary, and a hierarchy already exists |
| An object passed in or injected | Strategy | Yes | The whole algorithm varies, independently of the class hierarchy |
| A type parameter / generic | Generics/templates | No | The variation is a type known at compile time; avoids the indirection cost |

"Template methods use inheritance to vary part of an algorithm. Strategies use delegation to vary the entire algorithm." Composition can do everything Template Method does without tying the variation to a subclass. [GoF ch. 1, 27; ODSG ch. 9]
