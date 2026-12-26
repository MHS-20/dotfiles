# Decision log: <team or project>

*One row per decision, two minutes each. Large or long-lived choices also get an ADR (design-decisions).*

| # | Date | Decision (one sentence) | Why | Decider | Asked | Rejected, and why | Objection, and trigger to reopen | Look again |
|---|---|---|---|---|---|---|---|---|
| 1 | | | | | | | | |

**Example:** 1 · 12 May · Keep one database for orders and invoices · two weeks saved, no team split planned · Lena · team, Ravi (billing) · separate stores: extra sync work now · Ravi: reporting load; reopen if p99 of order writes exceeds 200 ms for a week · 1 Nov

## Who decides here
| Kind of decision | Decides | Asked before | Told after |
|---|---|---|---|
| Inside one component | Its owner | Reviewer | Team |
| Shared library or interface | | | |
| New language, framework, store | | | |
| Scope and dates | | | |

**If we don't agree by <time box>:** <name> decides and writes down the open objection.
