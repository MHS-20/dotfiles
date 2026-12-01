# CLAUDE.md template (project memory file)

Keep it under ~200 lines. Only write what the agent can't find by reading the repo; test each line with *could it find this by reading the code?* Rules that must never break go in deny rules, hooks or CI, not here. Personal preferences go in a gitignored local file; area-specific rules in path-scoped rule files; procedures in skills. Review changes to this file like code; prune stale lines. Sources: Anthropic best-practices, memory; AINSE ch. 1, 3, 6, 7; ESE ch. 13; AIAP ch. 8.

```markdown
# <Project name>

## Commands
- Check everything (run before every commit): `make check`   # lint + types + tests + build
- Single test: `<cmd> path/to/test -k name`
- Run locally: `<cmd>`

## Non-obvious rules (rule — reason — do instead)
- All HTTP from the frontend goes through `src/api/client.ts` — it handles token refresh, retry-on-401 and tracing — add a typed method there; never call `fetch()` in components.
- Money is integer cents with the `Money` type — floats cause off-by-a-penny invoices — never use `number` for amounts.
- DB access only through the repository layer — it enforces tenant scoping; a raw query can read across tenants — put unavoidable raw SQL in `src/db/queries.ts` with a tenant filter and a test.
- Use date-fns, not moment — moment is deprecated and adds 70 KB.
- Validation happens at the service layer, not in controllers.

## Pinned versions and internal contracts
- <framework> <version>; <library> <version> (APIs changed after <version>).
- `OrderService.place()` returns `Result<Order, PlaceError>`; callers never catch exceptions from it.

## Off-limits / sensitive
- Don't edit `generated/`, `vendor/`, `migrations/` already applied.
- `services/payments/**`, `**/auth/**`, infra and CI config: propose a plan and stop for review before editing.

## Stop and ask
- Two valid approaches and unclear which fits the architecture.
- A test still fails after three fix attempts.
- Existing behavior contradicts the spec or task.
- Before deleting data, running a migration, or anything outside the repo.
- If requirements are ambiguous, ask rather than guess.

## Done means
- `make check` green; new behavior has tests that would fail without the change; no unrelated changes in the diff; docs/spec updated in the same change.
```

Notes:
- Don't describe the file layout or architecture the agent can read; do record *why* decisions were made when the code can't show it (e.g., two auth paths kept separate for compliance).
- Add a line when the agent makes the same mistake twice; turn security mistakes into both a rule here and a lint rule.
- No ALL CAPS or "IMPORTANT": emphasis makes the agent over-apply the rule.
