# Plan review (agent-generated plan)

Ten minutes before any code. Rules → `references/task-sizing-and-planning.md` §3. Based on AINSE ch. 2, 5, 6; BVC ch. 10.

- [ ] It solves the problem in the spec, not a nearby one; every acceptance criterion has a place in the plan.
- [ ] Fits the existing architecture: uses the settled patterns and libraries; no foreign layer or new dependency direction.
- [ ] Files named actually exist; patterns cited match the codebase.
- [ ] Trade-offs are real alternatives, not rationalizations for the first idea.
- [ ] Sequencing follows real dependencies (migration before code that uses it; expand before contract).
- [ ] Nothing missing: an API, a migration, a config change, docs, a test category, observability, rollback.
- [ ] Callers and implicit contracts of changed functions identified (brownfield).
- [ ] Risky steps (data, auth, external effects) have a stop-and-ask or a human checkpoint.
- [ ] Spec gaps found? → fix the spec first, then re-plan.
- [ ] Shared or critical module? → a second engineer reads the plan.
