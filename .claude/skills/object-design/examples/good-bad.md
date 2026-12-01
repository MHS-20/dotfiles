# Good/bad pairs

Language-neutral pseudocode (Java-like). Each pair names the rule and source.

## 1. Policy hidden in a service → behavior on the data, variation as strategy [CC2 ch. 13]

Bad:
```java
class HoldingService {
  int checkIn(String barCode, Date date, String branchId) {
    Holding h = find(barCode);
    h.checkIn(date, branches.find(branchId));
    Patron p = patronWith(h);
    if (h.dateLastCheckedIn().after(h.dateDue())) {          // lateness policy hidden here
      int fine = switch (h.material().type()) {               // and fine policy here
        case BOOK, NEW_RELEASE_DVD -> h.material().type().dailyFine() * h.daysLate();
        default -> Math.min(1000, 100 + h.material().type().dailyFine() * h.daysLate());
      };
      p.addFine(fine);
    }
    ...
  }
}
```
Good:
```java
class HoldingService {                      // orchestrates only
  int checkIn(...) {
    ...
    if (holding.isLate()) patron.addFine(holding.lateFine());
  }
}
class Holding {
  boolean isLate() { return dateLastCheckedIn().after(dateDue()); }
  int lateFine()   { return material().type().fineFor(daysLate()); }
}
enum MaterialType {
  BOOK(21, new DaysLateFine(10)), DVD(3, new CappedFine(100)), ...;
  int fineFor(int daysLate) { return fineStrategy.fineFor(daysLate); }
}
```
New fine scheme = one new `FineStrategy` class + one enum line. Done *when the new scheme was requested*, not speculatively.

## 2. LSP break → composition / immutability [CA ch. 9; CCC ch. 19]

Bad: `class Square extends Rectangle { setWidth(w) { super.setWidth(w); super.setHeight(w); } }` — a client doing `r.setWidth(5); r.setHeight(2)` gets area 4, so it starts checking `instanceof Square`.

Good: immutable shapes behind a `Shape` interface with `area()`; or no subtype relation at all. Clients never ask which shape they hold.

## 3. Service locator and optional dependency → explicit constructor injection [ODSG ch. 2]

Bad:
```java
class InvoiceMailer {
  InvoiceMailer(Container c) { this.c = c; }
  void send(Invoice i) {
    Mailer m = c.get("mailer");
    Logger log = c.has("logger") ? c.get("logger") : null;
    if (log != null) log.info("sending " + i.id());
    m.send(...);
  }
}
```
Good:
```java
final class InvoiceMailer {
  InvoiceMailer(Mailer mailer, Logger logger) { ... }   // NullLogger injected where logging is off
  void send(Invoice invoice) { logger.info(...); mailer.send(...); }
}
```

## 4. Getter-driven decision → tell, don't ask [ODSG ch. 6; CC2 ch. 12]

Bad: `if (line.product().discountPercentage() != null) net = line.amount() * (1 - line.product().discountPercentage() / 100); else net = line.amount();` repeated in invoice, cart and report code.

Good: `Money net = line.netAmount();` — the rule lives once, in the object that owns the data.

## 5. Mutable value shared by reference → immutable value + domain command [ODSG ch. 4; CCC ch. 3]

Bad: `Date reminder = appointment.time(); reminder.addHours(-1);` moves the appointment itself.

Good: `Instant reminder = appointment.time().minus(Duration.ofHours(1));` (immutable time); rescheduling is `appointment.reschedule(newTime)`, which checks the transition.

## 6. Decorator for a cross-cutting concern instead of a flag or subclass [ODSG ch. 9; GoF ch. 13]

Bad: `class JsonFileLoader { JsonFileLoader(boolean useCache) ... if (useCache && cache.has(p)) ... }` or `class CachedJsonFileLoader extends JsonFileLoader`.

Good: `FileLoader loader = new CachedFileLoader(new JsonFileLoader(), cache);` — caching tested on its own, works for any `FileLoader`.

## 7. Entity leaking across the boundary → response model [CA ch. 20, 22; ODSG ch. 8]

Bad: a controller returns the JPA `Order` entity serialized to JSON; the UI then needs a field, someone adds a getter, and the next refactor of `Order` breaks the API.

Good: the use case returns `OrderSummary(id, status, totalFormatted)`; the presenter/serializer maps it; `Order` keeps its getters private.

## 8. Over-design: one-implementation abstractions → concrete until a second case [CC2 ch. 19; ODSG ch. 10; CCC ch. 19]

Bad: `IPriceCalculator` / `PriceCalculatorImpl` / `PriceCalculatorFactory` / `AbstractPriceCalculator` for one pricing rule with no external dependency.

Good: `final class PriceCalculator` used directly. Extract an interface when a second implementation or a boundary appears; a trusted test suite keeps that later change cheap.
