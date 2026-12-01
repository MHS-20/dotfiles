# Designing test cases: specification, boundaries, structure, properties

How to pick *which* inputs to test so the suite finds bugs with the fewest tests. Contents: 1. The systematic loop · 2. Partitions (specification-based testing) · 3. Boundaries · 4. Combining partitions · 5. Classes of data worth trying · 6. Structural testing (code-driven) · 7. Property-based testing · 8. Contracts and error cases · 9. Choosing concrete values · 10. Disagreements

## 1. The systematic loop

- **Write the feature, then switch to "testing mode" and work a checklist; creativity comes last.** Steps: understand the requirement (inputs, outputs, domains) → explore the code if you didn't write it → partitions → boundaries → combine → automate → add creative cases. *Why:* ad hoc "follow your instincts" testing missed an ascending-order input that crashed a planning-poker feature in production; the systematic pass found it, plus an all-identical-estimates case the product owner hadn't thought of. [EST ch. 1–2]
- **Start from the requirements, then use the code to find what the requirements didn't say, then revisit the requirements.** *Why:* spec-based tests miss implementation-specific branches (leftPad's pad-length boundary); code-only tests miss behavior that's absent from the code (carry to a new most-significant digit). [EST ch. 2–3; SGS ch. 6]
- **Plan tests at requirements/design time, and keep a list of the errors you (and your team) make most.** *Why:* tests based on mistaken assumptions are common; an error checklist makes "error guessing" systematic. [CCo ch. 22; EST ch. 1]
- **Stop when you've been through all the steps a couple of times and can't find an untested case; go further where failure is costly.** [EST ch. 2; Fowler ch. 4]

## 2. Partitions (specification-based testing)

- **Divide each input's domain into classes the program treats the same; test one value per class.** Look at each input alone, at inputs in combination, and at each class of output. *Why:* "abcd"/a/d and "xyzw"/x/w exercise the same logic; a second one adds cost, not information. Thinking about outputs (null, empty, one, many) surfaces input cases you missed. [EST ch. 2; CCo ch. 22; SGS ch. 6]
- **Type-based partitions to always consider:** numbers {negative, 0, positive} (+ infinity/NaN for floats); strings and collections {null, empty, one, many}; plus duplicates, all-identical, order (sorted, reversed, shuffled). [SGS ch. 6; EST ch. 1–2]
- **Contract- and domain-based partitions find more:** the precondition and postcondition name the interesting classes (connected vs isolated container; withdrawal ≤ balance vs > balance), and domain knowledge adds what the spec omitted (carry propagation in digit-list addition). *Why:* spec-only analysis of `add(left, right)` found nothing about carries; the bug was a carry into a new digit (99 + 1). [SGS ch. 6; EST ch. 2]
- **Include the object's state as an input.** A cart with 0, 1, many items; a full vs non-full bounded set. [EST ch. 2; SGS ch. 6]

## 3. Boundaries

- **Test both sides of every boundary: the on point (the value in the condition) and the off point (the nearest value on the other side).** `x >= 10` → 10 and 9; `x == 10` → 10, 9 and 11; `x < max` → max−1, max, max+1. In/out points are optional extras. *Why:* `>` vs `>=` and off-by-one are among the most common bugs, and they only show near the boundary. [EST ch. 2, 9; CCo ch. 22; Fowler ch. 4]
- **Find boundaries between partitions, including hidden ones:** empty → one element, no substring between tags → one substring, first/last/after-last element, empty file. [EST ch. 2; Fowler ch. 4]
- **Test compound boundaries: combinations that push a computed value to an extreme.** *Why:* 500 employees each earning $250,000 can overflow totals that each individual salary doesn't. [CCo ch. 22]
- **Code makes boundaries explicit: read each `if` and test its on/off points; for SQL, the `WHERE value >= ?` parameter and parameter − 1.** [EST ch. 3, 9]
- **Loops: zero, one, and several iterations** (more than one "several" case if the count matters). [EST ch. 3]

## 4. Combining partitions

- **Don't take the full cross product.** Test exceptional partitions (null, empty, invalid) once each; combine only partitions that may interact. *Why:* four inputs × four or five classes = 320 tests for `substringsBetween`; pruning gave 21 that missed nothing. [EST ch. 2; SGS ch. 6]
- **Pick a combination criterion deliberately:** All Combinations (small, independent characteristics), Each Choice (every block at least once), Base Choice (a typical base, vary one characteristic at a time). Remove infeasible combinations (36 → 9 for `connectTo`). [SGS ch. 6]
- **A precondition-violating value needs one test, not one per combination.** [SGS ch. 6]
- **Too many combinations at method level = split the method.** *Why:* two smaller contracts have fewer combinations each. [EST ch. 2, 7]
- **For polymorphic collaborators, test each alternative; test combinations only where alternatives interact.** *Why:* 3 abstractions × 3 subclasses = 9 alternatives but 27 combinations. [Fowler ch. 4]

## 5. Classes of data worth trying

| Bad data | Good data |
|---|---|
| Too little / none (empty, null) | Nominal, middle-of-the-road values |
| Too much (100,000,000 employees) | Minimum normal configuration (empty document) |
| Wrong kind (negative employee count) | Maximum normal configuration (largest advertised size) |
| Wrong size | Compatibility with old data and old versions |
| Uninitialized | |

[CCo ch. 22]

## 6. Structural testing (code-driven)

- **After spec-based tests, run coverage, and for each uncovered piece decide consciously: missed partition → add a test; dead code → delete; untestable defensive check → accept.** [EST ch. 3; UT ch. 11]
- **Pick the criterion by risk:** branch coverage by default; condition + branch for compound conditions (each condition true and false *and* the decision both ways); **MC/DC** when an expression is too complex to split — each condition shown to flip the outcome independently, usually N + 1 tests instead of 2^N. *Why:* SQLite reached 100% MC/DC "and stopped getting bug reports from Android"; a 76-condition flight-simulator expression can't be path-tested. Better yet, split complex conditions. [EST ch. 3, 7]
- **Basis testing gives the minimum number of cases:** 1 + each `if`/`while`/`for`/`and`/`or` + each `case` (+1 without default), then make each decision true and false. **Data-flow testing** adds every defined-used pair, after checking for anomalies (defined-defined, killed-used). [CCo ch. 22]
- **Structural testing alone is weak.** *Why:* four tests reached 100% branch coverage of clump counting yet missed multiple clumps and a clump at the end. [EST ch. 3]
- **SQL:** partition the selected data (no rows, duplicate rows, ≥ 2 groups per GROUP BY, subqueries returning 0/1/many incl. null, aggregates over equal and different values), use three-valued logic for nulls, check null/empty output columns and DB constraints. [EST ch. 9]

## 7. Property-based testing

- **Use property-based tests when example tests leave you unsure: state a property, let the framework generate many inputs and shrink counterexamples.** Properties come from contracts and invariants: sort keeps length and orders elements; stock taken + stock left = original. *Why:* the author of the code and of the example tests shares the same wrong assumption; a generator doesn't (it found `in_stock` checked "≥ 1" instead of "≥ quantity"). [PP Tip 71; EST ch. 5; CCo ch. 22]
- **Turn every failing generated case into a plain regression test.** *Why:* the next random run may never generate it again. [PP Tip 71]
- **Build oracles without re-implementing the code:** generate data where the answer is known by construction (insert a value guaranteed absent elsewhere at a random index; add known lowest/highest estimates then shuffle). [EST ch. 1, 5]
- **Check every property test for two things: realistic inputs, and roughly equal probability for each partition.** *Why:* three random ints almost never form a valid triangle, so the "valid" property was barely exercised; split into valid and invalid generators. Don't ask for data that's expensive or impossible to generate. [EST ch. 5]
- **Stateful properties:** generate sequences of operations (add/remove on a basket) and check the invariant after each. [EST ch. 5]
- **Random-data generators weighted toward realistic sizes find odd combinations you wouldn't think of.** *Why:* encrypt/decrypt round trips over random files and passwords found two bugs in about 100 cases. [CCo ch. 22]
- **Keep example tests as the primary documentation; add properties where examples aren't enough.** [EST ch. 1, 5]

## 8. Contracts and error cases

- **Derive tests from pre-conditions, post-conditions and invariants; they tell you what to test but don't replace tests.** *Why:* contracts can't express all expected behavior; tests check the contract means what you think it means. [EST ch. 4; PP Topic 41; SGS ch. 6]
- **Test that invalid input gets the advertised penalty: exception type *and* message.** *Why:* without the message check, a "longitude out of range" test can pass on a reused invalid latitude. [ODSG ch. 3; GCBC ch. 11; Fowler ch. 4]
- **Test only the ways a constructor should fail; its happy path is covered by every behavior test.** *Why:* a "construct and assert fields" test needs getters that exist only for the test. [ODSG ch. 3]
- **Don't trust that "never" means never.** Specify what happens on NaN, infinity, self-connection, a duplicate, then test it. *Why:* testing `connectTo(this)` exposed a contract gap. [SGS ch. 6]

## 9. Choosing concrete values

- **Use the simplest value in the class that's easy to check by hand ($20,000, not $90,783.82; a 5-char string, not 100).** *Why:* ugly numbers aren't more likely to reveal bugs than others in the same class, but they make your hand-calculation wrong. [CCo ch. 22; EST ch. 2]
- **Use realistic, meaningful data ('Harry Potter', not 'xxxxx'); anonymize where regulation requires.** *Why:* gibberish hid a typo between two "identical" random strings. [CCC ch. 20]
- **Pick reasonable values for inputs the test doesn't care about, and keep them out of the reader's way.** [EST ch. 2; SEG ch. 12]
- **Vary one seed input slightly per partition** so failing and passing cases are easy to compare. [EST ch. 2]

## 10. Disagreements

**Null and corner cases everywhere?**
- Positions: always consider null/empty [SGS ch. 6; EST ch. 1]; only where the architecture doesn't already guarantee valid data — "Only write tests that will eventually catch a bug" [EST ch. 2].
- **Apply:** full corner-case partitions at trust boundaries (public APIs, input from users or other services); inside a validated core, test the validation once and skip null tests the type system or earlier layers rule out.

**Precondition / assertion tests.**
- Positions: test preconditions that have domain significance, skip technical ones [UT ch. 7]; test validation, rarely test assertions [EST ch. 4]; test that invalid inputs get the penalty [SGS ch. 6].
- **Apply:** test domain invariants and input validation through the public API; don't write dedicated tests for internal sanity asserts (`data.Length >= 3`).
