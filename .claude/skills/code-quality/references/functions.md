# Functions

## Shape

- **One thing.** A function does one thing if you can't extract another function from it whose name is more abstract than the lines it wraps. Extracting a one-liner into a name that only restates it adds nothing. [CC2 ch. 10]
- **Reads like one sentence.** A function either performs one task or composes other well-named functions. Read it aloud as a sentence; if the sentence needs parentheses and "unless", split ("find the owner's address, and if found, send a letter"). Check this after the first draft, before review. [GCBC ch. 2]
- **One level of abstraction.** Don't mix orchestration (loop over orders, decide policy) with low-level detail (string formatting, arithmetic, SQL). Mixed levels attract more detail over time. [CC2 ch. 7; GCBC ch. 2]
- **Stepdown order.** Place callees right after their callers so the file reads top to bottom, high level to low, like a newspaper article (headline, synopsis, then detail); each call descends one level. [CC2 ch. 7, 10, 11]
- **No abstraction roller coaster**: a high-level function whose first line resets two counters forces the reader down and back up; push such detail into a named step. [CC2 ch. 11]
- **Do it completely.** Each method should do one thing *and do it completely*; a caller should not have to call `a()` then remember `b()`. [PoSD ch. 9]
- **Make it work, then make it right.** Write the first version depth-first, then clean in tiny steps: change one thing, run the tests, revert on failure (seconds to a couple of minutes per step). Without fast, trusted tests the cleaning doesn't happen; write them first. Done means it reads well, not that it works. [CC2 ch. 7, 9, 11] (Full loop, timing and pitfalls: **refactoring** `references/safe-process.md`.)
- **Avoid deep nesting.** Use guard clauses / early returns. When branches don't end in a return (they set a variable used later), the function is doing two things: extract the first part, then flatten it. [GCBC ch. 5]
- **Conjoined methods are a red flag.** If you can't understand one function without reading another, merge them or redraw the boundary. [PoSD ch. 9]
- **Anonymous functions** only for short, self-explanatory logic; past two or three lines, or when the logic is non-obvious (bit masks) or reusable, name it. Functional style doesn't require inline lambdas. In a long pipeline, naming even one-liners (`filter(highlyRated).sort(byPrice)`) lets the flow read as a sentence; follow what the codebase does. [GCBC ch. 5; CC2 ch. 21]
- **Say it directly**: `return cond;`, not `if (cond) return true; else return false;`; no `else` after a `return`. [CC2 ch. 21]

### Disagreements: how small?

- *Clean Code*: extract till you drop; small, well-named functions in a named hierarchy help readers navigate. Tolerates some entanglement if each callee steps down one level. [CC2 ch. 10, App. "Debate"]
- *Good Code, Bad Code*: the threshold for extracting a function is "often quite low"; small functions are more readable and reusable. [GCBC ch. 2]
- *Code Complete*: the evidence doesn't favour very short routines; let a complex algorithm grow to 100–200 non-blank lines if cohesion, nesting, variable count and decision points stay manageable; past ~200 lines understandability breaks down. But don't refuse a two-line routine: a one-line conversion used in a dozen places later needed a divide-by-zero guard, three lines instead of thirty-six. [CCo ch. 7]
- *Philosophy of SW Design*: depth matters more than length. First make functions deep, then short enough to read; over-decomposition creates shallow, entangled functions. [PoSD ch. 9]
- **Apply:** split when the piece has a name more abstract than its body *and* can be understood without its caller. Don't split when the parts share so much context that a reader must jump back and forth. Don't fixate on line counts: ten clear lines beat one dense one. [GCBC ch. 5] Let cohesion, nesting depth, number of variables and decision points set the length, not a coding-standard limit. [CCo ch. 7]

## Cohesion [CCo ch. 7]

- **Aim for functional cohesion:** the routine does one operation its name fully describes (`ageFromBirthdate`). Routines with low cohesion had several times the defects in the studies cited.
- **Organizer routines are fine** (`startup()`, `handleEvent()`): they call other routines and do no work themselves. Name them for their purpose, not for the list of steps.
- **Flag-selected work is not cohesion:** `inputAll(kind)` doing one of three unrelated things is three routines (see "No flag arguments"). A dispatcher that only switches and calls is fine.
- **Split shared-data pairs:** "print the summary, then reset it" is two jobs; reset the data next to where it's created.
- **Hide sequences:** if two steps must happen in order (read top, decrement pointer), put them in one routine so the order isn't repeated at every call site.
- **Name a boolean test** (`isEligibleForRefund(order)`) when the condition is long; the main flow reads better and the test itself gets room to be clear.

## Arguments

- **Few arguments.** Beyond ~3, group related ones into an object (they are probably a data clump) or use named/keyword arguments. A long list often means a missing abstraction. [CC2 ch. 8; GCBC ch. 5] *Code Complete* puts the hard limit at about seven; the same routines needing the same data are a class waiting to happen. [CCo ch. 7]
- **Every parameter is used.** Remove unused ones (they correlated with higher defect rates); a parameter kept for an interface or override contract is the exception. Order them consistently across related routines (inputs, then in-out, then outputs; status/error last) — `fprintf` vs `fputs` putting the file at opposite ends is the classic trap. [CCo ch. 7]
- **Don't reuse a parameter as a working variable.** After `input = input * factor`, the name lies and a later edit will use the wrong value. Copy to a local, or mark parameters `const`/`final`. [CCo ch. 7]
- **Document parameter assumptions where they're made**, better still assert them: input/modified/output, units, ranges, values that must never appear, meaning of status codes. [CCo ch. 7]
- **Readable call sites.** `sendMessage("hi", 1, true)` can't be read without the definition. In order of preference: named arguments (or a destructured options object in TS/JS); descriptive types (`MessagePriority`, `RetryPolicy.ALLOW_RETRY` instead of int/bool); last resort `/* top= */ 10` comments, which can go stale. Don't count on IDE parameter hints: review and merge tools don't show them. [GCBC ch. 5]
- **Defaults and optional arguments:** a default that silently picks a policy (`validationPolicy = 'Normal'`) hides a decision from every caller; make it explicit (inject the policy) or use named arguments. If you keep defaults, they go after all required parameters. [CCC ch. 17]
- **No flag arguments.** A boolean parameter means the function does two things and is unreadable at the call site (`render(true)`). Split it (`getLongMonthNames()` / `getShortMonthNames()`), or use an enum. [CC2 ch. 8; GCBC ch. 5]
- **No output arguments.** Data goes in through parameters and out through the return value. Exception: idiomatic out-params in C/C++ codebases. [CC2 ch. 8; GCBC ch. 6]
- **Take only what you need** (`setTextColor(Color)`, not the whole `TextOptions`): otherwise a caller who only has a color must invent fake font and size values. Exception: if the function needs most of the object's fields (8 of 10), pass the object. [GCBC ch. 9] Decide by the interface's abstraction: if callers build an object only to fill three fields for the call (and unpack it after), pass the three values; if the parameter list keeps changing with more fields of the same object, pass the object. Setup/teardown code around a call is a sign the routine is badly shaped. [CCo ch. 7]
- **Every path returns a valid value.** Walk each branch; never return a pointer/reference to local data. [CCo ch. 7]
- **Functions return what their name says.** Use a function (named for its value: `printer.isReady()`) when returning that value is the point; otherwise a command (verb + object: `printDocument()`; in OO just `document.print()`). Prefer `status = report.format(out); if (status == OK)` over burying the call inside the `if`. [CCo ch. 7]
- **Critical parameters are required.** If the function can't do what its name says without a parameter, don't make it nullable and silently return: `displayLegalDisclaimer(null)` that does nothing lets signup proceed with no disclaimer. Make it non-null and let the caller handle absence explicitly. [GCBC ch. 6]

## Side effects and purity

- **Command–query separation.** A function either changes state or answers a question, not both. `if (set("user","bob"))` is ambiguous. [CC2 ch. 8; ODSG ch. 6] A query never calls a command down its chain. Exceptions: an atomic generator whose result is the point (`nextIdentity()` handing out sequence numbers under concurrency); and an HTTP create endpoint, which can still split into a command plus a read (generate the ID first, then fetch). [ODSG ch. 6]
- **Secondary effects go out as events.** If a command's honest name needs "and" (`changePasswordAndSendEmail`) and the second part isn't the main job, dispatch an event (`UserPasswordChanged`) and let a listener send the email; dispatch explicitly so readers see more happens. [ODSG ch. 7] Keep it in the method when the steps must succeed or fail together (reviewer judgment, not from the book).
- **No hidden side effects.** A getter that redraws, writes a cache, sends an email or does I/O surprises callers three ways: cost (a `getPixel()` that redraws, called per pixel, froze a screenshot for 47 minutes), broken assumptions (it undid a privacy redaction), and races when called from another thread. Remove the side effect, or name it (`redrawAndGetPixel()`). [CC2 ch. 8; GCBC ch. 6]
- **Don't mutate inputs.** Callers lend you their object (a filter that removed free-trial users from the caller's map disabled their services). Copy first. Exception: large data or constrained hardware where copying costs too much; then say so in the name and docs (`sortInPlace`). [GCBC ch. 6]
- **Temporal coupling** (must call `open` before `read`, `load()` then `init()`) should be hidden: expose one function that does the whole sequence, or a factory that only returns fully initialized objects. [CC2 ch. 8; GCBC ch. 3]
- **Return results; keep I/O and prompts at the edge.** A function that `print`s its result or calls `input()` mid-logic can't be reused by a script, test or another function (the life-expectancy rule behind a prompt couldn't be plotted for ages 0–99). Compute and return; let a thin outer layer read input and write output. [ACC ch. 7]
- **Purity is judged from outside.** Local mutation of an object created and discarded inside one call is fine; observable mutation is not. [CC2 ch. 7]

## Switches and enums

- A `switch` on a type tends to be duplicated across functions (price, points, label…), each of which must change when a type is added. Tolerable once, at the edge (e.g. a factory that creates polymorphic objects); otherwise replace with polymorphism or a lookup table. [CC2 ch. 7, 12]
- **Handle every enum value explicitly.** `if (x == GO_BUST) return false; return true;` treats every future value as safe. Use an exhaustive `switch` with no `default:` (a default silences the compiler's exhaustiveness warning) and throw after the switch for an unhandled value; add a test that calls the function with every value. [GCBC ch. 6]
- **Values from another system may be newer than your code**: still fail fast on unknown values rather than guessing. If the enum belongs to another team that adds values without notice and a crash would be worse, handle unknown values explicitly and log them. [GCBC ch. 6]
