# Review-comment log

Every substantive comment a human reviewer leaves on my CRs. Each one shows something my own review missed. Repeats become checklist items. A falling count is evidence for the Code & quality dimension.

Log only real findings. Skip praise (put it in `feedback.md`), questions that needed no change, and pure formatting a linter should catch (add the lint rule instead).

## Categories
Use one per entry. Add a new category only when none of these fits twice.

| Code | Category | Example |
|---|---|---|
| EDGE | Missed edge case or input | empty list, null, max size, duplicate request |
| ERR | Error handling | swallowed exception, wrong status, no retry limit |
| CONC | Concurrency or ordering | race, lost update, non-idempotent retry |
| TEST | Tests missing or weak | no failure-path test, test checks the mock |
| OPS | Operability | no metric, alarm, useful log, or runbook entry |
| ROLL | Rollout and compatibility | not backward compatible, no rollback, no flag |
| SEC | Security or data | missing authz, secret in log, unvalidated input |
| PERF | Performance | N+1 calls, unbounded load, no measurement |
| DES | Design | wrong layer, leaky abstraction, duplicated logic |
| NAME | Clarity | unclear name, misleading comment, hard to follow |
| CONV | Team convention | broke a written team rule (link it) |
| DESC | CR description | missing why, testing or risks |

## Entries
| Date | CR | Reviewer | Category | What they caught (short, in my words) | Could I have caught it? How | Rule added |
|---|---|---|---|---|---|---|

## Monthly tally
| Month | CRs sent | Comments logged | Per CR | Top 2 categories | Rules added |
|---|---|---|---|---|---|

## My checklist (grown from repeats)
Run before every CR, along with the team checklist.
- [ ] …
