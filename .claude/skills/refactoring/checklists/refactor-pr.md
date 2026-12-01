# Refactor PR (author before requesting review; reviewer while reviewing)

- [ ] Structure only: no behavior change, or behavior changes are in separate commits/PRs clearly labeled. [TF ch. 16; CCC ch. 13]
- [ ] Description says "no intended behavior change", names the refactoring(s) and the change they enable, and links the plan if part of a larger effort. [RaS ch. 8]
- [ ] Small enough to verify equivalence line by line; mechanical bulk (codemod) separated from hand edits. [TF ch. 18; RaS ch. 8]
- [ ] Tests unchanged except where an interface changed; all pass; new characterization tests included. [Fowler ch. 2; WELC ch. 13]
- [ ] Known traps checked: overrides/shadowing, side effects in extracted/consolidated conditions, short-circuit loss, type conversions, statement order, lock scope after splits, extra queries/round trips. [Fowler ch. 6–10; WELC ch. 13, 20, 22; RG Extract Variable]
- [ ] Published interfaces kept with delegation + deprecation; history preserved (`git mv`). [Fowler ch. 2; RaS ch. 8]
- [ ] Owners of touched code tagged. [RaS ch. 7]
- [ ] Scaffolding listed for removal (flags, old paths, TODOs); bugs found are tickets, not fixes in this PR. [RaS ch. 4, 8]
- [ ] Reviewer: verified equivalence rather than style; for risky steps, asked for or ran the tests that cover them. [CCo ch. 24]
