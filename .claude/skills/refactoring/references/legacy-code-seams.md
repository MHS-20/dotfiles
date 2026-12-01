# Legacy code: seams and getting under test

Legacy code = code without tests. Contents: 1. The dilemma and the algorithm · 2. Seams · 3. Where to test · 4. Characterization tests (minimum) · 5. Can't test it now: sprout and wrap · 6. Getting a class/method into a harness · 7. Dependency-breaking techniques · 8. Big classes, monster methods, duplication · 9. Special cases

## 1. The dilemma and the algorithm

- **The dilemma:** "When we change code, we should have tests in place. To put tests in place, we often have to change code." [WELC ch. 2]
- **Algorithm:** identify change points → find test points → break dependencies → write tests → make changes and refactor. Leave each episode with the feature *and* its tests; tested islands grow. [WELC ch. 2]
- **First incisions are conservative.** Preserve signatures (copy whole parameter lists), lean on the compiler, change as little as possible, pair. *Why:* Feathers' own attempts to "improve design while breaking dependencies" produced mistakes found much later. Accept scars (a public method, a test subclass); heal them once covered. [WELC ch. 2, 4, 23]
- **"Edit and pray" isn't care.** Work with a vise of tests, at the finest grain you can get feedback from in seconds. [WELC ch. 2, 7]

## 2. Seams

- **Seam:** "a place where you can alter behavior in your program without editing in that place"; every seam has an **enabling point** where the choice is made; production and test source stay identical. [WELC ch. 4]
- **Prefer object seams** (pass an object, override a method in a test subclass). Link seams (classpath, stub library) and preprocessor seams (`#ifdef TESTING`) only for pervasive dependencies with no better option. *Why:* they're implicit, the enabling point lives in build scripts, and tests that depend on them are hard to maintain. Make test vs production build differences obvious. [WELC ch. 4, 19]
- **A call is a seam only if something outside the method decides the target.** `new FormulaCell()` inside the method is not; `cell` passed as an argument is. [WELC ch. 4]
- **Sensing vs separation:** break dependencies to *see* effects (fake records what was called) or to *run* the code at all. Fakes are usually enough; mocks when you need many. (fake/mock depth → **testing** `references/mocks-and-test-doubles.md`) [WELC ch. 3]

## 3. Where to test

- **Reason forward from the change** with an effect sketch: effects propagate via return values, mutated arguments, and globals/statics (plus language specifics: subclasses seeing protected fields, `mutable` in C++ const methods). Find all clients, including super/subclasses. [WELC ch. 11]
- **Interception points close to the change** — each hop between change and test is a step in an argument you can get wrong. Verify by breaking the change point and seeing the test fail. [WELC ch. 12]
- **Pinch points** — a narrow spot (often one public method) where tests catch effects of many changes; use for clusters, then replace with narrower unit tests. Don't let these grow into slow mini-integration tests. No pinch point → you're changing too much at once. [WELC ch. 12]
- **Encapsulation vs coverage:** when they conflict, bias to coverage; it usually buys more encapsulation later. [WELC ch. 11]

## 4. Characterization tests (what refactoring needs; depth → **testing** `references/testing-legacy-code.md`)

- **Recipe:** put the code in a harness, assert something you know is wrong, let the failure tell you the actual value, assert that. Repeat until you understand the area *and* the tests would catch mistakes in your planned change. [WELC ch. 13]
- **They document, they don't judge.** Surprising behavior → keep the test, mark it suspicious, escalate. Deployed code: someone may depend on the "bug". [WELC ch. 13]
- **Method use rule:** before using a legacy method, check for tests; if none, write them. [WELC ch. 13]
- **Sensing variable:** a temporary field set in a branch to prove a test reaches it; delete after the session. [WELC ch. 22]

## 5. Can't test the old code now: sprout and wrap

| Technique | Use when | Cost |
|---|---|---|
| **Sprout Method** | New behavior expressible as new code in one place; write the call first (commented), TDD the method, enable | Old method stays untested ("in limbo") [WELC ch. 6] |
| **Sprout Class** | Class can't be instantiated in reasonable time | Conceptual sprawl; name it to fit existing concepts [WELC ch. 6] |
| **Wrap Method** | New behavior must happen before/after every call (logging, notifications) | Old body needs a new, often poor name [WELC ch. 6] |
| **Wrap Class** | Independent behavior, or the class is too big to grow | Decorators stacked deep are hard to read; use sparingly [WELC ch. 6] |

- **Choose:** sprout when the existing method reads as a clear algorithm; wrap when the new behavior is as important as the old. [WELC ch. 6]
- **Caveat for all:** "unless you cover the code that calls it, you aren't testing its use." [WELC ch. 6]
- **Then confront the beast.** Sprouts left forever become fear; once the class is in a harness, fold them in. [WELC ch. 8]
- **Programming by difference** (subclass + override to pass a test fast) is fine as a step; refactor before the second variant, because subclasses don't combine. Keep hierarchies normalized: avoid overriding concrete methods. [WELC ch. 8]

## 6. Getting a class or method into a harness

- **Just try to construct it in a test;** the compiler lists what's missing. [WELC ch. 9]
- **Irritating parameter** → Extract Interface + fake; **Pass Null** in tests only, never in C/C++ without null-deref detection, never in production. [WELC ch. 9]
- **Hidden dependency** (constructor does `new`) → Parameterize Constructor, keeping the old signature delegating. **Construction blob** → Extract and Override Factory Method (not in C++ constructors), Supersede Instance Variable (last resort; never call it in production). [WELC ch. 9]
- **Globals/singletons** → Introduce Static Setter or reset in setUp/tearDown; relax the private constructor; guard with a build check that the setter isn't used in production code. Then reduce global access over time. [WELC ch. 9, 25]
- **Private method you need to test** → test through the public method; if you must test it, it probably belongs on another class where it can be public; protected + testing subclass as a fair trade. Don't keep reflection-on-privates tests. [WELC ch. 10]
- **Sealed/final library types** → Adapt Parameter, Skin and Wrap the API. [WELC ch. 10, 14–15]
- **Undetectable side effects (GUI does everything)** → extract commands/queries named from the class's perspective, then override in a test subclass; awkward names are fine for now. [WELC ch. 10]
- **Speed:** each module should build and run its tests in under ~10 s; extract interfaces to stop recompiles. [WELC ch. 7]

## 7. Dependency-breaking techniques (done without tests; preserve signatures, lean on the compiler)

| Problem | Technique |
|---|---|
| One awkward call (static/global) | Extract and Override Call |
| Object created in constructor | Parameterize Constructor; Extract and Override Factory Method (Java/C#); Extract and Override Getter / Supersede Instance Variable (C++) |
| Object created in a method | Parameterize Method |
| Parameter hard to build/fake | Extract Interface (safest; compiler finds every needed method — beware C++ non-virtual methods), Extract Implementer, Adapt Parameter (narrow interface for API types), Primitivize Parameter (back to the wall) |
| Method uses no instance data | Expose Static Method |
| Long method / uses instance data | Break Out Method Object |
| Globals / singletons / static cling | Encapsulate Global References, Introduce Static Setter, Replace Global Reference with Getter, Introduce Instance Delegator |
| Bad deps unrelated to the code you need | Pull Up Feature (to an abstract base), Push Down Dependency (to an environment-named subclass) |
| Pervasive C/procedural deps | Link Substitution, Definition Completion, Replace Function with Function Pointer, Template/Text Redefinition |
| Core of many techniques | Subclass and Override Method: smallest set of overrides; existing methods first |

"These techniques do not immediately make your design better … some … will make you flinch." Follow up with test-supported refactorings. [WELC ch. 25]

## 8. Big classes, monster methods, duplication

- **Big class:** stop growing it (sprout); find responsibilities by grouping methods, looking at hidden (private) methods, decisions that might change, feature sketches (which methods use which fields), one-sentence primary responsibility, current work. Extract at the implementation level first (delegate), interface level later. Share the map with the team; break the class as changes need it, not in a binge — binges break stability. [WELC ch. 20]
- **Extract Class without tests:** move fields to a section; extract bodies to `MOVING_`-prefixed methods; **text-search the class and all subclasses** for field uses (compiler misses shadowing); move; drop prefixes. Never move an overriding method directly. [WELC ch. 20]
- **Monster method:** bulleted → find sequences; snarled → skeletonize (extract condition and body separately). With a tool: only tool edits until tests exist. Without: extract small, low-coupling-count chunks (values in + out; 0 is safest), sensing variables, glean dependencies (test the critical logic, extract the rest), method object. Extract to the current class first, move later; be ready to redo extractions. [WELC ch. 22]
- **Duplication:** start with tiny extractions; extract the differences until two methods are identical, then pull up; abbreviations and inconsistent names go too. [WELC ch. 21]
- **No structure:** tell the system's story in a few concepts; prefer changes that keep the story true; compare conversation concepts with code. [WELC ch. 17]
- **Overwhelmed:** a big rewrite team chases the moving old system; instead get the ugliest classes under test together. [WELC ch. 24]

## 9. Special cases and disagreements

- **Breaking encapsulation for tests** (WELC) vs "expose behavior, not data" (object-design). **Apply:** allowed as a temporary incision when it's the safest way in; prefer moving the method to a class where public is natural; remove reflection hacks.
- **Sprout/Wrap Class add classes** vs Lazy Class (Fowler). **Apply:** fine while the old class can't be tested; revisit once it can.
- **Procedural code:** get a large chunk under test via a pinch point and link seam first; add new behavior as new pure functions with thin dependency wrappers. [WELC ch. 19]
