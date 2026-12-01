# Test smells and anti-patterns

Production-code smells live in **refactoring** `smells-catalog.md`; this file covers test code. Contents: 1. Brittleness smells · 2. Weak-test smells · 3. Readability smells · 4. Design smells that show up in tests · 5. Flaky tests · 6. Disagreements

Format: **smell** — sign in the test → fix → why (failure it causes) → source.

## 1. Brittleness smells (false alarms on refactoring)

| Smell | Sign | Fix | Why it hurts | Source |
|---|---|---|---|---|
| Implementation coupling | Asserts internal structure: sub-renderer types/order, generated SQL text, private fields, which helper was called | Assert the observable outcome (rendered HTML, rows returned, final state) | Equivalent SQL variants or a renamed helper turn the build red with no bug; people learn to ignore red | UT ch. 4–5; SEG ch. 12; GCBC ch. 10 |
| Testing private methods | Private made public/internal "for testing"; reflection into privates | Test through the public API; if that's too hard, extract the logic into its own class and test it there | Tests break on rename/move; the public behavior may still be wrong (assess() not calling the helper); "visible for testing" gets used by other code | UT ch. 11; GCBC ch. 11; CCC ch. 20; EST ch. 7; WELC ch. 10 |
| Exposed private state | A field made public or a getter added only for the test | Assert what clients can observe (discount after `Promote()`), whole-object equality, recorded events | Couples tests to internals; widens the API | UT ch. 11; ODSG ch. 3–4; CCC ch. 20 |
| Interaction over-specification | `verify` on stub queries, on calls between your own classes, on every call with exact arguments | Verify only outgoing commands to unmanaged deps; state for the rest; relevant args only | "Change-detector tests" fail on any refactor | UT ch. 5; SEG ch. 12–13; EST ch. 6 |
| Mocking concrete classes | Partial mock with `CallBase = true` overriding one method | Split the class (pure calculator + gateway interface) | Signals mixed responsibilities; the test depends on which methods are virtual | UT ch. 11 |
| Sensitive assertions | Exact strings or full lists asserted in many tests | One custom assertion per concept; assert membership when order isn't promised | A wording tweak breaks dozens of tests | EST ch. 10; GCBC ch. 11; PP Topic 41 |
| Structural mirroring | One test method per production method, test classes mirroring class structure | Test behaviors through the unit's public API; testing API for the system | Reorganizing classes breaks the suite; production code can't become more general | CA ch. 28; SEG ch. 12 |
| GUI-driven business tests | Every business rule tested by clicking through screens | Test rules below the UI (testing API, service level); few journey tests | One navigation change breaks a thousand tests | CA ch. 28; SEG ch. 14 |

## 2. Weak-test smells (bugs pass)

| Smell | Sign | Fix | Why it hurts | Source |
|---|---|---|---|---|
| Assertion-free / tautology test | No assert, or an assert that can't fail; try/catch swallowing failures | Assert the outcome; watch the test fail once | 100% coverage with zero protection (seen under coverage mandates) | UT ch. 1, 4; EST ch. 3, 10 |
| Leaking domain knowledge | Expected value computed with the production algorithm (`expected = a + b`) | Hardcode independently computed results | Both wrong together; failures get "fixed" by copying the new algorithm into the test | UT ch. 11; SEG ch. 12 |
| Trivial test | Tests a plain getter/setter or a constructor's field assignment | Delete; constructors: test only failure paths | Pure cost: can't catch a bug | UT ch. 4, 7; ODSG ch. 3; Fowler ch. 4 |
| Vague assertion | `result > 0`, `not null`, `contains(...)` asserted as true | Assert the exact expected value | False sense of security; survives mutants | CCC ch. 20; GCBC ch. 11 |
| Mock repeats a wrong assumption | Double configured with behavior the real dependency doesn't have (debit(-5) "works") | Use the real object or an owner-provided fake; integration test the boundary | The test is a tautology of the author's misunderstanding | GCBC ch. 10; SEG ch. 13–14 |
| Pseudo-tested code | Lines covered by a larger test but implementation replaceable without failing | Add focused assertions or unit tests | Coverage says "tested"; it isn't | EST ch. 9; UT ch. 1 |
| Missing error-path tests | Only happy paths; error handling, timeouts, invalid input untested | Test each error scenario's signal (type + message) | How code fails is behavior users hit | GCBC ch. 11; SEG ch. 11; Fowler ch. 4 |
| Eager test | One test checks every behavior of a function | One test per behavior | Failure doesn't say what broke; changes touch unrelated assertions | GCBC ch. 11; EST ch. 10; SEG ch. 12 |
| Shared state masking failures | Second test passes because the first left data behind | Fresh state per test; clean at start | A broken implementation stays green | GCBC ch. 11; LTDD ch. 12 |
| Over-general fixture | One big fixture serves many tests | Per-test, minimal fixtures; builders | Hard to tell which part matters; edits for one test change another | EST ch. 10; GCBC ch. 11 |

## 3. Readability smells

| Smell | Sign | Fix | Source |
|---|---|---|---|
| Unclear assertion / poor failure message | `assertTrue`, no description, objects printed as memory addresses | Specific matchers, descriptions, readable `toString` | CCC ch. 20; SEG ch. 12; LTDD ch. 8 |
| Irrelevant detail | Setup full of parsing, casts, unused fields | Helpers/DSL that hide mechanics; keep only relevant data | CC2 ch. 15; CCC ch. 20; SEG ch. 12 |
| Mystery guest | Test depends on a file/record/env it doesn't create or name | Make every external dependency explicit in the test or its helper | EST ch. 10 |
| Resource optimism | Assumes the DB/service is up and in the right state | Set up the needed state in the test; skip with an alert if a resource can't be guaranteed | EST ch. 10 |
| Logic in tests | `if`, loops, string building in a test body | Straight-line code; a named single-fact helper if unavoidable | SEG ch. 12; UT ch. 3 |
| Too-DRY tests | Helpers hide what is created and checked; `validate()` everywhere | DAMP: keep the essentials in the test body | SEG ch. 12 |
| Excessive duplication | Same 10 lines in 10 tests | Extract factories/assertions; "a little duplication may not harm you" | EST ch. 10; LTDD ch. 2 |
| Name echoes the method | `testAssess`, `Sum_TwoNumbers_ReturnsSum` | Name the behavior and outcome | UT ch. 3; GCBC ch. 11; SEG ch. 12 |
| Dirty tests | No naming, no structure, "it's only test code" | Same standards as production code | CC2 ch. 14; UT ch. 4; EST ch. 10 |

## 4. Design smells that show up in tests

| What you see in the test | What it says about production code | Fix | Source |
|---|---|---|---|
| Huge arrange, many dependencies to build | Large object graph / too many responsibilities | Split the class; use production wiring | UT ch. 2; EST ch. 7; SEG ch. 13 |
| Two-line act | Leaky API that lets callers break invariants | One operation per client goal | UT ch. 3, 5 |
| Urge to test a private method | Missing abstraction | Extract a class (method object) | UT ch. 11; GCBC ch. 11; CCC ch. 20; EST ch. 7 |
| Test suite for one class never stops growing | Class violates SRP/OCP | Extract strategies per rule | EST ch. 7 |
| Need a spy to see an effect; void method that creates objects | Poor observability | Return the result; record events | EST ch. 7; SGS ch. 6; ODSG ch. 4 |
| Production code with `if (isTest)` switches or test-only members | Code pollution | Interface + test double in test code | UT ch. 11; LTDD ch. 4 |
| Ambient context (static logger/clock/singleton) | Hidden, shared dependency | Inject it; pass time as a value | UT ch. 8, 11; EST ch. 7 |
| Interfaces with one implementation for domain classes (`IUser`) | Mocking between domain classes | Delete the interface; use real objects | UT ch. 8 |

## 5. Flaky tests

- **Treat flakiness as a bug with priority: fix it or delete the test; don't let "known flaky" tests accumulate.** *Why:* at 0.1% flake rate, 10,000 tests/day means 10 investigations a day; near 1% the suite loses its value; once people stop trusting red, they ship real failures. Auto-rerun only buys time. [SEG ch. 11, 14; EST ch. 10; GCBC ch. 10; CCC ch. 20]
- **Common causes and fixes:**

  | Cause | Fix | Source |
  |---|---|---|
  | Async waits with `sleep()` / fixed timeouts | Poll for the state transition with a timeout, or subscribe to an event; make production timeouts tunable for tests | SEG ch. 11, 14; EST ch. 10 |
  | Shared state, test-order dependence | Fresh state per test, cleanup at start, randomize test order to expose dependencies | EST ch. 10; LTDD ch. 12; UT ch. 10 |
  | External resources (DB down, real web service, shared DB between developers) | Hermetic tests: doubles, private instances, sandboxes only in larger tests | SEG ch. 11; EST ch. 10; CCC ch. 20 |
  | Clock, time zones, fixed future dates | Injected clock / time as a value | CCC ch. 20; UT ch. 11 |
  | Randomness, thread scheduling, unordered collections | Seeded/stubbed randomness; assert membership, not order; deterministic concurrency tests | CCC ch. 20; SEG ch. 11 |
  | Graceful degradation hiding timeouts (no ad served instead of 500) | Make the degraded path obvious in test output | SEG ch. 14 |

- **Most flaky tests are flaky from the day they're written, and rarely platform-specific** (Luo et al. 2014): review new tests for the causes above. [EST ch. 10]
- **Detect them:** run statistics, random order (iDFlakies-style), "did the failing test touch the changed code?" (DeFlaker-style). [EST ch. 10; CCC ch. 20]
- **A brittle test is not a flaky test:** brittle fails on an unrelated change; flaky fails without any change. Fix both, differently. [SEG ch. 12]

## 6. Disagreements

**Is a little duplication a smell?**
- Positions: refactor duplication often, but a little doesn't hurt [EST ch. 10]; DAMP over DRY [SEG ch. 12]; remove duplication in the refactor step [LTDD ch. 2]; copy-and-edit while exploring [Fowler ch. 4].
- **Apply:** duplicate the *essentials* each test needs to be readable on its own; extract the mechanics (construction, transactions, multi-line assertions) once they repeat.

**Quarantining flaky tests.**
- Positions: removing them removes a safety net [CCC ch. 20]; rerun as a stopgap [SEG ch. 11].
- **Apply:** quarantine only with an owner and a deadline, and keep the quarantined test running in a non-blocking job so a real regression is still visible.
