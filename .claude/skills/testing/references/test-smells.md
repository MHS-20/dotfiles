# Test smells and anti-patterns

Production-code smells live in **refactoring** `smells-catalog.md`; this file covers test code. Contents: 1. Brittleness smells · 2. Weak-test smells · 3. Readability smells · 4. Design smells that show up in tests · 5. Flaky tests · 6. Disagreements

Format: **smell** — sign in the test → fix → why (failure it causes) → source.

## 1. Brittleness smells (false alarms on refactoring)

| Smell | Sign | Fix | Why it hurts |
|---|---|---|---|
| Implementation coupling | Asserts internal structure: sub-renderer types/order, generated SQL text, private fields, which helper was called | Assert the observable outcome (rendered HTML, rows returned, final state) | Equivalent SQL variants or a renamed helper turn the build red with no bug; people learn to ignore red |
| Testing private methods | Private made public/internal "for testing"; reflection into privates | Test through the public API; if that's too hard, extract the logic into its own class and test it there | Tests break on rename/move; the public behavior may still be wrong (assess() not calling the helper); "visible for testing" gets used by other code |
| Exposed private state | A field made public or a getter added only for the test | Assert what clients can observe (discount after `Promote()`), whole-object equality, recorded events | Couples tests to internals; widens the API |
| Interaction over-specification | `verify` on stub queries, on calls between your own classes, on every call with exact arguments | Verify only outgoing commands to unmanaged deps; state for the rest; relevant args only | "Change-detector tests" fail on any refactor |
| Mocking concrete classes | Partial mock with `CallBase = true` overriding one method | Split the class (pure calculator + gateway interface) | Signals mixed responsibilities; the test depends on which methods are virtual |
| Sensitive assertions | Exact strings or full lists asserted in many tests | One custom assertion per concept; assert membership when order isn't promised | A wording tweak breaks dozens of tests |
| Structural mirroring | One test method per production method, test classes mirroring class structure | Test behaviors through the unit's public API; testing API for the system | Reorganizing classes breaks the suite; production code can't become more general |
| GUI-driven business tests | Every business rule tested by clicking through screens | Test rules below the UI (testing API, service level); few journey tests | One navigation change breaks a thousand tests |

## 2. Weak-test smells (bugs pass)

| Smell | Sign | Fix | Why it hurts |
|---|---|---|---|
| Assertion-free / tautology test | No assert, or an assert that can't fail; try/catch swallowing failures | Assert the outcome; watch the test fail once | 100% coverage with zero protection (seen under coverage mandates) |
| Leaking domain knowledge | Expected value computed with the production algorithm (`expected = a + b`) | Hardcode independently computed results | Both wrong together; failures get "fixed" by copying the new algorithm into the test |
| Trivial test | Tests a plain getter/setter or a constructor's field assignment | Delete; constructors: test only failure paths | Pure cost: can't catch a bug |
| Vague assertion | `result > 0`, `not null`, `contains(...)` asserted as true | Assert the exact expected value | False sense of security; survives mutants |
| Mock repeats a wrong assumption | Double configured with behavior the real dependency doesn't have (debit(-5) "works") | Use the real object or an owner-provided fake; integration test the boundary | The test is a tautology of the author's misunderstanding |
| Pseudo-tested code | Lines covered by a larger test but implementation replaceable without failing | Add focused assertions or unit tests | Coverage says "tested"; it isn't |
| Missing error-path tests | Only happy paths; error handling, timeouts, invalid input untested | Test each error scenario's signal (type + message) | How code fails is behavior users hit |
| Eager test | One test checks every behavior of a function | One test per behavior | Failure doesn't say what broke; changes touch unrelated assertions |
| Shared state masking failures | Second test passes because the first left data behind | Fresh state per test; clean at start | A broken implementation stays green |
| Over-general fixture | One big fixture serves many tests | Per-test, minimal fixtures; builders | Hard to tell which part matters; edits for one test change another |

## 3. Readability smells

| Smell | Sign | Fix |
|---|---|---|
| Unclear assertion / poor failure message | `assertTrue`, no description, objects printed as memory addresses | Specific matchers, descriptions, readable `toString` |
| Irrelevant detail | Setup full of parsing, casts, unused fields | Helpers/DSL that hide mechanics; keep only relevant data |
| Mystery guest | Test depends on a file/record/env it doesn't create or name | Make every external dependency explicit in the test or its helper |
| Resource optimism | Assumes the DB/service is up and in the right state | Set up the needed state in the test; skip with an alert if a resource can't be guaranteed |
| Logic in tests | `if`, loops, string building in a test body | Straight-line code; a named single-fact helper if unavoidable |
| Too-DRY tests | Helpers hide what is created and checked; `validate()` everywhere | DAMP: keep the essentials in the test body |
| Excessive duplication | Same 10 lines in 10 tests | Extract factories/assertions; "a little duplication may not harm you" |
| Name echoes the method | `testAssess`, `Sum_TwoNumbers_ReturnsSum` | Name the behavior and outcome |
| Dirty tests | No naming, no structure, "it's only test code" | Same standards as production code |

## 4. Design smells that show up in tests

| What you see in the test | What it says about production code | Fix |
|---|---|---|
| Huge arrange, many dependencies to build | Large object graph / too many responsibilities | Split the class; use production wiring |
| Two-line act | Leaky API that lets callers break invariants | One operation per client goal |
| Urge to test a private method | Missing abstraction | Extract a class (method object) |
| Test suite for one class never stops growing | Class violates SRP/OCP | Extract strategies per rule |
| Need a spy to see an effect; void method that creates objects | Poor observability | Return the result; record events |
| Production code with `if (isTest)` switches or test-only members | Code pollution | Interface + test double in test code |
| Ambient context (static logger/clock/singleton) | Hidden, shared dependency | Inject it; pass time as a value |
| Interfaces with one implementation for domain classes (`IUser`) | Mocking between domain classes | Delete the interface; use real objects |

## 5. Flaky tests

- **Treat flakiness as a bug with priority: fix it or delete the test; don't let "known flaky" tests accumulate.** *Why:* at 0.1% flake rate, 10,000 tests/day means 10 investigations a day; near 1% the suite loses its value; once people stop trusting red, they ship real failures. Auto-rerun only buys time.
- **Common causes and fixes:**

  | Cause | Fix |
  |---|---|
  | Async waits with `sleep()` / fixed timeouts | Poll for the state transition with a timeout, or subscribe to an event; make production timeouts tunable for tests |
  | Shared state, test-order dependence | Fresh state per test, cleanup at start, randomize test order to expose dependencies |
  | External resources (DB down, real web service, shared DB between developers) | Hermetic tests: doubles, private instances, sandboxes only in larger tests |
  | Clock, time zones, fixed future dates | Injected clock / time as a value |
  | Randomness, thread scheduling, unordered collections | Seeded/stubbed randomness; assert membership, not order; deterministic concurrency tests |
  | Graceful degradation hiding timeouts (no ad served instead of 500) | Make the degraded path obvious in test output |

- **Most flaky tests are flaky from the day they're written, and rarely platform-specific** (Luo et al. 2014): review new tests for the causes above.
- **Detect them:** run statistics, random order (iDFlakies-style), "did the failing test touch the changed code?" (DeFlaker-style).
- **A brittle test is not a flaky test:** brittle fails on an unrelated change; flaky fails without any change. Fix both, differently.

## 6. Disagreements

**Is a little duplication a smell?**
- Positions: refactor duplication often, but a little doesn't hurt; DAMP over DRY; remove duplication in the refactor step; copy-and-edit while exploring.
- **Apply:** duplicate the *essentials* each test needs to be readable on its own; extract the mechanics (construction, transactions, multi-line assertions) once they repeat.

**Quarantining flaky tests.**
- Positions: removing them removes a safety net; rerun as a stopgap.
- **Apply:** quarantine only with an owner and a deadline, and keep the quarantined test running in a non-blocking job so a real regression is still visible.
