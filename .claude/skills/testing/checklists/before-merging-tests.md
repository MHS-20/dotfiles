# Before merging tests (author before requesting review; reviewer while reviewing)

**Coverage of the change**
- [ ] Every new or changed behavior has a test, including error paths and their messages; a bug fix includes the test that reproduces the bug.
- [ ] Partitions and boundaries are covered (on/off points, empty/one/many, null at trust boundaries); every uncovered branch in the diff is a conscious decision.
- [ ] Mental mutation passes: deleting a line, flipping a condition, swapping an operator or changing a constant in the new code would fail a test.
- [ ] No test exists only to raise coverage; trivial getters/constructors aren't tested.

**Each test**
- [ ] Tests one behavior through the public API; one act; name states behavior and outcome.
- [ ] Watched failing once (or failure verified by breaking the code).
- [ ] Expected values are hardcoded and independently derived, not computed with production logic or production constants.
- [ ] Specific assertions with readable failure messages; floats with tolerance; exceptions by type and message.
- [ ] No logic (if/loops) in the test body; values the assertion depends on are visible in the test.
- [ ] No private members, test-only getters or "visible for testing" in production code.

**Doubles**
- [ ] Real objects for values, entities and fast deterministic collaborators.
- [ ] No verification of query calls; mocks/spies only for outgoing commands that leave the system, at the last owned adapter, with call counts checked.
- [ ] No mocks of types you don't own; the adapter around them has an integration test.

**Determinism and speed**
- [ ] No sleeps, real clock, real randomness, shared mutable fixtures, test-order dependence, or real external services.
- [ ] Unit tests run in milliseconds; DB tests use the production DB engine, clean up at start, run in their own suite.
- [ ] The suite passes in random order and repeatedly.

**Out of scope here:** production readiness (canaries, load, chaos) → devops-sre `checklists/production-readiness.md` / performance.
