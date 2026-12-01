# Agent PR review

Use for any PR where an agent wrote a meaningful part of the diff — yours before you request review, or a teammate's. Process and comment etiquette → code-review. Rules → `references/reviewing-agent-output.md`, `references/verification-and-quality-gates.md`. Based on AINSE ch. 1, 5–8; BVC ch. 3–5, 8–10; AIAP ch. 8; GAISD ch. 1, 3–4, 8.

## Before reading the code

- [ ] Gates green: lint, strict types, tests, build, security/secret/dependency scans (no gate disabled to get there).
- [ ] Diff is one logical change and reviewable (split if not; flag > ~400–500 lines of real logic).
- [ ] The spec or ticket and its acceptance criteria are linked; you've read them first.
- [ ] Touches a protected path (auth, payments, migrations, infra, CI config)? → domain owner reviews; consider a second reviewer.

## Intent and scope

- [ ] Every acceptance criterion is met, and each maps to a test.
- [ ] Nothing the spec didn't ask for: extra features, unrelated refactors, new dependencies, unexpected files.
- [ ] Ambiguities: where did the agent choose an interpretation, and is it right (formats, time zones, units, print vs. return)?
- [ ] No required feature was removed or stubbed (check after debug loops); no placeholders or TODO-as-implementation.

## Correctness the agent tends to miss

- [ ] Edge cases: empty/null, zero/negative, boundaries, Unicode, large inputs.
- [ ] Failure paths: network/DB down, timeouts, 4xx/5xx, partial failure; errors not swallowed or leaked.
- [ ] Every API, method, import path and package exists in the versions you use.
- [ ] Contracts unchanged unless intended: response shapes, field names, signatures; renames updated all callers.
- [ ] Concurrency and state: idempotent consumers, transactions, migrations backward compatible (→ devops-sre, distributed-systems for depth).
- [ ] Data access: no N+1, needed indexes, no `SELECT *` on hot paths, no whole-file loads of large data.

## Security and data (depth → security-audit)

- [ ] No hardcoded secrets, string-built SQL, unescaped output, plain-text passwords, user enumeration, missing ownership checks.
- [ ] No insecure defaults (TLS off, allow-all CORS, weak hashing); errors don't leak internals.
- [ ] No new PII in logs, analytics or third-party calls.
- [ ] Large, unusually specific code checked for provenance/licensing.

## Tests

- [ ] Tests assert required behavior, not the implementation; they'd fail if the logic broke.
- [ ] Test diffs reviewed first: no weakened assertions, skipped tests or snapshot rewrites to go green.
- [ ] Critical logic has assertions you defined or checked yourself.

## Fit and maintainability (bar → code-quality)

- [ ] Follows the settled pattern and layers; no new dependency direction or duplicated logic.
- [ ] No leftovers: dead code, debug logs, abandoned approaches, unused deps.
- [ ] Not over-engineered; reads like the rest of the codebase; comments explain intent, not the obvious.
- [ ] Docs, spec and config updated in the same PR.

## Ownership

- [ ] The author can explain every change and the reasoning; "the AI did it" is not an answer.
- [ ] Anything uncertain is flagged in the PR description ("please check the error-handling logic").
