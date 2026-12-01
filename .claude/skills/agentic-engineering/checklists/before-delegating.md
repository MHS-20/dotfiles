# Before delegating a task to an agent

Run this before handing a non-trivial task to an agent (interactive, subagent or background). Rules → `references/working-with-agents.md`, `references/spec-driven-development.md`, `references/task-sizing-and-planning.md`. Based on AINSE ch. 1–6; BVC ch. 1–3, 10; AIAP ch. 3, 8; Anthropic best-practices.

## Should an agent do this?

- [ ] Mode decided: throwaway prototype or production.
- [ ] Not a task where explaining costs more than doing (tiny, corner-case-heavy) or a novel/subtle core you should write yourself.
- [ ] Risk level known (reversible? touches auth, payments, data, migrations, infra?) → review depth and checkpoints set accordingly.

## Is it specified?

- [ ] Intent stated as outcomes; constraints written (libraries, layers, compatibility, performance, security).
- [ ] Done = something that passes or fails (test, build, linter, diff, screenshot); acceptance criteria testable.
- [ ] Out of scope listed.
- [ ] Spec needed? (>30 min of agent work, public interface, shared infra, non-obvious constraints) → spec written or interviewed into SPEC.md.
- [ ] Still exploring (can't write criteria)? → spike first, then spec.

## Is it sized?

- [ ] One logical change, one session, one reviewable diff; done check has no "and … and".
- [ ] Ordered by dependencies; independent pieces marked.
- [ ] Interfaces between parts explicit.

## Context and safety

- [ ] Relevant files, schema slice, error, sample input/output, current docs referenced.
- [ ] CLAUDE.md has the test command and the non-obvious rules; nothing contradicting.
- [ ] Stop conditions stated (ask before choosing architecture, after 3 failed fixes, on spec/behavior conflict, before data changes).
- [ ] Permissions fit the task: least-privilege tokens, side effects need approval, sandbox for broad autonomy, no prod credentials or real customer data.
- [ ] Clean starting point: committed, fresh session or worktree.

## Unattended / background only

- [ ] Output is a proposal (PR), not a merge or deploy; main protected.
- [ ] Turn or spend cap; logs; environment matches a developer's (tests runnable).
- [ ] You'll have time to review what comes back.
