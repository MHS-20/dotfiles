# Common mistakes

Review catalogue: mistake → what breaks → fix → where the rule lives. Use it to audit a workflow, a CLAUDE.md, a task brief or an agent PR.

| # | Mistake | What breaks | Fix | Reference |
|---|---|---|---|---|
| 1 | Prompting before writing intent, constraints and done | Rate limiter keyed on IP; NAT users blocked, fraudster bypasses (AINSE ch. 1) | 10 minutes of notes first; pass/fail target | working-with-agents §3 |
| 2 | Vibe-coding production code | Code nobody can explain; missing tests; wrong security assumptions | Name the mode; check the three vibe conditions | failure-modes §1 |
| 3 | Delegating novel, subtle or tiny-but-tricky work | Long correction loops; wrong core logic | Write the core yourself; agent for boilerplate and review | working-with-agents §1 |
| 4 | Spec-less ticket handed to the agent ("Fix the login bug") | Agent fixes an imagined bug | Interview → spec → fresh session | spec-driven-development §1, §4 |
| 5 | Specs with "works correctly" criteria | No exit condition; "make it a bit better" loop | Independently testable criteria; failure/concurrency/observability/rollback for risky work | spec-driven-development §3 |
| 6 | Plan written and executed in one go | Implicit, unreviewed decisions; 200 lines on a wrong cursor field | Plan only, review, then execute | task-sizing-and-planning §3 |
| 7 | Megatask / 2,000-line agent PR | Nobody reviews it; vague done check | One logical change per task and PR; split on "and" | task-sizing-and-planning §1 |
| 8 | Rephrasing instead of diagnosing a bad result | Random walk | Find the missing case, constraint or context; fix the spec | working-with-agents §6 |
| 9 | Letting a flailing agent keep going | Hours lost on dependency rabbit holes | Interrupt after three same-cause failures; drop the library; `/clear` after two corrections | failure-modes §4 |
| 10 | Bloated, flat CLAUDE.md | Rules ignored (5 rules → 77% all followed, 20 → 36%) | <200 lines, non-obvious facts, rule + reason + alternative, test command | context-engineering §3–4 |
| 11 | Must-hold rules only in CLAUDE.md | Rule silently skipped | Deny rule, hook or CI gate | context-engineering §4; working-with-agents §7 |
| 12 | One long session for everything | Context rot; forgotten constraints | One task per session; handoff file; reinject constraints | context-engineering §7 |
| 13 | Dumping whole schemas/logs/repos into context | Window exhausted mid-task | Slice; reference by path; summarize | context-engineering §6 |
| 14 | Every MCP server always on | 20%+ of the window in tool descriptions; wrong tool picked | Task profiles; start with none; CLI + skill | context-engineering §5 |
| 15 | Broad tokens and YOLO with write-capable tools | Prompt-injected agent reads private repos; unintended DB writes | Least privilege; approve side effects; sandbox for bypass | working-with-agents §7 |
| 16 | Sensitive data in prompts | Data leak; policy breach | Synthetic/sanitized data; approved tools | team-practices §5 |
| 17 | Trusting green tests the agent wrote | Test theater; weakened assertions | Review test diffs first; mutation tests on critical modules | reviewing-agent-output §5; verification §3 |
| 18 | Reviewing agent code by feel | Plausibility gap | Criteria-first review; agent-PR checklist | reviewing-agent-output §2 |
| 19 | Accepting extras the spec didn't ask for | Scope creep; hidden behavior; unrelated refactors | Out of Scope in the spec; reject unrequested changes | reviewing-agent-output §2 |
| 20 | Agent-chosen dependencies unchecked | Hallucinated or stale packages; slopsquatting | Confirm existence and health; dependency scan | reviewing-agent-output §4 |
| 21 | Same session reviews its own code | Sycophantic "looks good" | Fresh context, adversarial brief, filter findings | verification §4 |
| 22 | AI reviewer replaces human review | Complacency; missed intent | Path gate + owner review; AI as first pass | reviewing-agent-output §6 |
| 23 | Merging code you can't explain | Incidents nobody can debug | "Don't merge code you don't understand" | reviewing-agent-output §1 |
| 24 | Stateful changes reviewed like stateless ones | Locked tables, double charges, unrecoverable data | Expand–contract, idempotency, roll-forward plan, human review | reviewing-agent-output §3 |
| 25 | Parallel agents in one checkout | Overwritten edits; tangled PRs | Worktrees; non-overlapping scopes | orchestration §3 |
| 26 | Subagents by reflex | 15× tokens; misleading summaries | Only for big or parallel work; complete briefs | orchestration §1, §4 |
| 27 | Unattended agents with prod credentials or merge rights | Agent "actively commits it and potentially even deploys it" | Proposals not merges; narrow perms; caps; logs | orchestration §6 |
| 28 | Spike promoted to production | Prototype shortcuts shipped | Throw away; spec; rebuild | spec-driven-development §2 |
| 29 | Spec not updated with the code | Drift; misleading future agents | Spec in the same PR; Learn step | spec-driven-development §6 |
| 30 | Licenses without shared harness | "nothing really changed"; silent divergence | Standardize agent, context files, gates, spec workflow | team-practices §1–2 |
| 31 | Measuring seats, LOC or acceptance rate | Bigger PRs, more bugs, false success | Cycle time, escape/revert rates, human minutes per PR | team-practices §7 |
| 32 | Junior accepts output without understanding | No foundation; two-steps-back loops | "could have written it yourself" habit; AI-free practice; pairing | junior-growth-with-ai §2–4 |
| 33 | Running more agents than you can review | Review flood; burnout | ~3 streams; cap PR size | orchestration §8 |
