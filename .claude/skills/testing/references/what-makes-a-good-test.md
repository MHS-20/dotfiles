# What makes a good test (and a good suite)

**Contents:** 1. Why we test · 2. The properties of a good test · 3. Value vs cost: which tests to keep · 4. What to test (and what not) · 5. Coverage and mutation testing · 6. Design for testability · 7. Disagreements

## 1. Why we test

- **Test to keep the code changeable, not only to find bugs.** *Why:* without a trusted suite, every refactor risks an unnoticed regression, so people stop cleaning and the code rots (the "devil on the shoulder"); Google's web server had > 80% of pushes with user-facing bugs until tests became mandatory, after which emergency pushes halved within a year. [UT ch. 1; SEG ch. 11; CC2 ch. 14; Fowler ch. 4]
- **Trust is the asset; protect it.** A suite people ignore is worth nothing. *Why:* teams that disabled noisy failing tests ("we'll look at it later") shipped a real bug that one of the disabled tests had caught. [UT ch. 4; SEG ch. 11; GCBC ch. 10; PP Tip 66]
- **Bad or dirty tests cost more than they save.** Treat test code as production code: named, structured, reviewed, refactored. *Why:* a team that allowed "quick and dirty" tests saw test maintenance become their top complaint, discarded the suite, and then their defect rate and fear of change rose. [CC2 ch. 14–15; UT ch. 1, 4; EST ch. 10; PP Topic 41; SEG ch. 11]
- **Tests are your first client and your best low-level documentation.** *Why:* if a test is hard to write, the API or the coupling is wrong. Tests are executable, can't drift from the code, and show every way to construct and call a unit. [PP Tip 67; SEG ch. 11; CC2 ch. 14; LTDD Preface]
- **Testing doesn't make code good; better development does.** *Why:* "trying to improve software quality by increasing the amount of testing is like trying to lose weight by weighing yourself more often." Each test level alone finds < 50% of defects, so combine tests with reviews and design. [CCo ch. 22; EST ch. 1]

## 2. The properties of a good test

| Property | Means | Fails when | Source |
|---|---|---|---|
| Protection against regressions | Fails when the behavior is broken | It executes trivial code, or runs code without asserting the outcome | UT ch. 4; GCBC ch. 10 |
| Resistance to refactoring | Fails *only* when behavior is broken (no false alarms) | It's coupled to implementation: call order, internal types, generated SQL text, private state | UT ch. 4–5; SEG ch. 12; GCBC ch. 10 |
| Fast feedback | Runs in milliseconds, so people run it constantly | It sleeps, does I/O, or boots infrastructure it doesn't need | UT ch. 4; EST ch. 10; CC2 ch. 15 |
| Maintainable | Easy to read and to run | It's long, full of irrelevant setup, or needs hand-maintained infrastructure | UT ch. 4; GCBC ch. 10 |
| Clear failures | The failure says what broke, with expected vs actual | The name doesn't name a behavior, or the assertion just says "expected true" | SEG ch. 12; GCBC ch. 10; CCC ch. 20 |
| Repeatable and isolated (F.I.R.S.T.) | Same result every run, in any order, any environment, without a network | It shares mutable state, depends on the clock, test order, or an external service | CC2 ch. 15; SEG ch. 11; LTDD ch. 12 |

- **A test's value is the product of these properties: a zero in one makes the test worthless.** *Why:* an E2E test that's always right but takes 40 minutes doesn't get run; a fast test that breaks on every rename gets disabled. [UT ch. 4]
- **Never trade away resistance to refactoring; trade speed against protection.** It's binary in practice. *Why:* one false alarm per refactor teaches the team to ignore red builds. Remove brittleness first. [UT ch. 4]
- **Make every test able to fail: watch it fail once.** Break the code (or the expected value) and see the test go red before you trust it. *Why:* an assertion that can't fail, or a test that isn't even registered with the runner, passes forever. [Fowler ch. 4; EST ch. 10; PP Tip 92; LTDD ch. 6]
- **Hardcode expected values, computed independently (by hand, by a domain expert, or from the legacy system).** Don't re-implement the algorithm in the test. *Why:* `expected = a + b` fails only when the test and the code disagree, so the team copies the new algorithm into the test without looking for the root cause. A spelled-out URL exposed a double-slash bug that string concatenation in the test hid. [UT ch. 11; SEG ch. 12; LTDD ch. 10]
- **Assert everything the behavior changes, and nothing it doesn't promise.** *Why:* checking `finalPrice` but not `taxPaid` lets a tax bug through; asserting an order the contract doesn't guarantee fails on a correct change. [EST ch. 10; GCBC ch. 11; CCC ch. 20]

## 3. Value vs cost: which tests to keep

- **Keep only tests whose value clearly exceeds their upkeep.** Upkeep = changing the test when you refactor, running it, investigating its false alarms, reading it. *Why:* code (test code included) is a liability; a few valuable tests sustain a project better than many mediocre ones. [UT ch. 1, 4, 7; EST ch. 10]
- **Every test needs a reason to exist: find bugs or document behavior.** Delete tests written to raise coverage, exploratory tests that answered their question, and redundant ones. Before deleting a near-duplicate, ask: same coverage without it? Does it hold a significant edge case? Does it document something the others don't? *Why:* a test referencing only a class name is made obsolete by the next test but still has to change on every rename. [EST ch. 10; LTDD ch. 4, 12; PP Topic 41]
- **Write the test you'd like to read when it fails at 2 a.m.** *Why:* tests outlive their authors; an unclear failing test gets deleted, which shows it delivered zero value all along. [SEG ch. 11–12]

## 4. What to test (and what not)

- **Spend unit tests on code that is complex or domain-significant, keep it free of collaborators, and test controllers briefly with integration tests.**

  | Code type | Complexity/importance | Collaborators | Test with | Source |
  |---|---|---|---|---|
  | Domain model, algorithms | High | Few | Many unit tests (best value) | UT ch. 7 |
  | Controllers / orchestration | Low | Many | A few integration tests | UT ch. 7–8 |
  | Trivial code (plain getters, empty constructors) | Low | Few | Nothing | UT ch. 4, 7; Fowler ch. 4; EST ch. 3 |
  | Overcomplicated (logic *and* I/O mixed) | High | Many | Split it first (Humble Object) | UT ch. 7; CC2 ch. 14 |

  *Why:* a fat controller is too risky to leave untested and too costly to unit test; after the split, each half is cheap to test well. [UT ch. 7]
- **Test every behavior you'd be upset to lose (the Beyoncé Rule), including error handling and failure modes.** *Why:* if an infrastructure team's change passes your tests but breaks your product, it's on you to add the missing test. Inject RPC errors and timeouts in integration tests and simulate exceptions in unit tests. [SEG ch. 11; GCBC ch. 11; EST ch. 6]
- **Prioritize by risk: defects cluster.** 80% of errors sit in 20% of routines; payment code deserves more than marketing pages. *Why:* exhaustive testing is impossible (10^66 inputs for a name/address/phone form), so test where failure is likely and costly. [CCo ch. 22; EST ch. 1–2; Fowler ch. 4; PP Tip 90]
- **Only realistic scenarios.** *Why:* a test for 100 billion streaming devices on a 7-billion-person planet is cost with no value. [ACC ch. 4]
- **Once a human finds a bug, a test finds it forever.** Start a fix with a failing test that reproduces it (more than one if needed to narrow it down). *Why:* "Oh, that will never happen again" — it will. [PP Tip 94; Fowler ch. 4; SEG ch. 12; CCC ch. 20]
- **Formalize ad hoc checks.** The REPL poke or `console.log` you used while debugging becomes a test. *Why:* if the code broke once, it's likely to break again. [PP Topic 41]

## 5. Coverage and mutation testing

- **Use coverage to find untested code, never as a target.** Low coverage (say < 60%) is a reliable alarm; high coverage proves nothing. *Why:* a mandated 100% produced try/catch-wrapped assertion-free tests; an 80% bar becomes a ceiling; inlining an `if` raised line coverage 80% → 100% with the same weak test. [UT ch. 1; SEG ch. 11; EST ch. 3; RaS ch. 3; CC2 ch. 2]
- **Measure branch coverage (every predicate term true and false), not lines, and treat every uncovered branch as a conscious decision.** *Why:* developers believe they cover 95% but typically cover 50–60%; two tests gave 100% lines on `primeFactors` while missing negatives and 2. [CCo ch. 22; EST ch. 3; RaS ch. 3]
- **Coverage can't see what you didn't assert or what libraries do.** *Why:* an unasserted side output and every branch inside `int.Parse` are invisible to the metric. [UT ch. 1; EST ch. 9 (pseudo-tested methods)]
- **Think in states, not lines.** `a / (a + b)` has one failing state in a million (a + b = 0); generate states with property-based tests. [PP Tip 93]
- **Check test strength by mutation: could you delete a line, flip an `if`, swap `&&`/`||` or `+`/`-`, or change a constant and stay green?** If yes, a behavior is untested. Use mutation tools (Pitest) on critical code and review each survivor; some mutants are equivalent. *Why:* coverage measures execution; mutation measures detection. [GCBC ch. 11; EST ch. 3; CCC ch. 20]
- **Measure coverage from small tests only.** *Why:* large tests inflate coverage without asserting what they execute. [SEG ch. 11]

## 6. Design for testability

- **Testability = controllability + observability + isolation.** *Why:* if you can't set the inputs (file, DB, GUI) or see the outcome (void method, hidden state), you can't test it. [SGS ch. 6; EST ch. 7]
- **Separate decisions from side effects (functional core / humble shell; domain vs infrastructure).** The core takes values and returns decisions; a thin shell does the I/O. *Why:* the core then gets fast output-based tests; the shell needs only a few integration tests. [UT ch. 6–7; EST ch. 7; CC2 ch. 14; CA ch. 28]
- **Inject dependencies (constructor, or a static factory for real callers) instead of `new`-ing them inside.** *Why:* `InvoiceReminder` that builds its own `EmailSenderImpl` sends real email from tests and can't be tested at all. [GCBC ch. 11; EST ch. 6–7; SEG ch. 13; LTDD ch. 11]
- **Push unavoidably untestable code (GUI pixels, sockets, untestable frameworks) into the thinnest possible layer.** *Why:* a Swing app stuck at ~70% coverage because the untested GUI part grew large, and touching it stayed risky. Choose frameworks with testability in mind. [CC2 ch. 14; SEG ch. 14]
- **Make tests independent of the GUI: give them a testing API.** *Why:* business-rule tests that log in and click through pages break by the thousand when marketing changes navigation. [CA ch. 28; SEG ch. 14]
- **Listen to the tests:** huge or ever-growing test classes mean low cohesion; many dependencies to construct mean coupling; ATest failing because of a bug in B means leakage; the urge to test a private method means a missing class. [EST ch. 7; UT ch. 2, 11]

## 7. Disagreements

**Coverage targets.**
- Positions: no target (coverage is a negative indicator only) [UT ch. 1; SEG ch. 11]; all code covered "until proven otherwise", branch coverage as rule of thumb [EST ch. 3]; 80–90% is typical of thoughtful code [RaS ch. 3]; 100% branch coverage with every predicate tested [CCo ch. 22]; every merge request covered [CCC ch. 20]; test state coverage, not code coverage [PP Tip 93].
- **Apply:** no percentage gate. Per change: every new or changed behavior has a test; every uncovered branch in the diff is either tested or explicitly accepted (unreachable defensive check, framework glue). Use the report to find gaps, and mutation testing on critical modules.

**Adding observability for tests.**
- Positions: add getters or return values freely if they ease testing [EST ch. 5, 7]; return values and `isConnectedTo` queries improve testability [SGS ch. 6]. Against: widening the public API for tests is bad practice; test-only methods are code pollution [UT ch. 11; CCC ch. 20; GCBC ch. 11]; add a getter only if a non-test client needs it [ODSG ch. 3–4].
- **Apply:** first observe through what clients already see (return values, resulting public state, recorded domain events, whole-object equality). Add a query only if it answers a question a real client could ask (`size()`, `isConnectedTo`); never a "visible for testing" member.
