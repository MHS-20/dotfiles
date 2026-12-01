# Smells catalog

Owner of the full catalog (code-review §10 keeps a reviewer's short form). Contents: 1. Using smells · 2. Bloaters · 3. Change preventers · 4. Dispensables · 5. Couplers · 6. Object-orientation abusers · 7. Other recipes

Each row: **sign** → **cost** (why it hurts) → **refactorings** → **ignore when**. Object-design owns *why* a polymorphic/delegating design is better; this file owns spotting and the move.

## 1. Using smells

- **No thresholds rival judgment.** "You will have to develop your own sense of how many instance variables are too many." Numbers in this file are prompts, not rules. [Fowler ch. 3]
- **Report a smell with its cost in this change.** A smell nobody will touch again isn't worth a diff. [Fowler ch. 3; TF ch. 21]
- **Find them with data too:** hotspots (change frequency × size), files that change together (temporal coupling), inline-comment density per function, long import lists. [RaS ch. 3; TF ch. 29; CCC ch. 11]

## 2. Bloaters

| Smell | Sign | Cost | Refactor | Ignore when |
|---|---|---|---|---|
| Long Method | You want a comment for a block; conditionals/loops inside; RG: >~10 lines "start asking questions", CCC: 8–10 | Hides duplicates; readers lose the condition while reading the branch | Extract Method (99%); Replace Temp with Query / Parameter Object / Preserve Whole Object to free locals; Method Object; Decompose Conditional; extract loops | Length isn't the test: "semantic distance between what the method does and how it does it" is. Don't extract if you can't find a better name than the code. [Fowler ch. 3, 6; RG Long Method; CCC ch. 11] |
| Large Class | Many fields/methods; fields used by subsets of methods; field prefixes (`deposit*`) | Duplicates and conflicting edits by several people | Extract Class (cluster fields + methods), Extract Subclass, Extract Interface per client group; GUI → Duplicate Observed Data | Class is a facade delegating to small classes (SRP fine at implementation level) [Fowler ch. 3; WELC ch. 20; RG Large Class] |
| Primitive Obsession | Money as number, phone/ZIP/email/ports as strings, ranges as two fields, `USER_ADMIN_ROLE = 1`, string keys into arrays/maps | Validation duplicated or missing; invalid values travel far (`from > to`) | Replace Data Value with Object; Type Code → Class / Subclasses / State; Replace Array with Object; Parameter Object | Prototyping ("arrays for rapid prototyping, objects for serious business"); measured hot path [Fowler ch. 3; RG Primitive Obsession; CCC ch. 4] |
| Long Parameter List | >3–4 params; params passed only to be passed on; boolean flags | Callers confuse order; list changes with every new need | Replace Parameter with Method Call, Preserve Whole Object, Introduce Parameter Object; split boolean-flag functions | Passing the object would create an unwanted dependency — then unpack, but rethink if the list keeps changing. Concurrency code passing immutables (Doug Lea). [Fowler ch. 3, 10; RG; CCC ch. 11; RaS ch. 2] |
| Data Clumps | Same 3–4 values together in fields and signatures | Same validation repeated; one forgotten | Extract Class, Parameter Object, Preserve Whole Object; then move behavior in | Test: delete one value — do the others still make sense? If yes, not a clump [Fowler ch. 3; RG; CCC ch. 17] |
| "And" function / fat interface | Name contains "and"; interface methods clients override to throw | Coupled tasks can't be reused or tested apart | Split function (unless atomicity is required); split interface per client | Operation must be atomic [CCC ch. 11] |

## 3. Change preventers

| Smell | Sign | Cost | Refactor | Ignore when |
|---|---|---|---|---|
| Divergent Change | "Change these three methods for a new database, these four for a new instrument" | One class edited for unrelated reasons by different people | Extract Class per reason to change | The reasons always change together [Fowler ch. 3; RG; CCC ch. 17] |
| Shotgun Surgery | One change → many small edits in many classes; files that co-change in commits | Missed edit = bug | Move Method/Field into one place, Inline Class; can result from over-splitting | — [Fowler ch. 3; RG; TF ch. 29] |
| Parallel Inheritance Hierarchies | Every subclass here forces one there | Special shotgun surgery | Make one hierarchy refer to the other, then move members and collapse | De-duplication makes it uglier: "revert all of your changes and get used to that code" [Fowler ch. 3; RG] |
| Hidden assumptions / magic flags | Unit-less numbers, `9999` meaning "invalid" | Silent wrong results (units), real IDs colliding with sentinels | Make explicit: unit objects, explicit absent values | — [CCC ch. 17] |

## 4. Dispensables

| Smell | Sign | Refactor | Ignore when |
|---|---|---|---|
| Comments as deodorant | Comment explains *what* a block does | Extract Variable/Method named after the comment, Rename, Introduce Assertion for state rules | Comment says *why*, warns about coupling or uncertainty, or explains an algorithm already as simple as it gets [Fowler ch. 3; RG Comments; TF ch. 14–15] |
| Duplicated Code | Same structure; also different text doing the same job ("code is not text") | By location: Extract Method; Pull Up / Form Template Method / Substitute Algorithm (siblings); Extract Superclass/Class (unrelated); Consolidate Conditional (same result) | Coincidental similarity (will change for different reasons); "very rare cases" where merging hurts clarity [Fowler ch. 3; RG; CCC ch. 10; WELC ch. 21] |
| Lazy Class / Poltergeist | Class or short-lived object that adds nothing | Inline Class, Collapse Hierarchy | It deliberately marks a planned concept — balance clarity and simplicity [Fowler ch. 3; RG; CCC ch. 10] |
| Data Class | Only fields + getters/setters, manipulated elsewhere | Encapsulate Field/Collection, move client behavior in, Remove Setting Method, Hide Method | DTOs at boundaries and records mirroring external formats (object-design `object-roles.md`) [Fowler ch. 3, 8; RG] |
| Dead Code | Unreferenced code, unreachable branches, commented-out code, fully-rolled-out flags | Delete (version control keeps it); with reflection, first log usage in production and wait | — [TF ch. 2; RG Dead Code; WELC ch. 16; RaS ch. 2; CCC ch. 12] |
| Speculative Generality | "We'll need it someday"; abstract class with one subclass; interface with one implementation; unused params | Collapse Hierarchy, Inline Class, Remove Parameter, Rename; delete | Framework/library API used by others; interfaces at real boundaries (DI, external protocols); see disagreement below [Fowler ch. 3; RG; CCC ch. 12] |

**Disagreement — code only tests use.** Fowler ch. 3: "delete it and the test case". RG: "make sure that they aren't used in unit tests … tests need a way to get certain internal information". **Apply:** code whose only callers are its own tests is speculative — delete both. A seam that exists so tests can substitute a dependency is not speculative; keep it, preferring a real seam (constructor parameter, interface) to a test-only backdoor.

## 5. Couplers

| Smell | Sign | Refactor | Ignore when |
|---|---|---|---|
| Feature Envy | Method uses another object's data more than its own | Move Method (or Extract + Move the envious part) to the class with most of the data | Strategy/Visitor deliberately separate behavior to vary it [Fowler ch. 3; RG; CCC ch. 17] |
| Inappropriate Intimacy | Classes reach into each other's internals; subclass knows too much | Move Method/Field, make association one-way, Extract Class, Replace Inheritance with Delegation | — [Fowler ch. 3; RG; CCC ch. 17] |
| Message Chains | `a.b().c().d()` | Hide Delegate at some links, or move the using code down the chain | Hiding every link creates middle men [Fowler ch. 3; RG; CCC ch. 10] |
| Middle Man | Half the methods only delegate | Remove Middle Man, Inline Method; Replace Delegation with Inheritance only if delegating to *all* methods | Proxy/Decorator or deliberate dependency isolation [Fowler ch. 3; RG] |
| Incomplete Library Class | You need methods a library lacks | Introduce Foreign Method (one or two), Local Extension (many) | Don't modify the library [Fowler ch. 3, 7] |
| Accidental methods on domain objects | Persistence, serialization, display, logging inside business objects; business validation only in UI | Move to separate objects; validate in the domain | — [CCC ch. 17] |
| Singletons / global classes | Global access point used everywhere | Pass the dependency; legacy: Introduce Static Setter first (`legacy-code-seams.md`) | — [CCC ch. 17; WELC ch. 9] |

## 6. Object-orientation abusers (design depth → object-design)

| Smell | Sign | Refactor | Ignore when |
|---|---|---|---|
| Switch Statements | Same switch/if-chain on a type code in several places | Extract + Move to the type owner, Type Code → Subclasses or State/Strategy, Replace Conditional with Polymorphism; null case → Null Object | Few cases in one method that won't change → Replace Parameter with Explicit Methods; the one switch inside a factory [Fowler ch. 3; RG Switch Statements] |
| Temporary Field | Field set only during one algorithm | Extract Class (method object); Null Object | — [Fowler ch. 3; RG] |
| Refused Bequest | Subclass ignores or throws on inherited members | Push Down to a sibling; Replace Inheritance with Delegation if it refuses the *interface* | "Nine times out of ten this smell is too faint to be worth cleaning" when only implementation is refused [Fowler ch. 3; RG] |
| Alternative Classes, Different Interfaces | Same job, different names/signatures | Rename, Move Method, Extract Superclass | Classes live in different libraries [Fowler ch. 3; RG] |
| Boolean argument | `upload(f, isPNG, isGIF)`; `f(x, false, true)` at call sites | Replace Parameter with Explicit Methods (`uploadPNG`), shared pre/post steps | — [RaS ch. 2; Fowler ch. 10] |

## 7. Other recipes worth naming

- **Long import list** → class depends on too much; split. [CCC ch. 11]
- **Too many live variables** → narrow scope, extract. [CCC ch. 11]
- **Cleverness** (tricks, nameless one-liners) → plain code. [CCC ch. 10]
- **Sequentially awaited independent promises** → await together. [CCC ch. 10]
- **Defensive validation sprinkled everywhere** → one validator, but audit each site: a missing check may be a bug *or* intentional. [RaS ch. 2]
