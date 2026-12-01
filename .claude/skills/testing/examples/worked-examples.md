# Worked examples (bad → good)

Short, language-neutral pseudocode. Each pair names the rule and source.

## 1. Brittle structure test → outcome test [UT ch. 4]

```
// Bad: asserts how the renderer is built
test MessageRenderer_uses_correct_sub_renderers:
  r = new MessageRenderer()
  assert r.subRenderers == [HeaderRenderer, BodyRenderer, FooterRenderer]

// Good: asserts what clients get
test Rendering_a_message:
  html = new MessageRenderer().render(Message(header:"h", body:"b", footer:"f"))
  assertEquals("<h1>h</h1><b>b</b><i>f</i>", html)
```
Replacing `BodyRenderer` with an equivalent `BoldRenderer` breaks the first test and not the second.

## 2. Verifying a stub → asserting the result [UT ch. 5; ODSG ch. 6; SEG ch. 13]

```
// Bad
db = stub(Database); when(db.numberOfUsers()).return(10)
report = new Controller(db).createReport()
assertEquals(10, report.numberOfUsers)
verify(db, times(1)).numberOfUsers()      // pins the implementation

// Good: drop the verify; the returned report is the behavior
```

## 3. Mocking an internal collaborator → mocking only the external effect [UT ch. 5, 8–9]

```
// Bad: Customer ↔ Store is intra-system
storeMock = mock(Store); customer.purchase(storeMock, SHAMPOO, 5)
verify(storeMock).removeInventory(SHAMPOO, 5)

// Good: real Store; mock only the email gateway (unmanaged, observable)
store = new Store(); store.addInventory(SHAMPOO, 10)
bus = new BusSpy()
sut = new CustomerController(store, bus)
assertTrue(sut.purchase(customerId, SHAMPOO, 5))
assertEquals(5, store.inventoryOf(SHAMPOO))
bus.shouldSendNumberOfMessages(1).withReceipt("customer@email.com", "Shampoo", 5)
```

## 4. Mock repeating a wrong assumption → fake honoring the contract [GCBC ch. 10]

```
// Bad: passes, but real BankAccount.debit throws on negative amounts
account = mock(BankAccount)
payments.settle(account, invoice(balance: -5))
verify(account).debit(-5)

// Good: owner-provided fake enforces the same contract → test fails, bug found
account = new FakeBankAccount(startingBalance: 100)
payments.settle(account, invoice(balance: -5))
assertEquals(105, account.actualBalance())
```

## 5. Leaking the algorithm → hardcoded expectations [UT ch. 11; SEG ch. 12]

```
// Bad
test add(a, b): assertEquals(a + b, Calculator.add(a, b))

// Good
cases (1, 3, 4), (11, 33, 44), (100, 500, 600)
test add_returns_the_sum(a, b, expected): assertEquals(expected, Calculator.add(a, b))
```

## 6. Shared mutable fixture → per-test setup with a factory [UT ch. 3; GCBC ch. 11]

```
// Bad
setUp: order = Order(items: [i1, i2, i3])          // another test later adds a 4th item
test three_items_make_a_large_package: assertTrue(label(order).isLarge)

// Good
test three_items_make_a_large_package:
  assertTrue(label(orderWithItems(3)).isLarge)
test two_items_are_not_a_large_package:
  assertFalse(label(orderWithItems(2)).isLarge)
```

## 7. One test per method → one test per behavior, with boundaries [GCBC ch. 11; EST ch. 2]

```
// Bad: a single testAssess() for an approved customer

// Good
rejects_applicant_with_bad_credit_rating
rejects_applicant_with_existing_mortgage
rejects_banned_applicant
max_loan_is_ten_times_income_minus_outgoings
rejects_applicant_whose_outgoings_exceed_income   // found while listing behaviors
credit_score_exactly_at_threshold_counts_as_good   // on point
credit_score_one_below_threshold_counts_as_bad     // off point
```

## 8. Testing a private helper → extracting it [UT ch. 11; GCBC ch. 11; CCC ch. 20]

```
// Bad: /** visible for testing */ boolean isCreditRatingGood(customerId)

// Good: CreditRatingChecker.isCreditRatingGood(customerId) is a public class
// with its own tests (service error, below / at / above threshold);
// MortgageAssessor is tested through assess() with a real or faked checker.
```

## 9. Real clock → time as a value [UT ch. 11; CCC ch. 20; EST ch. 7]

```
// Bad: if (LocalDate.now() is Dec 25) applyDiscount   → untestable most of the year
// Good: service reads clock.now() once; domain takes `today` as a parameter
test christmas_gets_15_percent: assertEquals(85.0, discount.apply(100.0, today: 2026-12-25))
test other_days_get_no_discount: assertEquals(100.0, discount.apply(100.0, today: 2026-12-24))
```

## 10. Sleep-based wait → polling with timeout [SEG ch. 11, 14]

```
// Bad: submit(); sleep(2s); assert page.contains(result)     // slow, flaky under load
// Good: submit(); waitUntil(() -> page.contains(result), timeout: 5s, poll: 10ms)
```

## 11. Property-based test with a known-by-construction oracle [EST ch. 5; PP Tip 71]

```
property indexOf_finds_an_inserted_value(list of 100 ints in [-1000,1000],
                                         value in [1001,2000], at in [0,99], start in [0,99]):
  list.insert(at, value)
  expected = at >= start ? at : -1
  assertEquals(expected, indexOf(list, value, start))
// When it fails, copy the shrunk counterexample into a regular unit test.
```
