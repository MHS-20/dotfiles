# Before merging tests (author before requesting review; reviewer while reviewing)

**Coverage of the change**
- [ ] Every new or changed behavior has a test, including error paths and their messages; a bug fix includes the test that reproduces the bug. [GCBC ch. 11; PP Tip 94; SEG ch. 11; CCC ch. 20]
- [ ] Partitions and boundaries are covered (on/off points, empty/one/many, null at trust boundaries); every uncovered branch in the diff is a conscious decision. [EST ch. 2–3; CCo ch. 22]
- [ ] Mental mutation passes: deleting a line, flipping a condition, swapping an operator or changing a constant in the new code would fail a test. [GCBC ch. 11; EST ch. 3]
- [ ] No test exists only to raise coverage; trivial getters/constructors aren't tested. [UT ch. 4; EST ch. 10]

**Each test**
- [ ] Tests one behavior through the public API; one act; name states behavior and outcome. [UT ch. 3; SEG ch. 12]
- [ ] Watched failing once (or failure verified by breaking the code). [Fowler ch. 4; EST ch. 10]
- [ ] Expected values are hardcoded and independently derived, not computed with production logic or production constants. [UT ch. 9, 11; SEG ch. 12]
- [ ] Specific assertions with readable failure messages; floats with tolerance; exceptions by type and message. [CCC ch. 20; SEG ch. 12; ODSG ch. 3]
- [ ] No logic (if/loops) in the test body; values the assertion depends on are visible in the test. [SEG ch. 12; GCBC ch. 11]
- [ ] No private members, test-only getters or "visible for testing" in production code. [UT ch. 11; CCC ch. 20]

**Doubles**
- [ ] Real objects for values, entities and fast deterministic collaborators. [SEG ch. 13; EST ch. 6]
- [ ] No verification of query calls; mocks/spies only for outgoing commands that leave the system, at the last owned adapter, with call counts checked. [UT ch. 5, 9; ODSG ch. 6–7]
- [ ] No mocks of types you don't own; the adapter around them has an integration test. [UT ch. 9; EST ch. 6]

**Determinism and speed**
- [ ] No sleeps, real clock, real randomness, shared mutable fixtures, test-order dependence, or real external services. [SEG ch. 11; CCC ch. 20; LTDD ch. 12]
- [ ] Unit tests run in milliseconds; DB tests use the production DB engine, clean up at start, run in their own suite. [WELC ch. 2; UT ch. 10]
- [ ] The suite passes in random order and repeatedly. [LTDD ch. 12; EST ch. 10]

**Out of scope here:** production readiness (canaries, load, chaos) → devops-sre `checklists/production-readiness.md` / performance.
