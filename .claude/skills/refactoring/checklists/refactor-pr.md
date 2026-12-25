# Refactor PR (author before requesting review; reviewer while reviewing)

- [ ] Structure only: no behavior change, or behavior changes are in separate commits/PRs clearly labeled.
- [ ] Description says "no intended behavior change", names the refactoring(s) and the change they enable, and links the plan if part of a larger effort.
- [ ] Small enough to verify equivalence line by line; mechanical bulk (codemod) separated from hand edits.
- [ ] Tests unchanged except where an interface changed; all pass; new characterization tests included.
- [ ] Known traps checked: overrides/shadowing, side effects in extracted/consolidated conditions, short-circuit loss, type conversions, statement order, lock scope after splits, extra queries/round trips.
- [ ] Published interfaces kept with delegation + deprecation; history preserved (`git mv`).
- [ ] Owners of touched code tagged.
- [ ] Scaffolding listed for removal (flags, old paths, TODOs); bugs found are tickets, not fixes in this PR.
- [ ] Reviewer: verified equivalence rather than style; for risky steps, asked for or ran the tests that cover them.
