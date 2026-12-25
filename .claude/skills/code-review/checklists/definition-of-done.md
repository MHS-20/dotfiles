# Definition of done

A change is done when it can go to production and someone can operate it. Code that works is only part of that. The **author** goes through this list before asking for review, and each item is answered in the PR description. The **reviewer** checks that the answers are true. An item that does not apply gets one line saying why ("N/A: pure refactor, no behavior change"), not silence.

A missing item is a `needs change:` finding. An item marked done when the diff shows otherwise is a `needs rework:` finding.

## Correctness
- [ ] **Tests in the same change.** Happy path, the edge cases (empty, null, zero, max, duplicate, concurrent), and the failure paths. A bug fix comes with a test that fails without the fix.
- [ ] **Tests ran and passed**, locally and in CI. The PR says which suites ran.
- [ ] **Walked through by hand** with at least one realistic input. For a UI or API change, the PR links a screenshot or a request and its response.

## Operability
- [ ] **Metrics for the new or changed path**: count, errors and latency. They use names the team's dashboards can find.
- [ ] **Alarms**, or a stated reason why the existing ones already cover this path. Every alarm links a runbook entry (new or updated).
- [ ] **Logs at the failure points**, with enough context to debug: request or entity id, the operation, the cause. No secrets or personal data in them.
- [ ] **Calls across a network have a timeout**. Retries have backoff with jitter, a retry limit, and apply only to idempotent operations.

## Safe rollout
- [ ] **Backward compatible** with what is running now: APIs, message and event formats, schemas, config. Old and new versions must work side by side for the whole deploy.
- [ ] **Rollback plan.** Reverting the deploy is safe, or the PR explains why not and what to do instead. A data migration states whether it can be undone.
- [ ] **Gated when risky**: behind a feature flag, or deployed gradually (one-box or canary first). The PR says how to turn it off.
- [ ] **Blast radius stated**: who is affected if this is wrong, and how anyone would notice.

## Security and data
- [ ] **Untrusted input is validated**, and authorization is checked on every new entry point.
- [ ] **No secrets in code, config or logs.** Dependencies added are justified, pinned, and free of known CVEs.
- [ ] **Personal or customer data** is handled under the team's rules: minimized, access-controlled, retention known.

## Communication
- [ ] **The PR description** says what changed, why, how it was tested, and the risks (`templates/pr-description.md`).
- [ ] **Docs, runbooks and changelog** are updated when behavior or operations changed.
- [ ] **Follow-ups are tickets**, linked from the PR, not TODO comments with no owner.

## Scaling the list
- **Pure refactor, test-only change, or docs**: Correctness and Communication only. Operability and Safe rollout are N/A, as long as behavior does not change.
- **Throwaway or experimental code that cannot reach production**: Correctness only.
- **A team checklist exists** (CR template, ORR, launch checklist): it wins where it is stricter. Add whatever it has that this list lacks.
