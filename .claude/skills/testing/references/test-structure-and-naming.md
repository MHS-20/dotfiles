# Test structure and naming

**Contents:** 1. One behavior per test · 2. Arrange / act / assert · 3. Assertions · 4. Naming tests · 5. Fixtures and shared setup · 6. Duplication: DAMP vs DRY · 7. Parameterized tests · 8. Test DSLs and helpers · 9. Organizing test code · 10. Disagreements

## 1. One behavior per test

- **Test behaviors, not methods: list every behavior (each rule, each error path, each boundary) and give each its own test.** *Why:* a single `testAssess()` for a mortgage assessor passed even if banned customers were approved; one test per method grows convoluted as the method grows and forces edits to old tests when new behavior is added.
- **A behavior = a guarantee about how the system responds to inputs in a given state; express it as given/when/then.** "Given an empty account, when withdrawing, then the transaction is rejected." Methods and behaviors map many-to-many.
- **One act per test.** Split arrange-act-assert-act-assert. *Why:* the failure no longer says which behavior broke, and upstream acts corrupt downstream assertions. Exceptions in §10.
- **Several assertions are fine if they check one behavior's outcomes.** *Why:* a purchase has two outcomes (success and reduced inventory); splitting them adds code and no clarity.
- **Expect more test code than production code for logic-heavy classes** (300 lines of tests for 100 of code is normal). *Why:* less test code than real code often means untested behaviors.

## 2. Arrange / act / assert

- **Make the three sections visible (blank lines; comments only when a section needs internal blank lines).** Given-When-Then is the same, more readable for non-programmers.
- **The act should be one line; a two-line act exposes a leaky API.** *Why:* `Purchase()` followed by a separate `RemoveInventory()` lets a caller forget the second call and corrupt inventory. Less strict for utility/infrastructure code.
- **The arrange may be the largest section; once it's much larger than act + assert, extract factory methods or builders.** A huge arrange in a unit test is a design smell.
- **No branching or loops in tests.** *Why:* tests must be "obvious upon inspection" because nobody tests the tests; a single string concatenation in an expected URL hid a double-slash bug. Put unavoidable logic in a named, single-purpose helper.
- **Name the system under test `sut` (or consistently mark it).** *Why:* with many dependencies, readers waste time finding what's being tested.
- **With TDD, write the assert first.**

## 3. Assertions

- **Use the most specific matcher available; avoid `assertTrue(x == y)`.** *Why:* "expected true but was false" says nothing; `assertEquals(10, offset, "All pages must have 10 as offset")` or `containsAtLeast(...)` → "missing entry: custom_class_1" says everything.
- **Make every failure message carry expected, actual and the relevant inputs; add a description when the matcher can't.** "Expected an account in state CLOSED, but got account: {name: my-account, state: OPEN}." In Go: `t.Errorf("Add(2, 3) = %v, want %v", got, 5)`. Give objects readable string forms so failures don't print memory addresses.
- **Compare whole value objects with equality instead of asserting field by field.** *Why:* four field assertions are noise and invite test-only getters; equality keeps internals hidden. Define equality in production only if a production client needs it; otherwise compare in the test helper.
- **Assert equality, not identity, for values.**
- **Precise, not vague and not over-precise:** `area == 25`, not `area > 0`; assert membership when order isn't guaranteed. *Why:* vague assertions give "a false sense of security"; over-precise ones fail on correct changes.
- **Compare floats with a tolerance; never exact equality.**
- **Assert exceptions by type *and* message keyword.**
- **For mutable entities, assert on recorded domain events (`assertContains(PlayerMoved(...))`) rather than adding getters.** If a test passes on an implementation that only records the event, specify the missing behavior with another test or drop the unobservable state.
- **Hide unavoidable assertion bulk behind domain assertions:** composed results (`assertEquals("HBchl", hvacState())`), fluent assertion helpers, custom matchers (`compilationErrorOnLine(10)`).
- **Don't assert exact strings in many tests; centralize them in one custom assertion.** *Why:* changing "Final grade: 100/100" wording otherwise breaks every test.

## 4. Naming tests

- **Name each test after the behavior and its outcome, readable as a sentence by someone who knows the domain.** `Delivery_with_a_past_date_is_invalid`, `shouldNotAllowWithdrawalsWhenBalanceIsEmpty`, `it_converts_an_amount_using_the_exchange_rate`, `testGetEvents_inChronologicalOrder`. *Why:* the name is often the only thing in the failure report; reading all names should tell you what the system does. Long names are fine; nobody calls them.
- **"And" in a test name means two behaviors: split it.**
- **Don't make the method name the subject of the test name for business logic** (`IsDeliveryValid_InvalidDate_ReturnsFalse`). *Why:* renaming the method forces renaming tests, and the name says how, not what. Fine for utility code with one obvious behavior.
- **Be specific: "past date", not "invalid date".**
- **Pick one convention per codebase (or at least per test class) and keep it.**
- **Name parameter sets in parameterized tests.** *Why:* "excludesInvalidCoupons.alreadyRedeemed failed" explains the failure; "[3]" doesn't.

## 5. Fixtures and shared setup

- **Construct each test's own objects; share construction code through factory methods or test data builders, not through mutable fields set in a constructor/`setUp`.** *Why:* changing the shared store's stock from 10 to 15 silently changed every test's assumptions; readers must look elsewhere to know what the test runs against.
- **Values the assertion depends on belong in the test body.** *Why:* an engineer added a fourth (hazardous) item to the shared order for a new test, and the "three items → large package" test silently became a four-item test. Override setup defaults in the test when needed ("Donald Knuth" vs "Margaret Hamilton").
- **Shared setup is fine for objects no test cares about the details of:** the SUT with default collaborators, required-but-irrelevant metadata, a DB connection in an integration base class. Shared constants must be immutable.
- **Never share mutable state between tests; if an expensive resource must be shared, reset it before each test (or after).** *Why:* a broken second test passed because the first test had already marked the order "delayed" in a shared DB; a shared bank with a modified exchange rate made a later test get $13 instead of $12.
- **Factories take the values the test cares about and default the rest** (`CreateStoreWithInventory(Shampoo, 10)`, `newContact(firstName: "Ada")`); prefer Object Mother with default arguments, builders where the language lacks named parameters. Consider slightly randomizing unset defaults so tests can't depend on them.
- **Required-but-irrelevant constructor data in many tests hints the function takes more than it needs** (pass `Address` + items, not a whole `Order`).

## 6. Duplication: DAMP vs DRY

- **Prefer DAMP (descriptive and meaningful phrases) over DRY in test bodies: some repetition is fine if each test reads on its own.** *Why:* tests must be self-evidently correct; `createForumAndRegisterUsers` + `validateForumAndUsers` hid details and a bug behind helpers.
- **Still refactor real duplication: repeated technical setup, repeated multi-line assertions, near-identical tests.** *Why:* a snippet copied into 10 tests has to be changed in 10 places when production changes.
- **Copy-and-edit is acceptable while exploring combinations; factor out common parts afterwards.**
- **Avoid one `validate()` called at the end of every test.** *Why:* intent disappears and one bug fails dozens of tests. Validation helpers should assert one conceptual fact.

## 7. Parameterized tests

- **Use them when cases share a skeleton; keep positive and negative cases together only when the inputs make each case obvious, and don't parameterize complex behaviors.** *Why:* 21 near-identical 5-line tests are 105 lines of noise; a generic `Can_detect_an_invalid_delivery_date(daysFromNow, expected)` hides which fact failed.
- **Generate data that isn't a compile-time constant with a data method (e.g. relative days, not `DateTime.Now`).**

## 8. Test DSLs and helpers

- **Grow a domain-specific testing language out of repeated test code** (`makePages(...)`, `submitRequest(...)`, `assertResponseIsXML()`, `wayTooCold()`). *Why:* irrelevant API mechanics (path parsing, casts) bury the intent; tests should read as prose. Evolve it by refactoring, don't design it up front.
- **Keep only relevant data in a test.** *Why:* team colors and car models in a race-winner test distract from the starting positions that matter.
- **Test infrastructure shared across suites is a product: it needs owners, docs and its own tests.**
- **Dual standard:** efficiency shortcuts that would be unacceptable in production (string concatenation in a loop) are fine in tests; cleanliness shortcuts never are.

## 9. Organizing test code

- **Production code must never depend on test code.** Keep them in separate files/modules with explicit imports, and package/deploy tests separately. *Why:* production paths that change behavior under test (the "dieselgate" pattern) leave real paths untested.
- **Name test files and doubles consistently (`XTest`, `FakeX`, `TestingX` for testing subclasses).** *Why:* navigation between code and tests is a daily cost; if it's painful, people stop writing tests. Keep tests next to the code unless deployment size forces otherwise, and then have a good reason.
- **A test class per production class is a navigation convention, not a design: test the unit's behaviors through its API, don't mirror every production method with a test method.** *Why:* one-test-method-per-production-method suites are structurally coupled; any reorganization of classes breaks them.
- **Keep each suite runnable with one command and quick feedback; separate fast and slow suites.**

## 10. Disagreements

**"Should" in test names.**
- Positions: avoid "should be" — a test states a fact, not a wish; start names with "should" to read as a sentence; `it_`/`when_` sentences.
- **Apply:** follow the codebase's existing convention; when there's none, use a plain present-tense fact (`delivery_with_a_past_date_is_invalid`). The requirement is a readable behavior plus outcome, not the word choice.

**Multiple acts in one test.**
- Positions: never in unit tests; acceptable only for slow integration/E2E tests where state flows naturally or the external dependency is hard to bring into state (rate-limited bank sandbox); alternating when/then blocks are acceptable for multistep processes; Single Act Rule.
- **Apply:** one act per unit test. Multistep journeys belong in a few larger tests, and each step's assertion should name what it checks.

**Shared setup methods.**
- Positions: no constructor/`setUp` fixtures in unit tests, factory methods instead; setup is fine for the SUT and irrelevant defaults; `setUp` that rebuilds fresh objects per test promotes isolation.
- **Apply:** `setUp` may build fresh, default-configured objects that no assertion depends on; anything a test's outcome depends on is set in that test.

**One test class per production class.**
- Positions: convention for navigation; structural coupling makes tests fragile.
- **Apply:** file-per-class is fine for finding things; what must not mirror production is the test *content* (one test per behavior through the public API, not one per method).
