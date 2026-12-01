# Variables and control flow

Statement-level rules: how variables live and how control moves. Most defects here come from state that is alive too long, flags with hidden meanings, and nesting a reader can't hold in their head. [CCo ch. 10, 19]

## Contents

- Variables: scope, initialization, one purpose
- Numbers and literals
- Statement order
- Conditionals and switches
- Boolean expressions
- Loops
- Nesting, early returns, recursion
- Tables instead of logic
- Complexity budget

## Variables: scope, initialization, one purpose [CCo ch. 10]

- **Smallest scope, shortest life.** Declare each variable where it's first needed and initialize it in the same statement; widen scope only when forced (loop → function → private field → module; global last). The lines between uses are a window in which someone can change or misread it. Shrinking scope later is much harder than widening it.
- **Initialize right before use, not at the top.** A block of initializations at the top suggests every variable is used everywhere, and breaks when someone wraps the code in a loop: the counter or accumulator is no longer reset. Put a loop's setup immediately before the loop.
- **`const`/`final`/`val` by default.** A variable assigned once can't be changed by accident.
- **One variable, one purpose.** Don't reuse `temp` for a discriminant and then a swap. No hidden meanings: a `pageCount` that is `-1` on error, a `customerId` above 500,000 meaning "delinquent" is an integer moonlighting as a boolean; use a separate field, an enum or an optional. (Same rule as "no magic values" in `error-handling.md`.)
- **Remove unused variables and parameters**; heed compiler/linter warnings about them (they correlated with higher defect rates). Turn implicit declarations off (`Option Explicit`, `"use strict"`, `set -u`).
- **Don't assume a value survives** across calls or scopes unless the language guarantees it. Data used far from where it was set is suspect.
- **Bind as late as the requirements need, no later.** A literal (`0xFF`) < a named constant < a config value read at startup < a value read per use: each step adds flexibility and complexity. Named constants are nearly free; add runtime configurability only where someone actually needs to change the value without a release. [CCo ch. 10; PP Tip 55]

## Numbers and literals [CCo ch. 12]

- **Only `0` and `1` appear as bare literals;** everything else gets a name, even "safe" ones (`12` → `MONTHS_PER_YEAR`, or iterate the `Month` enum). Use the named constant everywhere: a constant in one place and the literal elsewhere is worse than either, because the next change misses the literal. (Naming: `naming.md`.)
- **Integer overflow, including intermediate results.** Estimate the largest value of every term: `1_000_000 * 1_000_000 / 1_000_000` printed `-727` in 32-bit `int`. Use a wider type or a checked/saturating operation where inputs can grow (counters, money in cents, timestamps in ms), and plan for growth over the system's life.
- **Integer division:** `10 * (7 / 10)` is 0; divide last. Guard every division whose denominator can be zero.
- **Floating point:** never compare with `==` (0.1 added ten times is not 1.0); compare with a tolerance scaled to the magnitudes and units (0.9 L split three ways and summed back gives 0.8999999999999999; 10⁻⁴ L, about a drop, is a sensible tolerance for containers of tens of litres). [SGS ch. 5] Adding numbers of very different magnitude loses the small ones; sum small to large. **Money and anything that must balance exactly** uses a decimal type or integer minor units (cents) wrapped in a type, never binary floats.
- **Make conversions explicit** and convert before comparing mixed types; treat compiler warnings about them as errors. Don't rely on silent "magic corrections": `1 + 'Hello'` concatenates, a JS `Date` with day 31 in February rolls into March; validate and fail instead. [CCC ch. 6]
- **Conditions are booleans.** In languages with truthy/falsy values, `if count:` / `if (items.length)` is false for a legitimate `0` or `""`; compare explicitly (`count is not None`, `items.length > 0`) when zero or empty is a valid value. [CCC ch. 24]
- **An enum instead of a boolean** as soon as there are more than two outcomes (success / recoverable failure / fatal), and handle unknown enum values (see Conditionals).

## Statement order [CCo ch. 14]

- **Make order dependencies visible.** `computeMarketing()` that secretly initializes the data `computeSales()` uses is a trap. In order of preference: remove the dependency; make it visible in the data flow (`data = init(); data = computeMarketing(data); ...`); name it (`initExpenseData()`); comment it; for critical code, assert the precondition (`assert initialized`). Independent inputs signal independent steps.
- **Read top to bottom, grouped by subject.** Do everything for `marketing`, then everything for `sales`, not interleaved: references stay close and each group is ready to become a function. Test: draw boxes around related statements; boxes should nest, not overlap.

## Conditionals and switches [CCo ch. 15, 19; GCBC ch. 6]

- **Make the nominal path obvious.** Handle errors with guard clauses (preferred; see Nesting) or keep the normal case in the `if` and errors in the `else`, consistently. Don't mix normal and error cases at random depths.
- **Think about the `else`.** Many `if`s without `else` are missing one; when the `else` is deliberately empty and that isn't obvious, say why. Check `<` vs `<=` at the boundary, and check you haven't swapped the branches.
- **Name complex tests.** `if (isEligibleForRefund(order))` over a five-term expression, even if used once: the function name documents the intent and can't go stale like a comment. Intermediate booleans (`allDataRead`, `legalLineCount`) also work, as do named local variables for the parts of a long arithmetic expression (extract variable: `size1`, `tot1`, `tot2` instead of one expression with repeated `group.size()` calls). [SGS ch. 7]
- **`if`-chains:** most common case first; a final `else` that fails loudly for the unexpected. Prefer a `switch`/`match` when the language supports the cases well.
- **`switch`:** keep each case to a call or a few lines; switch only on real values (switching on the first character of a command runs `copy` for "cement"); no fall-through, or mark it explicitly.
- **Default branch:** for an enum the compiler can check exhaustively, omit `default` and fail after the switch, so adding a value is a compile error [GCBC ch. 6]. Otherwise make `default` detect the unexpected (assert in development, log and fail safely in production), and never use it to hide the last real case. [CCo ch. 15]

## Boolean expressions [CCo ch. 19]

- Compare booleans implicitly (`if (!done)`, not `done == false`); compare numbers, pointers and strings explicitly (`balance != 0`, `ptr != null`). Use real booleans, not `0`/`1`.
- **Say it positively.** `if (statusOk)` over `if (!statusOk) … else …`; rename to flip a negative (`errorDetected`); apply De Morgan to remove stacked negations.
- **Parenthesize** anything that mixes operators; nobody should need the precedence table.
- **Number-line order:** `MIN <= i && i <= MAX`, `i < MIN || MAX < i`.
- **Short-circuit guards** (`d != 0 && x / d > MIN`) are fine in languages that guarantee them, in the right order; when the guard is subtle, nest the test instead. Don't use `&&`/`||` as a shortcut for a side effect (`isValid && save()`): write an `if`. [CCC ch. 14]
- Know value vs reference equality in your language (`equals` vs `==` in Java, `is` vs `==` in Python). Override equality and hashing together and on the same fields; a `hashCode` inconsistent with `equals` makes hash maps report present objects as missing. [CCC ch. 13]

## Loops [CCo ch. 16]

- **Prefer the simplest form:** `for-each`/iterators/collection operations over index arithmetic; a counted `for` for simple counting; `while` when the exit depends on something inside. Don't cram unrelated statements into a `for` header, and never modify a `for` index to force an exit. Pick the most specific construct that fits (least privilege): a for-each can't run out of bounds; use a stream/pipeline when it filters or transforms (or parallelizes), not merely to loop. [SGS ch. 7]
- **The loop is a black box:** state its exit condition at the top where possible; put setup immediately before it and housekeeping (increments) at one end.
- **One job per loop.** Two loops doing one thing each beat one loop doing two; merge them only when measurement shows it matters.
- **Avoid loop-and-a-half duplication** (the same "read next" before the loop and at its end drifts apart): use `while (true) { read; if (done) break; process; }` with the exit conditions in one place.
- **Don't rely on the index after the loop**; record what you need (`found = true; break;`).
- **Don't modify a collection while iterating it** (removing from a list inside its for-each fails or skips elements, sometimes far from the loop): iterate a copy or use `removeIf`/a filter. [CCC ch. 13]
- **Make sure it ends.** Walk the first, a middle, and the last iteration; don't fix off-by-one errors by flipping `<` to `<=` until it passes. Integer counters only: a float counter can stop increasing (adding 1.0 to 26,742,897.0) and never terminate. For loops whose non-termination would be catastrophic (traversing a possibly cyclic structure), add a safety limit.
- **`break`/`continue`:** `continue` for a filter at the top of the body is fine; many `break`s mean the loop wants to be split. A misplaced `break` that left a `switch` instead of an `if` took New York City's phone system down for 9 hours in 1990. Use labeled breaks where available. If you can't defend a `break`, restructure.
- **Size:** if a loop doesn't fit on a screen (rarely over 15–20 lines), move its body into a function; nesting deeper than three levels needs restructuring.
- **Index names:** `i` only in short, unnested loops; nested loops get `row`/`column`, `month`/`payCodeIdx` (see `naming.md`).

## Nesting, early returns, recursion [CCo ch. 17, 19; GCBC ch. 5]

- **Three levels of nesting is the practical limit.** Ways out, roughly in order of preference: guard clauses (early return/`continue`); extract the nested body into a function (keep the branching visible in the caller, move each branch's body out); turn nested ifs into a flat `if/else if` chain or a `switch` (`if (quantity > 1000) … else if (quantity > 100) …`); polymorphism with a factory; a lookup table; flatten nested callbacks into a sequence of `await`s (or promise chain) with one error handler [CCC ch. 6]; or rethink the design. Deep nesting usually means the problem isn't understood well enough yet. A flat list of guarded returns is easier to trace than a nested tree even if it repeats a condition (`x > y` tested in several guards); the repetition is cheap. [ACC ch. 4]
- **Early returns** are the right tool for preconditions and "found it". *Disagreement:* *Code Complete* prefers few returns and views `break`/`continue`/`return` "with a critical eye" (single-entry/single-exit), while *Good Code, Bad Code* and Fowler's guard clauses favour them. **Apply:** guard clauses at the top and returns once the answer is known; avoid returns buried in the middle of a long function, where a reader at the bottom can miss them. [CCo ch. 17; GCBC ch. 5; ODSG ch. 5]
- **Cleanup on error paths** uses the language's structured form (`try/finally`, `with`, `defer`, RAII), not duplicated cleanup or `goto`. In C, a single forward `goto cleanup` is the accepted idiom; follow the codebase. [CCo ch. 17]
- **Recursion** only where the problem is naturally recursive (tree walks, divide-and-conquer, backtracking). Guarantee termination (visited set, base case); keep it within one function (A→B→A is hard to see); bound the depth when input controls it, since stack size is limited. Factorials and Fibonacci are loops. [CCo ch. 17]

## Tables instead of logic [CCo ch. 18]

- When a decision is a mapping from inputs to values (days per month, rates by age × plan × region, a state machine's transitions, message formats), put it in a table/map and look it up. A table is shorter, easier to check against the spec, and can move to configuration when the business changes the numbers. [CCo ch. 18; PP Tip 79]
- For a few simple branches, plain `if`/`switch` is clearer; tables win as the logic grows.
- A table of handlers can also replace a class hierarchy when the variation is just data: 20 message types became one field-type table and one interpreter. Inheritance doesn't make a design good; the right data structure might.
- **Ranges** (grades, tax brackets): store the upper bounds and search them; check every boundary (`<` vs `<=`) and the top bucket. Put any key transformation (`keyFromAge(age)`) in one function, never repeated inline.

## Complexity budget [CCo ch. 19]

- Count decision points (1 + each `if`, `while`, `for`, `&&`, `||`, `case`): 0–5 fine; 6–10 look for a simplification; over 10, split or redesign. It's a warning sign, not a law: a flat `switch` mapping 15 commands can be the clearest form. Which metric (decision points, cyclomatic, NPath) matters less than tracking one in the IDE or CI. [ACC ch. 4]
- Splitting doesn't reduce total complexity; it reduces what a reader must hold at once, which is the point.
