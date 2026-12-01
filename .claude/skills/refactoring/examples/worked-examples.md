# Worked examples

## 1. Tidy first, then change (guard clause + explaining variable)

Change request: free shipping for members. Before:
```python
def shipping(order):
    if order.items:
        if not order.is_digital:
            cost = 5 + 0.1 * sum(i.weight for i in order.items) * (2 if order.express else 1)
            return cost
    return 0
```
Commit 1 (tidy, no behavior change): guards + explaining variable.
```python
def shipping(order):
    if not order.items: return 0
    if order.is_digital: return 0
    weight = sum(i.weight for i in order.items)
    speed_factor = 2 if order.express else 1
    return 5 + 0.1 * weight * speed_factor
```
Commit 2 (behavior): `if order.customer.is_member: return 0`. Review of commit 1 checks equivalence only; commit 2 is a one-line diff with its test. [TF ch. 1, 8, 16]

## 2. Extract Variable that changed behavior

```java
if (user != null && user.isAdmin()) ...
// "explained":
boolean present = user != null;
boolean admin = user.isAdmin();     // NPE: short-circuit lost
if (present && admin) ...
```
Keep the guarded part inside the condition or extract a method `isAdmin(user)`. [RG Extract Variable; Fowler ch. 6]

## 3. Legacy: sprout instead of editing untested code

`postEntries(entries)` (untested, class needs a DB to construct) must skip duplicates. Instead of adding a loop inline: TDD `uniqueEntries(entries)` as a new (static if needed) method, call it on the first line. The old method stays untested — note it. [WELC ch. 6]

## 4. Parameterize Constructor keeping clients unchanged

```java
public Dispatcher() { this(new MailService()); }   // old signature, unchanged callers
Dispatcher(MailService service) { this.service = service; }  // tests pass a fake
```
[WELC ch. 9, 25]

## 5. Migration: double-write bug

```php
function update_membership($row) {
  $ok = write_old($row);
  write_new($row);          // result ignored → silent drift
  return $ok;
}
```
Fix: return failure if either write fails; run a consistency checker before reading from the new table. [RaS ch. 10]

## 6. Published method rename

```java
/** @deprecated use getOfficeTelephoneNumber() */
@Deprecated public String getTelephoneNumber() { return getOfficeTelephoneNumber(); }
public String getOfficeTelephoneNumber() { ... }   // body moved, never copied
```
[Fowler ch. 2, 10]
