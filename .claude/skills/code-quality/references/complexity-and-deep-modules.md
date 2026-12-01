# Complexity and deep modules

## Complexity [PoSD ch. 2–3]

- **Definition:** anything in the structure of the system that makes it hard to understand or modify.
- **Symptoms:** *change amplification* (a simple change touches many places), *cognitive load* (how much you must know to make a change), *unknown unknowns* (it isn't clear what must change; the worst one).
- **Causes:** dependencies and obscurity.
- **It's incremental.** No single shortcut ruins a system; hundreds do. Sweat the small stuff.
- **More lines can be simpler** if they reduce cognitive load. Don't measure simplicity by line count.
- **Two levers:** remove complexity (eliminate special cases, use names consistently) or encapsulate it (modules a reader can use without knowing their insides). [PoSD ch. 1]
- **Continuous redesign.** The first design of a component is rarely the best; when a change reveals a better structure, budget some of the change to move toward it. When you spot a red flag, stop and try alternatives before coding around it. [PoSD ch. 1]
- **Strategic, not tactical.** Tactical programming ("just get it working") piles up complexity. Spend a little extra on each change (roughly 10–20%) to improve the design.

## Deep modules [PoSD ch. 4–9]

- **Depth = functionality hidden ÷ interface size.** The best modules provide powerful behavior behind a simple interface (Unix `open/read/write/close`). Shallow modules (interface about as complex as the implementation) add cost without hiding anything.
- **Common case simple.** Design the interface so the most common use needs the least: sensible defaults, no required configuration of rarely-used features (Red flag: Overexposure).
- **Information hiding.** Each module encapsulates design decisions (formats, algorithms, protocols). When a decision shows up in several modules, that's *information leakage*.
- **Temporal decomposition is a trap.** Structuring code by the order of operations (read step, parse step, write step as separate classes) leaks the shared format into all of them. Group by knowledge, not by time.
- **Somewhat general-purpose.** Functionality reflects today's needs; the interface shouldn't be tied to one caller. Ask: what's the simplest interface that covers all current needs? In how many situations will this be used? Is it easy to use for my current needs?
- **Separate general-purpose from special-purpose code.** Push special cases up into callers or down into drivers, out of the general mechanism. Eliminate special cases where the general path can handle them.
- **Different layer, different abstraction.** Adjacent layers with the same abstraction are a smell: pass-through methods (a method that just forwards to one with the same signature) and pass-through variables (threaded through many layers just to reach one). Use a context object or rethink the split.
- **Pull complexity downward.** If either the module or its callers must deal with something, the module should, so the complexity is handled once. Don't push decisions to callers via config parameters they can't answer better than you.
- **Together or apart?** Bring code together when it shares information, when that simplifies the interface, or to eliminate duplication. Separate when it's general vs special-purpose.
- **Don't split what shares one idea.** Paragraph start and end detectors must agree on what a paragraph is; separate classes behind an interface add files and indirection and decouple nothing. [GCBC ch. 2; PoSD ch. 9]
- **Microservices don't remove the need for layers inside a service**; a service that "does one thing" still solves several subproblems. [GCBC ch. 2]
- **Design it twice.** For any important interface, sketch at least two quite different alternatives and compare them on ease of use for callers. [PoSD ch. 11]
- **Decide what matters, and make little matter.** Put what matters to callers in names, interfaces and key parameters; hide the rest. Minimize what matters: defaults for the common case, parameters computed automatically instead of exposed as config, exceptions handled low down. Two failure modes: treating too much as important (arguments irrelevant to most callers, the buffered/unbuffered split forced on every Java I/O user) and hiding something callers need (so every caller re-implements it). [PoSD ch. 21]
- **Code should be obvious.** Readers' first guess about behavior should be right. Watch for: event-driven flow with no visible link, generic containers (`Pair`) hiding meaning, declared type different from allocated type, code that violates reader expectations. [PoSD ch. 18]
- **Increments should be abstractions, not features.** Each feature should leave a good abstraction behind, not a special case bolted on. [PoSD ch. 19]

### Disagreement: thin layers or deep modules?

- *Good Code, Bad Code*: layers that are too thick are usually worse than layers that are too thin; when unsure, err thin (one class per subproblem). [GCBC ch. 2]
- *Clean Code*: splitting into small named classes doesn't add complexity, "they just move that complexity into nicely named places". [CC2 ch. 9]
- *Philosophy of SW Design*: shallow modules and classitis are the bigger risk; each module should hide much behind a small interface. [PoSD ch. 4]
- **Apply:** split out a subproblem when it has its own reason to change, its own reuse, or its own testing need (a scoring algorithm you want to swap or test in isolation), and the result hides something behind a simple interface. Keep it together when the pieces must share one idea or would only ever be used together. Both books reject splitting for its own sake.

Module and service boundaries at architecture level (granularity, "somewhat general-purpose" API design, design it twice for major decisions) → **design-decisions** (`references/modularity-and-boundaries.md`, `references/tradeoff-analysis.md`).

## Red flags and smells (quick scan)

| Red flag / smell | Means | Source |
|---|---|---|
| Shallow module | interface not much simpler than implementation | PoSD ch. 4 |
| Information leakage | one design decision reflected in several modules | PoSD ch. 5 |
| Temporal decomposition | structure follows execution order, not knowledge | PoSD ch. 5 |
| Overexposure | common use requires knowing about rare features | PoSD ch. 5 |
| Pass-through method / variable | layer adds nothing but forwarding | PoSD ch. 7 |
| Repetition / duplicate code | nontrivial code repeated | PoSD ch. 9; CC2 ch. 8 |
| Special-general mixture | special cases tangled into general mechanism | PoSD ch. 9 |
| Conjoined methods | can't understand one without the other | PoSD ch. 9 |
| Comment repeats code / Implementation docs in interface | see comments-and-docs | PoSD ch. 13 |
| Vague name / Hard to pick name / Hard to describe | design is unclear | PoSD ch. 14–15 |
| Nonobvious code | behavior can't be understood quickly | PoSD ch. 18 |
| Long function, mixed abstraction levels | see functions | CC2 ch. 7 |
| Large class, several reasons to change | see objects-and-data | CC2 ch. 13 |
| Long parameter list, flag argument | see functions | CC2 ch. 8 |
| Feature envy, data clumps, primitive obsession | see objects-and-data | CC2 ch. 13; GCBC ch. 7–8 |
| Message chains (trainwrecks) | `a.b().c().d()` | CC2 ch. 12; PP Tip 46 |
| Shotgun surgery | one change edits many unrelated files | (change amplification) PoSD ch. 2 |
| Speculative generality | unused hooks or abstractions "for later" | CC2 ch. 18 |
| Repeated switch on type | see functions | CC2 ch. 7, 12 |

The full smells catalog with fixes will live in the **refactoring** skill.
