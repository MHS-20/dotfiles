# Complexity and deep modules

## Complexity

- **Definition:** anything in the structure of the system that makes it hard to understand or modify.
- **Symptoms:** *change amplification* (a simple change touches many places), *cognitive load* (how much you must know to make a change), *unknown unknowns* (it isn't clear what must change; the worst one).
- **Causes:** dependencies and obscurity.
- **It's incremental.** No single shortcut ruins a system; hundreds do. Sweat the small stuff.
- **More lines can be simpler** if they reduce cognitive load. Don't measure simplicity by line count.
- **Two levers:** remove complexity (eliminate special cases, use names consistently) or encapsulate it (modules a reader can use without knowing their insides).
- **Continuous redesign.** The first design of a component is rarely the best; when a change reveals a better structure, budget some of the change to move toward it. When you spot a red flag, stop and try alternatives before coding around it.
- **Strategic, not tactical.** Tactical programming ("just get it working") piles up complexity. Spend a little extra on each change (roughly 10–20%) to improve the design.

## Deep modules

- **Depth = functionality hidden ÷ interface size.** The best modules provide powerful behavior behind a simple interface (Unix `open/read/write/close`). Shallow modules (interface about as complex as the implementation) add cost without hiding anything.
- **Common case simple.** Design the interface so the most common use needs the least: sensible defaults, no required configuration of rarely-used features (Red flag: Overexposure).
- **Information hiding.** Each module encapsulates design decisions (formats, algorithms, protocols). When a decision shows up in several modules, that's *information leakage*.
- **Temporal decomposition is a trap.** Structuring code by the order of operations (read step, parse step, write step as separate classes) leaks the shared format into all of them. Group by knowledge, not by time.
- **Somewhat general-purpose.** Functionality reflects today's needs; the interface shouldn't be tied to one caller. Ask: what's the simplest interface that covers all current needs? In how many situations will this be used? Is it easy to use for my current needs?
- **Separate general-purpose from special-purpose code.** Push special cases up into callers or down into drivers, out of the general mechanism. Eliminate special cases where the general path can handle them.
- **Different layer, different abstraction.** Adjacent layers with the same abstraction are a smell: pass-through methods (a method that just forwards to one with the same signature) and pass-through variables (threaded through many layers just to reach one). Use a context object or rethink the split.
- **Pull complexity downward.** If either the module or its callers must deal with something, the module should, so the complexity is handled once. Don't push decisions to callers via config parameters they can't answer better than you.
- **Together or apart?** Bring code together when it shares information, when that simplifies the interface, or to eliminate duplication. Separate when it's general vs special-purpose.
- **Don't split what shares one idea.** Paragraph start and end detectors must agree on what a paragraph is; separate classes behind an interface add files and indirection and decouple nothing.
- **Microservices don't remove the need for layers inside a service**; a service that "does one thing" still solves several subproblems.
- **Design it twice.** For any important interface, sketch at least two quite different alternatives and compare them on ease of use for callers.
- **Decide what matters, and make little matter.** Put what matters to callers in names, interfaces and key parameters; hide the rest. Minimize what matters: defaults for the common case, parameters computed automatically instead of exposed as config, exceptions handled low down. Two failure modes: treating too much as important (arguments irrelevant to most callers, the buffered/unbuffered split forced on every Java I/O user) and hiding something callers need (so every caller re-implements it).
- **Code should be obvious.** Readers' first guess about behavior should be right. Watch for: event-driven flow with no visible link, generic containers (`Pair`) hiding meaning, declared type different from allocated type, code that violates reader expectations.
- **Increments should be abstractions, not features.** Each feature should leave a good abstraction behind, not a special case bolted on.

### Disagreement: thin layers or deep modules?

- *Good Code, Bad Code*: layers that are too thick are usually worse than layers that are too thin; when unsure, err thin (one class per subproblem).
- *Clean Code*: splitting into small named classes doesn't add complexity, "they just move that complexity into nicely named places".
- *Philosophy of SW Design*: shallow modules and classitis are the bigger risk; each module should hide much behind a small interface.
- **Apply:** split out a subproblem when it has its own reason to change, its own reuse, or its own testing need (a scoring algorithm you want to swap or test in isolation), and the result hides something behind a simple interface. Keep it together when the pieces must share one idea or would only ever be used together. Both books reject splitting for its own sake.

Module and service boundaries at architecture level (granularity, "somewhat general-purpose" API design, design it twice for major decisions) → **design-decisions** (`references/modularity-and-boundaries.md`, `references/tradeoff-analysis.md`).

## Red flags and smells (quick scan)

| Red flag / smell | Means |
|---|---|
| Shallow module | interface not much simpler than implementation |
| Information leakage | one design decision reflected in several modules |
| Temporal decomposition | structure follows execution order, not knowledge |
| Overexposure | common use requires knowing about rare features |
| Pass-through method / variable | layer adds nothing but forwarding |
| Repetition / duplicate code | nontrivial code repeated |
| Special-general mixture | special cases tangled into general mechanism |
| Conjoined methods | can't understand one without the other |
| Comment repeats code / Implementation docs in interface | see comments-and-docs |
| Vague name / Hard to pick name / Hard to describe | design is unclear |
| Nonobvious code | behavior can't be understood quickly |
| Long function, mixed abstraction levels | see functions |
| Large class, several reasons to change | see objects-and-data |
| Long parameter list, flag argument | see functions |
| Feature envy, data clumps, primitive obsession | see objects-and-data |
| Message chains (trainwrecks) | `a.b().c().d()` |
| Shotgun surgery | one change edits many unrelated files |
| Speculative generality | unused hooks or abstractions "for later" |
| Repeated switch on type | see functions |

The full smells catalog with fixes will live in the **refactoring** skill.
