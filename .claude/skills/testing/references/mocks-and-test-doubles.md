# Mocks and test doubles

The short form (stubs for queries, mocks for commands) lives in **object-design** `methods-queries-commands.md`; this file owns the depth. Contents: 1. Vocabulary · 2. Decide: real, fake, stub or mock · 3. Stubs · 4. Mocks and spies · 5. Fakes · 6. Faking the outside world (time, third parties, legacy) · 7. Disagreements

## 1. Vocabulary

| Double | What it does | Verify calls on it? | Source |
|---|---|---|---|
| Dummy | Fills a parameter, never used | No | UT ch. 5; EST ch. 6 |
| Stub | Returns canned answers to queries (incoming data) | **Never** | UT ch. 5; EST ch. 6; SEG ch. 13; ODSG ch. 6 |
| Fake | Working, simplified implementation (in-memory DB, fake file system), same contract | No; assert on its state | SEG ch. 13; GCBC ch. 10; WELC ch. 3 |
| Mock | Records calls to commands (outgoing side effects) for verification | Yes | UT ch. 5; EST ch. 6 |
| Spy | Handwritten mock (or wrapper of the real object) that records calls for ordinary assertions | Yes, via its recorded data | UT ch. 9; ODSG ch. 7; EST ch. 6 |

- **"Mock" the tool ≠ mock the double: a `Mock<T>` configured with `Returns(...)` is a stub.** [UT ch. 5; GCBC ch. 10]
- **Commands map to mocks, queries to stubs (CQS).** A double that is both is fine if setup and verification target different methods. [UT ch. 5; ODSG ch. 6–7; EST ch. 6]

## 2. Decide: real, fake, stub or mock

Order of preference: **real implementation → fake → stub → mock/interaction check.** [SEG ch. 13; GCBC ch. 10; CCC ch. 20]

- **Use the real implementation when it's fast, deterministic and has simple dependencies; always for values and entities.** Money, dates, addresses, collections, `Book`, `Order` — instantiate them. *Why:* mocking a value or entity adds setup, hides real behavior, and breaks when the class changes; real objects give fidelity. A bug in a real dependency failing many tests is a good signal, and CI points at the change. [SEG ch. 13; EST ch. 6; UT ch. 2, 7; CCC ch. 20]
- **Replace a dependency when using it is slow, nondeterministic, unsafe or impossible:** a database or web service, the clock or randomness, a real payment or email (protect the world from the test), hard-to-trigger failures (exceptions, timeouts), or a deep graph of sub-dependencies you'd have to build. *Why:* tests that debit real accounts, show "fake test item" products to users, or inflate a server's error rate harm real systems; tests reading live balances flake. [GCBC ch. 10; EST ch. 6; SEG ch. 13; UT ch. 2]
- **"Too much to construct" is a design smell before it's a reason to mock.** *Why:* mocks hide the large object graph instead of fixing it; prefer the production factory/DI wiring with one swapped part. [UT ch. 2; SEG ch. 13; EST ch. 7]
- **Don't mock what you don't own: wrap third-party libraries in your own adapter, mock or fake the adapter in unit tests, and integration-test the adapter against the real library.** *Why:* a mock of a library you don't fully understand encodes your misunderstanding; a library upgrade that changes behavior then passes all unit tests; Hibernate-level mocking is unmaintainable. The adapter confines the upgrade ripple to one class and one test. [UT ch. 9; EST ch. 6; SEG ch. 13]
- **Mock only types you own, at the edge, for effects others observe.** See §4. [UT ch. 5, 8–9]
- **Use the path of least resistance in borderline cases.** If a double costs more effort than the real thing, use the real thing; keep using it until it becomes too slow, then switch. [LTDD ch. 14; SEG ch. 13]
- **Excessive mocking is a design signal.** *Why:* tests that need many doubles are unclear, brittle and less effective, and usually point at a class with too many responsibilities or collaborators. [SEG ch. 13; EST ch. 6–7; UT ch. 7]

## 3. Stubs

- **Stub a query to put the system under test into the state the test needs, and never assert how often or in what order it was called.** *Why:* calling a side-effect-free query twice instead of caching it is a refactoring; `verify(stub).GetNumberOfUsers()` turns that into a failure. [UT ch. 5; ODSG ch. 6; SEG ch. 13; EST ch. 6]
- **Each stubbed function should relate directly to an assertion; stub few functions.** *Why:* if you have to step through the implementation in your head to see why something is stubbed, the test leaks implementation and is unclear. Many stubs = overuse or an overloaded class. [SEG ch. 13]
- **Know the limits of stubs:** they hardcode part of the real contract (`add(1, 2)` returns 3) with no fidelity check, and can't hold state (save-then-get can't be tested). Prefer a fake or the real thing when the SUT depends on the contract. *Why:* a stubbed `getBalance()` ignored the documented "rounded down to 10" behavior. [SEG ch. 13; GCBC ch. 10]
- **Stubs shine for hard-to-trigger answers: errors, timeouts, empty or huge results.** [SEG ch. 13; EST ch. 6]

## 4. Mocks and spies

- **Verify interactions only for state-changing calls whose effect is visible outside your system (unmanaged dependencies: message bus, email, third-party API, support logs).** *Why:* those calls are a contract; calls between your own classes are implementation, and mocking them (London style) makes every refactor fail tests. Mocking `IStore.RemoveInventory` from `Customer` broke on refactors; mocking `IEmailGateway.SendReceipt` from the controller didn't. [UT ch. 5, 8; SEG ch. 13]
- **Don't use mocks for your application database; verify its final state with a real instance.** *Why:* splitting a table or changing a stored-procedure parameter isn't a behavior change. [UT ch. 5, 8]
- **Prefer state verification; use interaction tests only when there's no real or fake option, or when the number/order of calls is the behavior (a cache must hit the DB at most once).** Supplement interaction-only unit tests with a larger test that checks state. *Why:* `verify(sorter).sort(...)` can't tell you the list is sorted; interaction-heavy suites become "change-detector tests". [SEG ch. 12–13; GCBC ch. 10]
- **Verify at the very edge: mock the last type before the external system (the bus's `Send(string)`), not an intermediate domain wrapper.** *Why:* more of your code runs (protection), and you assert the actual message other systems receive (resistance); the domain wrapper interface can then be deleted. [UT ch. 9]
- **Check both that expected calls happened and that no unexpected ones did (`Times.Once` + no other calls).** *Why:* compatibility goes both ways: a duplicate or extra message breaks consumers too. [UT ch. 9; ODSG ch. 7]
- **Avoid over-specification: verify only the relevant method and arguments, one behavior per test (use `any()` for the rest).** *Why:* a greeting test that pins every call fails when an unrelated call changes. [SEG ch. 13; EST ch. 6]
- **Prefer a handwritten spy at the system edge.** *Why:* it reuses assertion code (`busSpy.ShouldSendNumberOfMessages(1).WithEmailChangedMessage(...)`), reads well, and acts as an independent auditor instead of trusting production code. [UT ch. 9; ODSG ch. 7]
- **Don't reuse production constants or message builders in assertions; spell out expected literals.** *Why:* if the test builds the expected message with the production builder, a wrong format passes (a tautology). [UT ch. 9]
- **Mocks belong in tests of orchestration code (controllers/services), not in tests of domain logic.** *Why:* domain classes shouldn't talk to unmanaged dependencies; if they do, record domain events and dispatch them from the controller, then unit-test the events. [UT ch. 7, 9]
- **The number of mocks in a test doesn't matter; it equals the number of unmanaged dependencies the operation touches.** "One mock per test" is a misconception. [UT ch. 9]
- **Logging:** test support logs (read by support staff, a business requirement) through a domain-level `DomainLogger` mock or event; don't test diagnostic logs (developers only). Exact log text needs less fidelity than bus messages. [UT ch. 8–9]
- **Capture arguments when the object to check is created inside the method and not returned (argument captor), but first consider extracting that creation into a pure function and testing it directly.** [EST ch. 6–7]

## 5. Fakes

- **A fake must honor the real contract: same outputs, same errors, same state changes, for every input the tests use.** *Why:* a fake bank account that throws on negative amounts, like the real one, caught a negative-invoice bug that a mock happily accepted. Perfect fidelity is only needed "from the perspective of the test" (a fake hash needn't produce the same hash values). [SEG ch. 13; GCBC ch. 10]
- **The team that owns the real implementation writes and maintains the fake, and tests it with contract tests that run against both the fake and the real thing.** *Why:* an untested fake drifts from the real implementation as it evolves. [SEG ch. 13; GCBC ch. 10]
- **Fake at the root (the DB API), not every class that calls it; fail fast on unsupported paths.** [SEG ch. 13]
- **No fake available? Ask the owners; otherwise wrap the API in your own class and fake that (and offer it back).** Weigh the cost: worth it with many users, not with a handful. [SEG ch. 13]
- **Test-only accessors on a fake are fine (`getActualBalance()`, `getLastLine()`); the code under test sees only the interface.** Hold the fake by its concrete type in the test. [GCBC ch. 10; WELC ch. 3]
- **Fakes let you assert end state, which keeps tests independent of how the code reaches it.** *Why:* refactoring `debit`/`credit` into `transfer` broke every mock-based test and none of the fake-based ones. [GCBC ch. 10]

## 6. Faking the outside world

- **Control time: inject the clock at the edge of the operation (service) and pass the current instant into domain code as a value; never read the system clock in code under unit test.** *Why:* a static `DateTimeServer` is shared global state that pollutes production code; tests that assert against real dates fail at midnight, across time zones, or after a hardcoded date passes and block everyone's builds. [UT ch. 11; EST ch. 6–7; SEG ch. 13; CCC ch. 20]
- **Stub randomness and ID generation the same way.** [GCBC ch. 10; UT ch. 2]
- **In legacy code, fakes are the main sensing tool:** extract the hardware/API call behind an interface and pass a fake that records what it was asked to do. "Simple fake objects suffice in most situations"; mocks when you need many. Seam mechanics live in **refactoring** `legacy-code-seams.md`. [WELC ch. 3]
- **Mocking a concrete class to keep part of its behavior signals mixed responsibilities.** Split it into a pure calculator and a gateway behind an interface. [UT ch. 11]

## 7. Disagreements

**London (mockist) vs classical (Detroit).**
- Positions: mock all mutable collaborators to isolate a class, discover collaborators outside-in [UT ch. 2 (describing London); EST ch. 8]; Aniche mocks dependencies so A's tests don't fail on B's bugs, and accepts the coupling ("I appreciate that my tests break when I change how a class interacts") [EST ch. 6, 8]. Classical: replace only shared/out-of-process deps, mock only unmanaged deps at the edge, mocks only in integration tests [UT ch. 2, 5, 8–9]; real > fake > stub > interaction, mockist testing "difficult to scale" and mock overuse was a hard lesson at Google [SEG ch. 13]; mock only non-business entities [CCC ch. 20]; author regrets early mockist habits [GCBC ch. 10]; use the path of least resistance [LTDD ch. 14].
- **Apply:** classical by default. Use real in-process collaborators (values, entities, domain services); fakes (owner-provided, contract-tested) for owned infrastructure; stubs for queries; mocks or spies only for commands whose effect leaves the system, verified at the last owned adapter. Use mock-driven outside-in design when you're exploring an interface that doesn't exist yet, then switch those tests to real collaborators or delete them once it does.

**Fakes vs mocks when the real thing can't be used.**
- Positions: prefer fakes over mocks [SEG ch. 13; GCBC ch. 10]; "you either use the real implementation or mock it … I rarely use fakes" because fakes can drift like mocks [EST ch. 6].
- **Apply:** prefer a fake when one exists and is contract-tested against the real implementation; otherwise a stub/mock is fine for unit tests, backed by an integration test against the real thing.

**Mocking frameworks for stubs.**
- Positions: don't use mocking tools to build stubs/fakes, only dummies; they hurt readability and refactoring [ODSG ch. 6]; Khorikov and Aniche use framework stubs routinely [UT ch. 5; EST ch. 6].
- **Apply:** framework stubs are fine for one-off canned answers; write a handwritten fake or spy when the double is reused across tests or carries assertions.

**Interaction tests in unit tests of services.**
- Positions: verify command calls with a mock or spy in the unit test of a service [ODSG ch. 7]; mocks only in integration tests [UT ch. 9]; interaction testing when the interaction is what matters [EST ch. 6].
- **Apply:** verifying an outgoing command is right when that command *is* the behavior (an event dispatched, an email sent), whatever the test's level; never verify calls between your own domain objects.
