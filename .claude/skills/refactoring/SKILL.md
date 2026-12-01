---
name: refactoring
description: "Change the structure of existing code without changing its behavior, safely and in small verified steps. Covers deciding whether and when to refactor (tidy first, after, later, never), naming code smells and choosing the matching refactoring, the safe step loop (tests, tiny steps, revert, separate structure from behavior commits/PRs), the refactoring catalog with its mechanics and pitfalls, getting untested legacy code under test (seams, characterization tests, sprout/wrap, dependency-breaking techniques), and large refactors and migrations (planning, metrics, dual-write/dark-light rollout, cleanup, making it stick). Use when asked to refactor, clean up, restructure, tidy, simplify, extract, move, rename across a codebase, remove duplication, split a big class or method, deal with legacy or untested code, migrate call sites or a schema, or plan a multi-week refactor. Not for everyday code-quality rules on new code (code-quality), object design choices (object-design), test design depth (testing), or performance tuning (performance)."
---

# Refactoring

The standard in one sentence: **change structure or behavior, never both in one step; take steps small enough that a failing test points at the last edit, and revert instead of debugging; refactor only to make the next real change easier.** [Fowler ch. 1–2, 15; TF ch. 16, 21; WELC ch. 23]

Refactoring = a behavior-preserving change to internal structure. A performance optimization, a bug fix, a rewrite or a weeks-long feature freeze is *not* a refactoring; call it what it is. [Fowler ch. 2; TF Part I; WELC ch. 1]

## When this applies

- A change is hard because the code is messy: tidy first (or after) as part of the task.
- Explicit refactor/cleanup requests, removing duplication, splitting big classes/methods.
- Untested legacy code that must change (seams, characterization tests, sprout/wrap).
- Migrations: many call sites, an API or schema replacement, multi-week or multi-team refactors.

Not for: rules for writing new code (**code-quality**), deciding the target object design — roles, SOLID, patterns (**object-design**; this skill gets you there safely), test design (**testing**), speed work (**performance**).

## Core rules

1. **Have a safety net before you start.** Fast, self-checking tests around the code you'll touch; if they don't exist, write characterization tests that pin current behavior (bugs included). No tests and none possible yet → only the conservative, signature-preserving dependency-breaking moves, ideally with a pair. [Fowler ch. 1, 4; WELC ch. 2, 13, 23; RaS ch. 1, 3]
2. **Wear one hat at a time.** While refactoring, add no behavior and change no tests except for interface changes; when you spot a bug, write it down, don't fix it mid-refactor. [Fowler ch. 2, 15; WELC ch. 8; CCo ch. 24]
3. **Take tiny steps; test after each; commit at green.** If a test fails and the cause isn't obvious, revert to the last green state and redo in smaller steps; never debug forward. [Fowler ch. 1, 5, 15; TF ch. 7, 17; CC2 ch. 9; CCo ch. 24]
4. **Separate structure from behavior in history.** Tidyings/refactorings go in their own commits or PRs, before (usually) or after the behavior change, each small enough to review fast. [TF ch. 16, 18, 20; CCC ch. 13; RaS ch. 8]
5. **Refactor for the next change, not for beauty.** Tidy first when it makes the change cheaper or you need to understand the code; tidy after when you'll be back soon; put big cleanups on a list for later; never refactor code that won't change. [TF ch. 21, 27; Fowler ch. 2, 12; CCo ch. 24; RaS ch. 1]
6. **Name the smell and its cost, then pick the refactoring.** No smell is a rule violation by itself; act only when you can say what it makes harder in this change. [Fowler ch. 3; RG Code Smells; CCC ch. 11, 17]
7. **Know each refactoring's preconditions.** Overrides in the hierarchy, side effects in extracted expressions, reflection, shadowed fields, short-circuit evaluation and type conversions are where "safe" refactorings change behavior. [Fowler ch. 5–11; WELC ch. 5, 13, 20, 22; RG Extract Variable]
8. **Trust tools only as far as you've checked them.** Automated refactorings are safe only for what the tool verifies; the manual edits between them are the risky part. [WELC ch. 5, 10, 22; Fowler ch. 14]
9. **Don't change published interfaces in place.** Add the new one, make the old one delegate (never copy), deprecate, migrate callers, then delete. [Fowler ch. 2, 10; TF ch. 4]
10. **Legacy code: change via seams, not surgery.** Identify change points → find test points → break dependencies → write tests → change and refactor. Prefer object seams; accept temporary scars, remove them once covered. [WELC ch. 2, 4, 25]
11. **When you can't test the old code, add new code beside it.** Sprout or wrap a method/class, TDD it, and call it from the old code; leave a note that the old code is still untested. [WELC ch. 6; TF ch. 12]
12. **Prefer many small refactors to a stop-the-world one.** Big refactors are nibbled over weeks alongside feature work, agreed by the team, with milestones that are each worth shipping and safe to pause at. [Fowler ch. 12, 15; WELC ch. 20; TF ch. 19; RaS ch. 4]
13. **Roll out structural migrations reversibly.** Old behavior behind an abstraction, new path dark (compare and log diffs) before light, ramped by risk tier with instant rollback; writes migrated before backfill. [RaS ch. 4, 10, 11; TF ch. 28]
14. **A refactor isn't done until the scaffolding is gone.** Flags, dual paths, transitional abstractions, TODOs, duplicate tests, dead code — then lock the new pattern in with lint rules for new code. [RaS ch. 4, 9; TF ch. 2; WELC ch. 16]
15. **Stop when you're no longer sure.** If you can't show the next step preserves behavior, ship what's already better and drop the rest. [Fowler ch. 15; TF ch. 17]

Where the books disagree (tidy first vs after, review for tidying PRs, method length, rewrite vs refactor, performance as refactoring, breaking encapsulation for tests, telling your manager), the reference files state both sides and an **Apply** line.

## Workflow

1. **Decide** (`checklists/before-refactor.md`): what change is this for? Tidy first, after, later or never? Is the code under test? Who owns it? [TF ch. 21; RaS ch. 1]
2. **Secure behavior**: run existing tests; add characterization tests at the closest interception point; for legacy code use `references/legacy-code-seams.md`.
3. **Name the smell and target** (`references/smells-catalog.md`), pick refactorings (`references/refactoring-catalog.md` or `references/tidyings.md`), and write the step list; keep a parking-lot list for everything else you notice. [CCo ch. 24; Fowler ch. 15]
4. **Execute the loop** (`references/safe-process.md`): one step → compile/test → commit; revert on surprise.
5. **Make the behavior change** in its own commit/PR.
6. **Clean up and hand off** (`checklists/refactor-pr.md`): remove scaffolding, describe the PR as structure-only, list deferred items.
7. Large or multi-team? Plan with `references/large-scale.md` first.

## Special cases

| Situation | Do | Source |
|---|---|---|
| Concurrent or distributed code | Catalog assumes single-process: re-check atomicity, lock scope and round trips after Extract Class, Separate Query from Modifier, fewer parameters | Fowler Preface, ch. 5, 7, 10 |
| Code doesn't work mostly correctly | Fix or rewrite (component by component), don't refactor | Fowler ch. 2; CCo ch. 24 |
| Very close to a deadline | Defer; record it as debt with an owner | Fowler ch. 2 |
| Other team's code | Ask the owners first, tag them as reviewers; no drive-by refactors | RaS ch. 1, 7, 9 |
| Bug found while refactoring | Note it; port it unchanged; write a failing test and let the owner decide; fix in a separate change | Fowler ch. 15; RaS ch. 8; WELC ch. 13 |
| Database/schema involved | Separate layer, accessors that fake the move, migrate data deliberately | Fowler ch. 2; RaS ch. 10–11 |

## References (load on demand)

| Topic | File |
|---|---|
| Whether/when/how much: tidy first/after/later/never, safe loop, commits/PRs, tools, reviews, stopping, disagreements | `references/safe-process.md` |
| All smells: sign → cost → refactoring → when to ignore | `references/smells-catalog.md` |
| Refactorings by group: when, when not, risky steps | `references/refactoring-catalog.md` |
| Beck's tidyings (small moves anyone can do without tools) | `references/tidyings.md` |
| Untested legacy code: seams, characterization tests, sprout/wrap, dependency-breaking techniques, big classes, monster methods | `references/legacy-code-seams.md` |
| Large-scale refactors and migrations: plan, metrics, buy-in, rollout, cleanup, sticking | `references/large-scale.md` |
| Checklists | `checklists/before-refactor.md`, `checklists/refactor-pr.md` |
| Worked examples | `examples/worked-examples.md` |

## Related skills

- **code-quality**: the target state for each line; its "make it work, then make it right" points here for the loop.
- **object-design**: what structure to refactor *toward* (when polymorphism, delegation, value objects); this skill owns the moves.
- **code-review**: its §10 smells table is the reviewer's short form of `smells-catalog.md`; review refactor PRs with `checklists/refactor-pr.md`.
- **testing**: characterization-test design depth (`references/testing-legacy-code.md`), fakes vs mocks, test smells.
- **performance**: measuring and optimizing; refactoring only enables it — keep them in separate commits (`references/when-not-to-optimize.md` §6, `checklists/performance-change.md`).

Sources and chapter mapping: `sources.md`. Change history: `CHANGELOG.md`.
