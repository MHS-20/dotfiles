# Unit vs integration vs end-to-end: levels, sizes and the mix

**Contents:** 1. What a unit test is · 2. Size and scope · 3. What goes where · 4. The mix (pyramid and its exceptions) · 5. Integration tests with real dependencies · 6. Database tests · 7. Larger tests and system tests · 8. Running the suites · 9. Disagreements

Production testing (canaries, probers, load, chaos/DiRT, experiments) belongs to **devops-sre** (`references/deployment-strategies-and-release-safety.md` §11, `capacity-and-load-testing.md` §6–7) and **performance**; not covered here.

## 1. What a unit test is

- **Call a test a unit test when it checks one behavior, runs fast, and runs isolated from other tests (no shared mutable or out-of-process state).** Anything else is an integration test. *Why:* the definition that matters is the one that keeps the suite fast and parallel; two tests sharing a database delete each other's data when run in parallel. [UT ch. 2, 8; WELC ch. 2; EST ch. 1]
- **"Fast" is measurable: a unit test taking 1/10 s is slow** (30,000 of them take nearly an hour). Talking to a database, network or file system, or needing environment setup, makes it not a unit test; such tests aren't bad, keep them separate. [WELC ch. 2]
- **The unit is a unit of behavior, not a class.** It may span several classes as long as none is a shared or out-of-process dependency. *Why:* tests pinned to individual classes narrate implementation ("the dog moves its front left leg first…") instead of behavior ("the dog comes when called") and break when classes are reorganized. [UT ch. 2–3; SEG ch. 11–12; GCBC ch. 10]
- **Don't get stuck on terminology; what matters is well-tested, maintainable code.** [GCBC ch. 10]

## 2. Size and scope (Google's model)

| Size | Allowed | Typical use | Source |
|---|---|---|---|
| Small | One process (often one thread); no sleep, no network, no disk (hermetic in-memory FS ok), no external processes | Logic with doubles for heavy deps | SEG ch. 11 |
| Medium | One machine; multiple processes, threads, localhost network | Code + a real DB instance; WebDriver against a local server | SEG ch. 11 |
| Large | Multiple machines | Full-system E2E validating configuration; legacy parts that can't use doubles | SEG ch. 11, 14 |

- **Classify every test by size and write the smallest one that covers the behavior; enforce the limits with tooling.** *Why:* restrictions keep small tests fast and deterministic by construction (a security manager fails "small" tests that open sockets). [SEG ch. 11]
- **Scope (how much code is *validated*) is a separate axis from size.** A broad-scope test of a whole endpoint can be small if out-of-process deps are doubled; a narrow test of a date-picker can be medium because it needs a browser. [SEG ch. 11]

## 3. What goes where

- **Unit-test the domain logic and algorithms exhaustively (all edge cases); integration-test the controllers that glue them to infrastructure with one happy path per scenario plus edge cases unit tests can't reach.** *Why:* unit tests cover edge cases cheaply; integration tests are slower and costlier, so each must buy coverage unit tests can't. [UT ch. 7–8; EST ch. 1, 9]
- **Pick the longest happy path for the integration test: the one that touches every out-of-process dependency; add tests until each external system's interaction is covered.** [UT ch. 8]
- **Skip integration tests for edge cases that fail fast on first run without corrupting data.** *Why:* a controller that forgets `CanChangeEmail()` hits a precondition and crashes immediately; the precondition is unit-tested instead. Fail-fast startup config validation is another alternative to a test. [UT ch. 8]
- **Test each class's own contract first, then the class composed of them.** *Why:* if DataFeed's and LinearRegression's tests pass but A's fail, the bug is in A or its use of them. [PP Topic 41; Fowler ch. 4]
- **Add a component test with the real collaborators when the behavior emerges from several unit-tested pieces**, using production wiring (factory/DI) and real-world inputs; don't re-test everything at that level. [EST ch. 9]
- **When code only makes sense inside a framework (IDE plugin, compiler AST visitor, multi-step engine), test it with the framework running on small real fixtures** rather than mocking the framework. [EST ch. 9]
- **Test only the most complex or important reads; test all writes.** *Why:* write bugs corrupt data for you and every downstream system; read bugs usually don't. [UT ch. 10]
- **Don't test repositories, event dispatchers or other thin glue directly; cover them through the integration tests of the operations that use them.** Extract any real mapping logic into a pure, unit-testable factory. *Why:* they're all cost (out-of-process setup) and their protection overlaps the integration tests. [UT ch. 10]
- **Test DAOs/SQL against the real database at the integration level.** *Why:* "the best way to know whether a SQL query works is to submit it to the database." [EST ch. 1, 9]

## 4. The mix (pyramid and its exceptions)

- **Default to a pyramid: mostly unit tests, fewer integration tests, few E2E tests (Google: ~80/15/5 by count).** *Why:* E2E tests are slow and costly to maintain and should be reserved for the most critical flows that lower levels can't protect; larger tests are sanity checks, not the main bug catchers. [UT ch. 4, 8; SEG ch. 11; EST ch. 1]
- **Avoid the ice-cream cone (mostly manual/E2E tests) and the hourglass (many unit + many E2E, few integration).** *Why:* the cone comes from prototypes rushed to production and is slow and flaky; the hourglass comes from tight coupling and lets integration bugs reach slow E2E tests. A script tested only by hand becomes "legacy code within days"; build unit tests in the first days, then integration tests. [SEG ch. 11, 14]
- **Adjust the shape to the system:**

  | System | Shape | Source |
  |---|---|---|
  | CRUD with few business rules | Rectangle: as many integration as unit tests (unit tests turn trivial); sometimes no unit tests | UT ch. 4, 8 |
  | API with a single DB | More E2E is fine (no UI, one dependency, effectively integration tests) | UT ch. 4 |
  | Microservices, DB-centric information systems | Heavier integration layer ("trophy"), still unit-test each service and its contracts | EST ch. 1 |
  | UI app | Split E2E at the UI/API boundary; drive journeys through the public API where possible | SEG ch. 14; CA ch. 28 |

## 5. Integration tests with real dependencies

- **Use real instances of dependencies only your application can reach (managed: your DB); replace dependencies other systems observe (unmanaged: SMTP, message bus, third-party APIs) with doubles.** *Why:* changes to how you talk to your own DB are refactorings that must not break tests; messages on a bus are a contract other teams rely on. [UT ch. 5, 8]
- **Tables shared with other applications are unmanaged: verify writes to them like messages; treat the rest of the DB as managed.** And don't change how you write to shared tables unless you must. [UT ch. 8]
- **If you can't run the real DB in tests, don't fake it in integration tests; put the effort into domain unit tests.** *Why:* an integration test over a mocked DB only checks which repository methods a three-line controller calls. [UT ch. 8]
- **Never call a real third-party API from automated tests; split tests at that seam.** *Why:* no shared test environment, cost per call, rate limits, flakiness. Use the vendor sandbox only in a few larger tests. [SEG ch. 14; EST ch. 1]
- **Verify consumer/provider compatibility with contract tests** (consumer-defined request/response pairs replayed against the real provider: Pact, Spring Cloud Contract) or record/replay (a large "record" test captures traffic, small "replay" tests use it). [SEG ch. 14]
- **Go through all layers and verify state independently of the inputs:** write via the controller, read back with the same reading code production uses, in a separate transaction. [UT ch. 8, 10]

## 6. Database tests

- **Each developer gets a private DB instance (ideally local); schema and reference data live in source control and change only through migrations.** *Why:* a shared dev DB makes tests interfere and lets one developer's breaking change block others; a "model database" has no history and competes with git as the source of truth. [UT ch. 10]
- **Use the same DBMS vendor as production (version/edition may differ); avoid in-memory substitutes like SQLite for SQL tests.** *Why:* behavioral differences cause false alarms and, worse, false passes. [UT ch. 10; EST ch. 9]
- **Clean data at the start of each test (delete regular data in FK order; never touch reference data); no separate teardown.** *Why:* cleanup at the end is skipped when the build crashes or a debugger stops; a never-committed wrapping transaction behaves unlike production; restoring backups takes seconds per test. [UT ch. 10; EST ch. 9]
- **Use separate transactions/units of work for arrange, act and assert.** *Why:* production uses one per operation, and a shared ORM context caches data so the assert can read the cache instead of the DB. [UT ch. 10]
- **Run DB-backed tests sequentially unless parallelism is essential.** *Why:* parallel DB tests need unique data everywhere and harder cleanup; a container per test adds images, batching and disposal to maintain. [UT ch. 10]
- **Shorten DB tests with factory methods (defaults for irrelevant fields), a decorator that wraps the act in a transaction, and fluent data assertions; keep the cleanup in a base class.** Minimize data: only the tables and rows the query needs. Make tests resilient to schema evolution and run migrations on the test DB. [UT ch. 10; EST ch. 9]

## 7. Larger tests and system tests

- **Use larger tests for what unit tests structurally can't see:** unfaithful doubles (the mock's author misread the real dependency; mocks go stale silently), configuration (Google's number-one cause of major outages), behavior under load, unanticipated behaviors (Hyrum's Law), emergent behavior. [SEG ch. 14]
- **A larger test = obtain an SUT, seed data, act, verify; choose the SUT for the hermeticity/fidelity trade-off.** Prefer single-machine or isolated cloud SUTs over shared staging (conflicts, reservations, too late to block a release); production tests risk users seeing test data. [SEG ch. 14]
- **Shrink the SUT: replace out-of-scope servers, use in-memory stores where you're not testing persistence, split at UI/API and third-party boundaries; chain small pairwise integration tests instead of one enormous one.** *Why:* two low-fidelity (10% accurate) doubles in a big SUT make a bug 99% likely; E2E scenario count grows combinatorially with services. [SEG ch. 14]
- **System (web) tests cover user journeys, not every case; units and DAOs are tested below.** Use page objects (all UI automation per page; actions return the next page; explicit `isReady` waits); stable `id`/`data-*` attributes for elements; seed and reset state through test-only APIs that never ship to production; assert in the test with data the page objects return. [EST ch. 9]
- **Deployment configuration gets a smoke test: the SUT starts with production config.** Keep config in version control so it can be tested and bisected. [SEG ch. 14]
- **Give every larger test a documented owner and a clear failure message (what was measured, expected vs actual, trace IDs across processes).** *Why:* without an owner a large test rots; a stack trace is useless across process boundaries. [SEG ch. 14]
- **Do a cost/benefit check before each larger test:** cost to write, run, maintain; which bugs it catches; already covered by unit tests? [EST ch. 9]
- **Exploratory testing and bug bashes find unanticipated behavior; every bug they find becomes an automated test.** [SEG ch. 11, 14]

## 8. Running the suites

- **Run fast tests on every change; run slow suites before committing, on the code they cover, and in CI.** Keep unit and integration tests in separate suites. *Why:* a suite that takes an hour turns every one-line change into an hour of waiting, so people stop running it. [EST ch. 10; GCBC ch. 10; UT ch. 2]
- **Run larger tests in presubmit when bearable; otherwise in a separate post-submit build and the release pipeline.** *Why:* post-submit only means hunting for the culprit change. [SEG ch. 14]
- **Make the test environment match production closely; the gaps are where bugs breed.** [PP Tip 91]

## 9. Disagreements

**What a "unit" is and how isolated it must be.**
- Positions: a class, all mutable collaborators replaced (London) vs a unit of behavior with only shared/out-of-process deps replaced (classical) [UT ch. 2]; a small set of classes with no external dependencies, mocking dependencies to keep A's tests from failing on B's bugs [EST ch. 1, 8]; scope is the code *validated*, keep real dependencies when feasible [SEG ch. 11]; don't get hung up on it [GCBC ch. 10].
- **Apply:** define unit tests by speed and test-to-test isolation, and scope them to one behavior through the unit's public API; real in-process collaborators are fine. Replace a collaborator only for the reasons in `mocks-and-test-doubles.md`.

**Pyramid vs trophy.**
- Positions: pyramid [UT ch. 4; SEG ch. 11; EST ch. 1]; integration-heavy suites for microservices and DB-centric apps [EST ch. 1]; no scientific evidence either way (Trautsch et al. 2020) [EST ch. 1].
- **Apply:** pyramid by default; shift toward integration tests when the risk lives in the wiring (thin CRUD services, many collaborating services), but keep business rules unit-tested.

**In-memory databases.**
- Positions: avoid them, same DBMS as production [UT ch. 10]; favor real DBs for SQL tests [EST ch. 9]; in-memory stores are fine to shrink a large SUT [SEG ch. 14].
- **Apply:** anything that tests SQL, migrations, transactions or constraints runs on the production engine; in-memory stores are acceptable only where persistence is out of the test's scope.
