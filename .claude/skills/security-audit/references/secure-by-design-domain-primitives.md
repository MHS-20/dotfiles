# Secure by design: domain primitives and integrity of state

Make whole bug classes impossible through design: precise domain types, objects that are consistent from creation, no exposed mutability, explicit state, and failures that don't leak. General object design (value objects, aggregates, constructors, SOLID) is owned by **object-design**; race-safety mechanics by **code-quality**; refactoring mechanics by **refactoring**. This file keeps the security angle.

Format: **Rule** → *Why* → [source]. Quotes are verbatim; *(digest)* marks quotes taken from a Notion digest of the book.

Contents: 1. Security as a design concern · 2. Domain primitives · 3. Read-once objects · 4. Integrity of state · 5. Explicit state and concurrency · 6. Failures and exceptions · 7. Legacy code · 8. When not to · 9. Disagreements

## 1. Security as a design concern

- **Security is a concern that cuts across features.** One study found "78% could be directly classified as security features"; a "login page" story shipped while a direct download link served pictures without login. Write the concern instead: "all paths leading to the pictures must be guarded, and it's enough to miss just one of them for the concern to not be met". [SbD ch. 1, p. 7]
- **Ask domain experts, not security filters.** Instead of `validateForXSS(username)`, ask "In this context, what's a username supposed to look like?" → `[A-Za-z0-9_-]`, 4–40 chars, enforced in a `Username` type. `<script>` becomes impossible "And you haven't even started to think about security yet!" [SbD ch. 1, pp. 15–18]
- **Generic types are a door opener.** `register(String phoneNumber)` protects nothing; "Any integer between -2 billion and 2 billion is seldom a good representation of anything". Example: an order quantity of −1 Hamlet was accepted, billing collected nothing, the ledger credited the customer and inventory went up. It ran for months with "without anything being technically broken". [SbD ch. 1, p. 21; ch. 2, pp. 34–42]
- **Discuss upper limits when modeling.** "When modeling, discuss upper limits—that always yields interesting information". Quantity: no halves, zero means no line, max 240 (warehouse flow limit). [SbD ch. 2, p. 44]
- **Design doesn't replace everything.** Design "never covers all the security needs"; you still need output encoding on display, pen tests and reviews. [SbD ch. 1, p. 21; ch. 14, p. 344]

## 2. Domain primitives

- **Definition.** "A value object so precise in its definition that it, by its mere existence, manifests its validity is a domain primitive." Invariants are enforced in the constructor; domain operations (`Quantity.add`) live inside it, not in utility classes. [SbD ch. 5, pp. 115–116]
- **Nothing in the domain is a raw primitive.** "Nothing in a domain model should be represented by a language primitive or a generic type". Use domain primitives for "method arguments, constructor arguments, return values, and data fields in entities". *Why:* `addCust(String name, String phone, String fax, int creditStatus, int vipLevel)` compiles with swapped ints and grants the wrong credit level; `shipItems(int itemId, int quantity, ...)` swapped sent 78,549 packages of item 67. [SbD ch. 5, pp. 115, 132; ch. 2, pp. 42–43; ch. 12, pp. 297–298]
- **Context defines the rules, but don't redefine standards.** Your email local part may be stricter than the RFC. But "subtle differences in meaning are a common cause for security issues": introduce `BookId = ISBN | UnpublishedBookNumber` rather than bending ISBN. [SbD ch. 5, pp. 116–118]
- **Domain primitives make APIs safe by construction.** `sendAuditLogsToServerAt(InetAddress)` could ship audit logs anywhere; with `InternalAddress`, "The only input validation left to perform is a null check". [SbD ch. 5, p. 120]
- **Convert at the edge.** Public APIs use DTOs with protocol-level constraints; the first thing an API method does is convert DTO → domain primitives. Every service is a bounded context that validates and creates domain primitives on every inbound call. [SbD ch. 5, pp. 120–121; ch. 13, pp. 325–328]
- **They replace runtime taint tracking.** Validating constructors untaint data; "Domain primitives provide the same type of security that concurrent taint analysis would". [SbD ch. 5, pp. 133–136]
- **Money is amount + currency.** "Never represent money using a double". A partial `Amount` with currency looked up out of band paid a 100,000-tolar order as 100,000 euros after Slovenia adopted the euro. "Stay alert ... for contextual information that's transmitted out-of-band". [SbD ch. 12, pp. 317–319; ch. 2, p. 41]
- **Domain operations, not CRUD, in service APIs.** `setCustomerActivated(id, true)` lets any caller skip agreement and payment. `addLegalAgreement`, `addConfirmedPayment` and a derived `isActivated` let the service hold its invariants. This is the design-level cure for mass assignment and broken function-level authorization. [SbD ch. 13, pp. 326–328]
- **Introduce new terms when meaning changes.** "Avoid redefining existing terminology when semantics change. Introduce new terms". Rename `Payment` → `CashPayment` even if it breaks consumers, so the domain discussion happens. "Doing system integration by matching strings to each other is a dangerous practice". [SbD ch. 13, p. 329; ch. 11, pp. 282, 288]

Vulnerable vs fixed (sketch):

```java
// vulnerable: format checked inline, checksum and quantity range forgotten; reviewers miss what's absent
void addItem(String isbn, int qty) { if (!isbn.matches("[0-9]{9}[0-9X]")) throw ...; lines.add(...); }

// fixed: the entity only does semantic checks; raw values can't compile
void addItem(ISBN isbn, Quantity qty) { validState(isOpenForAmendment()); lines.add(new Line(isbn, qty)); }
final class Quantity { Quantity(int v) { inclusiveBetween(1, 240, v); this.value = v; } }
```
[SbD ch. 5, pp. 127–132]

## 3. Read-once objects

- **Wrap passwords, card numbers and SSNs in read-once objects.** The value is readable once (`getAndSet(null)`, then "Sensitive value has already been consumed"); the class is final, serialization throws, the field is `transient`, and `toString` masks. Clear char arrays after use. *Why:* the goal is to "facilitate detection of unintentional use". A `User` cached in the web session gained an SSN; Tomcat persists sessions to disk on shutdown; the read-once SSN threw "Not allowed on sensitive value" in staging and caught the leak. [SbD ch. 5, pp. 121–126]
- **Never log via `toString`.** `"Received " + tableReservation` leaks fields added later. "Always use explicit accessor methods for data that you want to log". [SbD ch. 12, p. 305]

## 4. Integrity of state

- **Consistent on creation.** Mandatory fields go in the constructor with `notNull`. "Setter-based initializations risk becoming incomplete". A bank dismissed findings until a tester created "an account without an owner". [SbD ch. 6, pp. 140–146]
- **No setters for business state.** "Protecting data fields with private and providing a setter method is like buying a high-class security door and leaving the key in the lock". Use `markPaid()` (only false→true), not `setPaid(boolean)`. [SbD ch. 6, p. 157]
- **Never hand out anything mutable.** Returning a mutable `Date`, `StringBuffer` or the live item list lets callers change entity state without the entity knowing. `addFreeShipping` mutating `order.orderItems()` from outside is a "security loophole ... we see quite often". Unmodifiable ≠ immutable: a customer changed copper wire from $9.00/kg to $0.01/kg inside an unmodifiable basket because the items were mutable. [SbD ch. 6, pp. 156–162]
- **Builders for complex invariants.** `build()` runs `checkInvariants()` and releases only consistent objects ("Think of a builder as a multistep constructor"). Cross-field invariants are checked at the end of every public method. [SbD ch. 6, pp. 149–154]
- **Treat the database as another system when others write it.** If you can't guarantee you're the only writer, "look at the database as a separate system and validate data when loading it" (`@PostLoad checkInvariants()`). [SbD ch. 6, p. 155]
- **Partially immutable entities.** `private final CustomerID custid`: changing the customer ID of a paid-but-unshipped order "kidnapped the order". [SbD ch. 7, p. 167]
- **Immutability helps availability too.** `synchronized` on every getter of a mutable `Customer` serialized reads during a campaign and caused timeouts. "Immutable values are safe to share between threads without locks: no locking, no blocking". [SbD ch. 4, pp. 88–95]
- **Contracts and fail fast.** "Many security problems arise because one part of the system assumes another part takes responsibility for something when, in fact, that part assumes the opposite". Check preconditions in all public methods ("at least check that the arguments aren't null"). Don't echo the bad value: "Such an echo might open up vulnerabilities". [SbD ch. 4, pp. 95–101; DSS ch. 4 §Accept Security Responsibility]

## 5. Explicit state and concurrency

- **Make state rules explicit objects.** "Hearing something like, 'It's just an if statement,' is a sign that you're on a dangerous slope". Rules scattered in services (`if (order.getPaid())`) get "missed or gradually undermined" → unpaid goods ship. Gambling sites confusing free credit with real money "have lost real money". Fix: a state object consulted at the start of each public method. Tip: draw the state graph and name each state. [SbD ch. 7, pp. 168–172]
- **Snapshots separate read from write privilege.** Read paths get an immutable snapshot and can't call mutators; "Only the clients that are allowed to make changes will have access to the domain service". [SbD ch. 7, pp. 174–180]
- **Split long lifecycles.** "Having 10 states is endurable. Having to juggle 15 states is simply too risky" → entity relay (phases without loop-back). [SbD ch. 7, p. 181]
- **Business races are integrity breaches.** $100 account; ATM $75 and transfer $50 concurrently both pass the balance check → −$25. Load the entity per request inside a transaction, or make it concurrency-safe. Race mechanics → **code-quality**; isolation levels → **distributed-systems**. [SbD ch. 7, pp. 165–166]

## 6. Failures and exceptions

- **Separate business from technical exceptions.** When one `IllegalStateException` meant both "No account matching" and DB failure, callers parsed messages. A message change let business exceptions escape, and "this is how sensitive data often ends up in logs or accidentally being displayed to the end user". Use a business exception hierarchy plus a catch-all. [SbD ch. 9, pp. 225–230]
- **No business data in technical exceptions.** `"Unable to retrieve account %s for %s"` logged the account number and customer on every DB error. "it's good design practice to never include business data in technical exceptions, regardless of whether it's sensitive or not". Use technical IDs. [SbD ch. 9, pp. 231–232]
- **Expected failures as results.** Insufficient funds is a `Result`, not an exception: no ambiguity, no payload in generic error logs. [SbD ch. 9, pp. 232–236]
- **Global handler: generic page, log, roll back.** Stack traces disclose language, DB, pool and ORM (an `SQLException` invites SQLi probing). "web applications should handle state-changing requests as transactions so that any error always results in no state change" *(digest)*. [SbD ch. 9, pp. 224–228; DSS ch. 13 §Exception and Error Handling; CCC ch. 22.7]
- **Availability is security.** "Any answer is better than no answer, even if that answer is rejecting the request"; set explicit timeouts ("the default timeout for a network call is infinite" in Java); bulkheads; fallbacks are domain decisions. Mechanics → **distributed-systems**. [SbD ch. 9, pp. 237–242]

## 7. Legacy code

- **Start at the semantic boundary**, not by wrapping every string ("only results in an explicit type system"). [SbD ch. 12, p. 296]
- **Migrate in three ways.** Direct replacement (small codebases). Discovery: `tryCreate…` behind the old API, log rejects, fix data first ("the purpose of the tryCreate methods isn't to prevent bad data from entering, but to discover it"). New API: delegate and deprecate the old signature. "The bad data was already there". [SbD ch. 12, pp. 297–303]
- **Signs to flag in review:** repeated defensive `!= null` deep in private methods ("code that doesn't trust itself"); the same rule validated two different ways (zip `length()==5 && parseInt>0` vs `[0-9]{5}`, since "inconsistency is what attackers love"); a domain type that only checks `notNull`; tests that only cover the good case; `Optional` for a mandatory value. [SbD ch. 12, pp. 305–316]
- **DRY is about knowledge, not text.** The same regex for order number and zip is not duplication; merging them couples contexts. A shared order model between Shipping and Finance broke Finance's *reserved ≥ sum of prices* invariant. [SbD ch. 12, pp. 310–313; ch. 3, p. 83]

## 8. When not to

- Hard to find a case: even temperatures have absolute zero. Wrapper allocation costs ~10 instructions, dwarfed by DB/network milliseconds. Only extreme number crunching or tiny devices justify skipping. Legacy: change signatures whenever you touch an entity. [SbD ch. 5, pp. 132–133]
- State objects: only with ≥ 2 states and non-trivial transitions ("not for a light bulb"). Entity relay: only with ≥ 10 states, no going back, few transition points. [SbD ch. 7, pp. 174, 187]

## 9. Disagreements

| Debate | Positions | Apply |
|---|---|---|
| Repair vs reject invalid input | SbD ch. 9: "Repairing data before validation is dangerous and should be avoided at all costs" (stripping `<>` turned `%3<Cscript%3>E` into URL-encoded `<script>`). DSS ch. 10: trimming spaces and stripping hyphens are fine in low-risk UI cases. | Reject by default. Normalize only to a canonical form that can't change meaning (Unicode NFC, trim), then validate strictly. Never sanitize-then-accept as the security control; encode on output. |
| Exceptions vs result types | SbD ch. 9 prefers results for expected failures. General error-handling style is owned by code-quality. | Security requirement either way: expected failures carry no sensitive payload into generic logs. |
| Generic validation libraries vs domain primitives | SbD ch. 1: a library filter needs every developer to be an expert. Code-quality: validate at boundaries. | Use domain primitives inside the domain, and libraries for protocol-level checks at the edge. |
