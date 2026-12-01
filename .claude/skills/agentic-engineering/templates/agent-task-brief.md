# Agent task brief (spec for an agent) and prompts

Use for any task worth more than ~30 minutes of agent work, a public-interface change, shared infrastructure, or non-obvious constraints. For trivial tasks, the first three headings in one paragraph are enough. One folder per change: `specs/NNN-short-name/spec.md` (+ plan.md, tasks.md). Sources: AINSE ch. 5–6, 9; Anthropic best-practices; ESE ch. 13; CC2 ch. 17; BVC ch. 2.

## spec.md

```markdown
# SPEC: <name>        Ticket: <ID>

## Goal
<What must be true when done, and why. Outcomes, not steps.>

## Context
- <Existing components this builds on; the non-obvious why behind current design.>
- Observed behaviors / assumed contracts (brownfield): <callers that depend on X>

## Constraints
- <Libraries/layers to use; things that must not change (API shape, schema); performance; security; compatibility.>

## Definitions (when terms are ambiguous)
- <Word, sentence, active user, ...>

## Acceptance criteria (each independently testable)
- [ ] <behavior> — verified by <test>
- [ ] Failure: if <step> fails, <system does> (test with forced failure)
- [ ] Concurrency: <two actors at once> → <result>
- [ ] Observability: <metric/log> stays within <bound>
- [ ] Rollback: <flag off / revert> restores <old path> within <time>
(Use the last four for anything touching money, data, security or external integrations.)

## Scenarios (Given / When / Then)
- Given <state> When <action> Then <result>

## Out of scope
- <Things the agent must not do or touch>

## Stop and ask if
- Two valid approaches and unclear which fits; a test fails after 3 attempts; existing behavior contradicts this spec; any data deletion/migration outside tests.
```

## Prompts

**Interview (Specify):**
> I want to build <1–3 sentences>. Before writing anything, ask me as many questions as you need to write a complete spec.md: goal, context, constraints, acceptance criteria, and non-goals. Cover trade-offs, edge cases, failure modes, and concurrency where relevant. Do not write the spec until I tell you to.

Then start a **fresh session** to plan and build from spec.md.

**Plan:**
> Read spec.md carefully. Explore the codebase to understand how it handles <concern>. Write plan.md with: approach, the trade-offs you considered, files to change, and sequencing. Do not write any implementation code. Return only the plan for review.

**Tasks:**
> Read plan.md and write tasks.md. Each task: a specific named change; a "Done when:" check verifiable without reading the plan (ideally a passing test); ordered so no task depends on a later one; mark tasks that can run in parallel.

**Execute (all tasks):**
> Read spec.md, plan.md and tasks.md. Implement every task in order. For each: implement, verify the done check, run `make check`, mark it [x]. Do not modify spec.md or plan.md. Keep implementation_notes.md (surprises, decisions outside the plan, assumptions). If you hit a blocker you cannot resolve, stop and report what you tried.

**Execute (one task per session):**
> Read spec.md and plan.md for context. Implement the next unchecked task in tasks.md, verify its done check, and mark it complete. Do not modify spec.md or plan.md.

**Adversarial review (fresh session, ideally another model):**
> You are a strict reviewer. Read spec.md and the diff. Find what is wrong with this change: assume it has bugs; hunt for missed edge cases, failure paths, security issues, and anything the spec didn't ask for. List findings with file:line and severity. If the change is solid, say so and stop; do not invent problems.

**Reverse-engineer a brownfield module:**
> Read <files of the feature>. Describe what this module appears to be designed to do: its responsibility, the constraints it enforces, the error conditions it handles, and any behavior that seems intentional for unstated reasons. Do not suggest improvements.
