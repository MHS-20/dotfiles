# Task sizing and planning

How big a task for one agent run should be, how to break work down and order it, how to review a plan, how to checkpoint with commits, and how to close the loop after merge. Spec content → `spec-driven-development.md`. Parallel execution → `orchestration-and-subagents.md`.

Format: **Rule** → *Why* →. Quotes are verbatim.

Contents: 1. Size for one session and one review · 2. Decomposing · 3. Planning and plan review · 4. Executing a task list · 5. Checkpoints and commits · 6. Learn after merge · 7. Disagreements and Apply lines

## 1. Size for one session and one review

- **One task = one session, one logical change, one reviewable diff.** Agents "love a giant PR" ("a 2,000-line change that also refactors three unrelated files"), and nobody reviews 2,000 lines properly. "Five small reviewable PRs beat one monster PR every single time."
- **Split a task when its done check needs "and" more than once, or it touches more than two or three files across separate layers** (the *megatask*).
- **Iteration count is a size signal:** a well-specified task "typically completes in 5 to 15 iterations, while a vague task can run to 50 or more".
- **Agents are strongest on well-specified, single-file, well-trodden tasks** and weaken as repo scope grows; on a large codebase "you really need to isolate it on a specific part of the code and let it work there".
- **Ask for one verifiable piece at a time:** "a simple input, does one single job and provides an output I can verify", then extend step by step; when an intermediate result is wrong, describe it and re-run.
- **Short interactive sessions when someone is waiting; long runs only for background work** (overnight refactors, migrations).

## 2. Decomposing

- **Break the work down yourself, or have the agent list steps and then do each step separately:** "List the steps to implement a basic compiler..." → "Now implement step 1: tokenization." Tools "will not whip up an advanced application from a simple prompt".
- **Order by the real dependency graph and state it explicitly:** migration → API → service → UI → integration tests; "Don't rely on the agent to infer ordering from context at execution time–state it explicitly."
- **Give every task a done check that can be verified without reading the plan,** ideally a passing test; "implement the backend" and "Looks good" don't count. Without one the agent stops too early or keeps adding complexity.
- **Mark independent tasks** so they can run in parallel worktrees (`orchestration-and-subagents.md` §3).
- **Keep interfaces explicit between separately generated parts** (prop shapes, JSON envelopes, date formats); separately generated components pass their unit tests and break at integration (US `12/25/2024` vs. EU `25/12/2024`).
- **Delegate well-defined, measurable work to background agents** (coverage to 80% in a module, dependency updates, bulk refactors); keep architecture, ambiguous requirements and novel algorithms human-led.

## 3. Planning and plan review

- **Plan before executing anything non-trivial and keep the plan out of the code step:** "Do not write any implementation code. Return only the plan for review." "When an agent writes code as part of planning, the planning phase becomes implicit and unreviewed."
- **Review the plan in ~10 minutes for four things:** fit with the existing architecture (no foreign pattern), trade-offs that are real "not rationalizations for the first thing the agent thought of", sequencing driven by dependencies, anything missing (an API, a migration, a test category, a docs update). Reject plans that name files that don't exist. Checklist → `checklists/plan-review.md`.
- **A plan review that exposes a spec gap is a good outcome:** fix the spec before continuing.
- **For shared or critical modules, read the plan with a second engineer** (15 minutes).
- **For background agents the plan review is "your primary quality gate"** (e.g., a Next.js upgrade plan missing webpack config changes).
- **Persist plans for anything bigger than ~15 minutes** (plan.md), so they survive the session and can be reviewed and shared.

## 4. Executing a task list

- **Choose one-pass vs. per-task sessions.** One pass (with subagents for independent tasks) when tasks are tightly coupled; one fresh session per task when the diff would be too big to review or context rot is a risk ("per-task commits, clean rollback boundaries... review-sized diffs that a human will actually read"). Heuristic: if a new engineer could pick up the next task from spec, plan and tasks alone, either works.
- **The agent marks `[x]` only when the done check passes** and must not edit spec.md or plan.md; "If you hit a blocker you cannot resolve, stop and report what you tried." Prompts → `templates/agent-task-brief.md`.
- **Have it keep `implementation_notes.md`** (surprises, decisions outside the plan, assumptions): 2 minutes of reading instead of "30 minutes of diff archaeology".
- **Constrain a flailing agent instead of letting it keep debugging:** on a dependency rabbit hole, tell it to drop the library or simplify (an hour lost three times on one small app).

## 5. Checkpoints and commits

- **Commit before letting the agent write, and commit each accepted chunk;** "Commits act as the safety net to catch AI missteps". Expect to "go back to previous versions and keep asking the same thing a few times".
- **Isolate unrelated AI changes in separate commits** (performance fix vs. UI copy).
- **Track knowingly accepted shortcuts as TODO debt** ("TODO: The solution works but is O(n2); if data grows, optimize this") and list prototype shortcuts to fix "if we move forward".
- **Fight scope creep:** write the goal as a North Star and stub what isn't core.

## 6. Learn after merge (10 minutes)

Answer five questions:
1. Did the spec miss requirements? → update the spec (same PR if possible).
2. Did the plan miss trade-offs? → note why the approach changed.
3. Were done checks too loose (passed without real completion) or too strict ("just bureaucracy")? → adjust the template.
4. What did you have to remind the agent of repeatedly? → promote to a rule, skill or check (`context-engineering.md` §3–5).
5. What should be specified next? → "Follow-on work" note.

"The same model that produced confused, generic code on day one produces precise, context-aware code three months in" because the harness improved, not the model.

## 7. Disagreements and Apply lines

| Debate | Apply |
|---|---|
| One pass with subagents vs. one task per session (AINSE ch. 6; BVC ch. 3 "new AI sessions for distinct tasks") | Per-task sessions for critical code and big diffs; one pass for small, coupled task lists you'll review as one PR. |
| Sunk cost: finish an 80% agent PR or discard it | Discard if the task was low-value or the agent's approach is wrong; finish it if the remaining 20% is clear and smaller than starting over. |
| Iterate conversationally vs. cram everything into one prompt | Spec the essentials up front; iterate in small, specific steps; reset when the agent misunderstood the premise. |
