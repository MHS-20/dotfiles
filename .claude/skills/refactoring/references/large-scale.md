# Large-scale refactors and migrations

A refactor at scale "affects a substantial surface area of your systems" and usually runs on a live system. Contents: 1. Should we? · 2. Measure the starting state · 3. Plan · 4. Buy-in and team · 5. Execute · 6. Rollout patterns · 7. Finish and make it stick · 8. Lessons from real migrations

## 1. Should we?

- **Default to nibbling.** Do big refactors a little at a time while adding features; "A big refactoring is a recipe for disaster" when it means stopping the world.
- **Go big only with a systemic problem, a concrete payoff and time to finish.** "The only thing worse than code in dire need of refactoring is code half-refactored." Can't finish → scope down.
- **Understand the code's history first** (requirement shift vs deadline debt; ask the authors).
- **Big refactors need team agreement.** "The whole team has to recognize that one of the big refactorings is 'in play' … or people end up pushing the same design in opposite directions."

## 2. Measure the starting state

- **Pick metrics that will move**, one per category: complexity (cyclomatic/NPath on constrained areas, LOC, function length), test coverage and quality, documentation evidence (postmortems naming the area, specs' limitation sections, repeated chat questions), version control (hotspots, co-changing files, many minor authors), reputation (short developer interviews/surveys).
- **Never rely on one metric**; complexity metrics don't move for necessary business logic. Performance refactors are easiest to measure (latency baseline).
- **Check tests before starting**; if coverage or quality is lacking, writing them is the first milestone.

## 3. Plan (a written doc others can review)

- **End state** with Start / Goal / Observed metrics; optionally ideal vs acceptable ("80 percent … gives you 99 percent of the benefit").
- **Shortest path**: brainstorm steps, keep only required ones. **Milestones** that are each attainable, valuable on their own, and a safe place to pause. **Repeatable steps** applied area by area so nobody lives in a half-migrated state for long.
- **Abstract first:** put the logic to change behind one interface so other developers never see two implementations.
- **Rollout and rollback per phase**, and an explicit **cleanup phase**.
- **Estimate generously** (rank milestones, anchor on the longest + its likely failure); Slack's "six-month" migration took over a year because the estimate came from easier migrations.
- **Share the plan** with every affected team (incl. data/analytics consumers of the tables you change) before starting; say how you'll touch their code.
- **Guard scope:** keep a list for "while we're at it" ideas; add scope only deliberately at planning time (Slack's canonical user IDs).

## 4. Buy-in and team (people depth → tech-lead-coach)

- **Make the business case with two or three startling facts** (bugs/incidents traced to the area, hours lost, how it speeds the next roadmap item), and present the counter-argument yourself. Answer "why now?" and "how many people?".
- **Staff with active contributors plus subject-matter experts**; bring in product engineers who know the queries/use cases from day one. Cleanup crews aren't sustainable; owning teams should migrate their own code with your docs, codemods and office hours, under committed objectives.

## 5. Execute

- **One source of truth** for docs, one project channel, a living copy of the plan annotated with findings, weekly status, milestone announcements.
- **Ask reviewers for a specific scope and deadline** ("interfaces, not implementations; merging Friday").
- **Track intermediate metrics weekly**; flat metrics for weeks means something is wrong.
- **Small commits** (not 300 call sites at once), granular tests, prototypes you're willing to throw away.
- **Bugs found:** reproduce in a failing test, give it to the owning team; port the bug unchanged unless they fix it first.
- **Track cleanup items as you create them**; tag transitional code (`TODO(project): remove after rollout`).
- **Momentum:** the last 10% took as long as the first 50% at Slack — recruit help before it stalls.

## 6. Rollout patterns

- **Branch by abstraction / dark–light:** old logic moved behind the original entry point; new logic beside it; **dark** = run both, compare, log diffs, return old; **light** = run both, compare, return new; then remove the old path. Run both concurrently, sample when costly, ramp slowly so diff logging doesn't overload downstream systems.
- **Data migrations:** new store/table → **migrate writes to double-write first, then backfill** (so backfilled data isn't stale) → consistency checker → dark reads → light reads (own org → free → paid → largest) → stop double-writing ("sunset": fix forward only) → drop old. Make the double-write fail if *either* write fails (silently ignored second writes drifted at Slack). Never truncate/rebuild a store a live read path depends on.
- **Ramp by risk tier with instant rollback** (flags/config); low-risk, few-dependency jobs first; soak each step.
- **Split cross-store JOINs** starting from the smallest set, with tests, behind an experiment, both timed.
- **Irreversible moves** (extract a service) → make them reversible for a while: flag, few flag checks.
- **Published APIs/many callers:** new interface, old delegates, migrate callers in small PRs (codemods for the easy ones), progressive lint against the old one, delete.

## 7. Finish and make it stick

- **Remove all scaffolding:** flags (owners + expiry dates; Slack's stale flags cost ~5% of request time), transitional abstractions, dead code, TODOs, duplicate tests, double writes.
- **Lock in the pattern:** progressive lint rules (new/changed code only) with an error message saying what to use instead; complexity thresholds as warnings; keep few blocking gates. Announcements alone don't reach everyone.
- **Educate:** README/FAQ written historically with dates; workshops only once stable; office hours; ergonomic interfaces vetted with real users.
- **Don't become the owner by `git blame`:** route questions to the code's real owners.
- **Retro and record** results against the starting metrics.

## 8. Lessons from real migrations (Slack case studies)

- No written, shared plan → surprised teams and a nearly broken data pipeline. Skipped tests → "more time recovering from the regressions … than … writing the tests". Prove value early with one strategic milestone (one hot query, 4.4 s → 3.5 s).
- Access patterns from query logs, not intuition, decided the sharding keys. Diffs: fix the biggest classes first (column mismatch took diffs from 10% to 0.01%); accept explained residuals (read-after-write races). Light mode exposed a years-old background job no dark comparison could.
