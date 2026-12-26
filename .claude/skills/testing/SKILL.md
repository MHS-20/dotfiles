---
name: testing
description: "Use when writing, changing or reviewing tests, deciding what or how much to test, choosing between mocks and real dependencies, fixing flaky or brittle tests, setting up database or integration tests, or practicing TDD."
---

# Testing

The standard in one sentence: **test behavior through the public API, with each test able to fail when the behavior breaks and only then; spend tests where code is complex or important and keep them fast, deterministic and readable, because a suite is only worth the trust people place in it.**

## When this applies

- Writing tests for new code, a bug fix, or a change; deciding which cases and how many.
- Reviewing tests (in a PR or a suite): brittle, weak, flaky, unreadable or slow tests.
- Choosing doubles vs real dependencies; setting up DB, integration, system tests.
- TDD or another testing discipline; testing legacy or third-party code.

Not for: production testing such as canaries, probers, load and chaos tests (**devops-sre**, **performance**); getting legacy code into a harness and the refactoring loop (**refactoring**); everyday code style (**code-quality**); the object model itself (**object-design**).

## Core rules

1. **Test observable behavior through the public API, never implementation details.** Test outputs, resulting state and effects other systems see, not private methods, internal calls or generated SQL. *Why:* implementation-coupled tests fail on every refactor; after enough false alarms people ignore red and ship real bugs.
2. **Every behavior gets a test, including error paths, and every test checks one behavior.** List behaviors, not methods; one act per test; several asserts are fine. *Why:* one test per method left "approve banned customers" undetected.
3. **Choose cases systematically: partitions, both sides of every boundary, then code coverage to find what you missed, then creativity.** *Why:* ad hoc testing missed an ascending-input crash; coverage alone missed "99 + 1".
4. **Make each test able to fail: watch it go red once, hardcode independently derived expected values, assert precisely.** *Why:* assertion-free or self-computing tests pass forever.
5. **Use coverage to find untested code, never as a target; check strength with (mental) mutation.** *Why:* coverage mandates produce assertion-free tests and 80% becomes a ceiling.
6. **Prefer real collaborators; replace a dependency only when it's slow, nondeterministic, unsafe or external.** Order: real → fake → stub → mock. Never double values or entities.
7. **Stub queries and never verify them; verify only outgoing commands whose effects leave the system, at the last adapter you own; don't mock types you don't own.** *Why:* verifying calls between your own classes turns tests into change detectors.
8. **Unit-test domain logic exhaustively; cover orchestration with a few integration tests on real managed dependencies (your DB, same engine as production).** *Why:* edge cases are cheap in unit tests; a mocked DB proves only which repository methods were called.
9. **Keep tests hermetic and deterministic: no shared mutable state, real clock, sleeps, test-order dependence or live external services.** Fix or delete flaky tests promptly. *Why:* near 1% flakiness the suite loses its value.
10. **Write readable tests: behavior-and-outcome names, visible arrange/act/assert, no logic, relevant data only, clear failure messages; DAMP over DRY.** *Why:* an unclear failing test gets deleted, revealing it never had value.
11. **Treat test code as production code, but never let production code depend on or bend for tests** (no test-only members, switches or "visible for testing").
12. **Design for testability: separate decisions from side effects, inject dependencies, keep untestable edges thin.** A hard-to-write test is design feedback.
13. **Tests ship with the code they cover, in the same change; bug fixes start with a failing test that reproduces the bug.** *Why:* "Test Later" means "Test Never". For a race, force the bad interleaving (a barrier, a blocked fake) so that the test fails every time without the fix.
14. **Keep the mix pyramid-shaped by default, and add larger tests only for what unit tests can't see** (wiring, configuration, real contracts with other teams).
15. **Keep every test only if its value clearly beats its upkeep; delete redundant, trivial and coverage-only tests.** When asked to improve a suite that is already sound, say so in a few sentences and stop; don't list what every test covers. Add a test only for documented behavior or a likely mistake; if the expected result isn't documented, ask instead of pinning what the code does today.

Where the guidance conflicts (London vs classical mocking, what a "unit" is, coverage targets, TDD strictness, private methods, test-only accessors, "should" names, shared setup, multiple acts, in-memory DBs, pyramid vs trophy), each reference file states both sides and an **Apply** line.

## Workflow

1. **Decide what to test** (`references/what-makes-a-good-test.md` §4): which code is domain/complex (unit), which is orchestration (integration), which is trivial (none); what's risky.
2. **Design the cases** (`references/designing-test-cases.md`): behaviors → partitions → boundaries → combinations → error cases; add properties where examples aren't enough.
3. **Pick the level and the doubles** (`references/unit-vs-integration.md`, `references/mocks-and-test-doubles.md`).
4. **Write the tests** (`references/test-structure-and-naming.md`); with TDD, follow `references/tdd.md`; watch each fail once.
5. **Check strength:** coverage report for the diff, mental mutation; then **check health:** `references/test-smells.md` (brittleness, weak tests, flakiness).
6. **Before merging:** `checklists/before-merging-tests.md`.
7. Legacy or third-party code: `references/testing-legacy-code.md` (and **refactoring** `legacy-code-seams.md` for the harness mechanics).

## Special cases

| Situation | Do |
|---|---|
| CRUD service with little logic | More integration than unit tests (rectangle); still test validation and mapping |
| Code that only runs inside a framework (plugins, AST visitors) | Larger tests with the real framework on small fixtures |
| Can't run the real DB in tests | Skip DB integration tests; invest in domain unit tests; don't mock the DB |
| UI-heavy system | Test rules below the UI (testing API); few page-object journey tests with stable element IDs |
| Third-party API | Own adapter + integration/learning tests against the real library or sandbox; doubles elsewhere |
| Subjective output (looks right, report layout) | Keep that code thin; review by eye; don't cement it in tests |
| Logging | Test support logs (business requirement) via a domain logger; don't test diagnostic logs |
| Legacy code, no tests | Characterization tests first (refactoring skill), depth here; new behavior in a new tested class |
| Performance, load, chaos, canaries | Out of scope → performance, devops-sre |

## References (load on demand)

Open only what the task needs: usually one or two files, none when this file is enough. When a pointer names a section (§), find its heading with Grep and read only that part. Do the same in any other long file; read a short one whole.

| Topic | File |
|---|---|
| Why test, properties of a good test, value vs cost, what to test, coverage, mutation, testability | `references/what-makes-a-good-test.md` |
| Choosing cases: partitions, boundaries, combinations, structural/MC-DC, property-based, contracts, values | `references/designing-test-cases.md` |
| Unit vs integration vs E2E, sizes, the mix, managed/unmanaged deps, DB tests, larger/system tests | `references/unit-vs-integration.md` |
| Dummies, stubs, fakes, mocks, spies; what to mock; time and third parties; London vs classical | `references/mocks-and-test-doubles.md` |
| One behavior per test, AAA, assertions, naming, fixtures, DAMP vs DRY, parameterized tests, test DSLs, organization | `references/test-structure-and-naming.md` |
| Test smells catalog and flaky tests | `references/test-smells.md` |
| TDD cycle, other disciplines, when to use, schools, pitfalls | `references/tdd.md` |
| Characterization depth, fakes for sensing, golden tests, learning/boundary tests | `references/testing-legacy-code.md` |
| Checklist | `checklists/before-merging-tests.md` |
| Bad → good examples | `examples/worked-examples.md` |

## Related skills

- **code-quality**: everyday rules for the production code the tests exercise; its "design to test" points here.
- **object-design**: keeps the short form (stubs for queries, mocks for commands, constructor failure tests, no test-only getters); depth is here.
- **refactoring**: the safety net and the legacy harness (characterization-test recipe, seams, effects and pinch points in `legacy-code-seams.md`); this skill designs the tests.
- **code-review**: the tests section of `what-to-look-for.md` is the reviewer's short form; use `checklists/before-merging-tests.md` for depth.
- **performance**: benchmark and load-test methodology, correctness asserts inside benchmarks (`references/benchmarking-and-profiling.md`). **devops-sre**: production testing, canaries and chaos (`references/deployment-strategies-and-release-safety.md` §11, `capacity-and-load-testing.md` §7); pipeline stage placement and flaky-test policy (`references/ci-cd-pipelines.md` §3, §6).

- **agentic-engineering**: tests as the coding agent's verification gate and self-check loop (`references/verification-and-quality-gates.md`); this skill keeps test design.
