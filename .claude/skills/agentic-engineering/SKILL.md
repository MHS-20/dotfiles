---
name: agentic-engineering
description: "Develop software well WITH coding agents (Claude Code, Cursor, Copilot, Codex, background agents): deciding what to delegate and when not to; intent, constraints and pass/fail done criteria; context engineering (CLAUDE.md/AGENTS.md, rules, skills, MCP/tool budgets, sessions, compaction, handoffs); specs written for agents (interview, spec.md/plan.md/tasks.md, acceptance criteria, stop conditions, brownfield specs); task sizing and plan review; tests and gates as the agent's verification loop; reviewing agent-written diffs; subagents, parallel agents, worktrees, unattended runs; safe agent permissions; team adoption, standards and metrics; juniors growing while using AI; failure modes (vibe-coding trap, 70% problem, context rot, flailing loops, test theater). Use when planning or briefing an agent task, writing or auditing a CLAUDE.md, reviewing an agent PR, setting up a team's agent workflow, or when agent output keeps going wrong. Not for building AI apps/agents or LLM internals."
---

# Agentic engineering

The standard in one sentence: **decide what an agent should do and what stays yours, state intent, constraints and a pass/fail definition of done before it writes a line, give it the smallest high-signal context, keep the human at the spec, plan, diff and deploy checkpoints with oversight scaled to risk, let tests and gates do the mechanical checking, review the diff for what agents typically get wrong, and own every line that ships.** [AINSE ch. 1–2, 6, 8; BVC ch. 3, 5; Anthropic best-practices]

Bar: a strict senior engineer at a top company who uses agents daily. No hype: productivity numbers are mostly vendor claims, and independent data shows more bugs when gates are weak. No dogma: not every task needs an agent, a spec, a plan file or subagents; a two-line fix needs none of them. [FDSD ch. 11; AINSE ch. 5, ch. 9; AIAP ch. 1]

## When this applies

- Briefing an agent on a non-trivial task; deciding whether to delegate at all.
- Writing or auditing CLAUDE.md/AGENTS.md, rules, skills, permission settings, MCP setup.
- Writing a spec, plan or task list for an agent; reviewing an agent's plan.
- Reviewing a PR an agent wrote (yours before review, or a teammate's).
- Agent output keeps being wrong, the session degrades, or the agent loops.
- Running subagents, parallel agents, worktrees, background or overnight agents, headless/CI runs.
- Setting up a team's agent workflow, policy, review norms or metrics.
- A junior asks how to keep learning while using AI.

Not for: building AI products, agents, RAG or MCP servers, or LLM internals; PR process, review etiquette and AI *as* a reviewer (**code-review**); test design (**testing**); the general code bar (**code-quality**); design docs and ADRs (**design-decisions**); secrets, supply chain and prompt injection as security (**security-audit**); CI/CD and deploy mechanics (**devops-sre**); personal career and learning plans (**work-coach**); user-led design gating (**design-first**); studying an AI-written codebase you must defend (**own-the-project**).

## Core rules

1. **Delegate patterned, checkable work; keep novel, subtle and critical cores.** CRUD, glue, migrations, test backfill, boilerplate → agent. Architecture, security-critical paths, concurrency, core algorithms, time-critical hotfixes, and tiny corner-case-heavy tasks where explaining costs more than doing → you (agent as reviewer or researcher). [AINSE ch. 1; BVC ch. 1, ch. 3; ESE ch. 13; AIAP ch. 8] → `references/working-with-agents.md` §1
2. **Name the mode first: throwaway prototype or production.** Vibe coding is fine only when there's no codebase, no business and no team at stake; spikes are thrown away and rebuilt from a spec. [AINSE ch. 1, ch. 6; BVC ch. 1; GAISD ch. 8] → `references/failure-modes.md` §1
3. **Write intent, constraints and done before prompting.** Outcomes not steps; the constraints the agent can't see; a pass/fail target (test, build, linter, screenshot); out of scope. "The most common failure mode in AI-assisted development is that the agent violates a constraint it does not know about." [AINSE ch. 1; Anthropic best-practices] → `working-with-agents.md` §3–4
4. **Spec what's worth it, with the agent interviewing you.** >30 min of agent work, public interfaces, shared infra or non-obvious constraints → spec.md with testable criteria (failure, concurrency, observability, rollback for risky work), then build in a fresh session. Still exploring → spike first. [AINSE ch. 5–6; Anthropic best-practices] → `references/spec-driven-development.md`
5. **Plan before code; review the plan for fit, real trade-offs, order and gaps.** Plans are the cheapest place to correct; a plan that exposes a spec gap means fix the spec. [AINSE ch. 2, ch. 5–6; BVC ch. 10] → `references/task-sizing-and-planning.md` §3, `checklists/plan-review.md`
6. **One logical change per session and per PR.** Split when the done check needs "and" twice or spans layers; ask for one verifiable piece at a time; commit each accepted step. [AINSE ch. 6, ch. 8; AIAP ch. 8; BVC ch. 3] → `task-sizing-and-planning.md` §1–5
7. **Engineer context: lean, non-obvious, versioned.** CLAUDE.md under ~200 lines with the test command and rules-with-reasons; must-hold rules as deny rules, hooks or CI; skills for procedures; few tools; slice payloads; files over chat memory. [Anthropic memory, best-practices; AINSE ch. 3; ESE ch. 13] → `references/context-engineering.md`, `templates/CLAUDE.md`
8. **Steer by diagnosis and reset early.** Find the missing case, constraint or context instead of rephrasing; interrupt after three same-cause failures; `/clear` after two failed corrections; handoff file + fresh session when the context rots; prefer edits to regeneration. [AINSE ch. 1–3, 6, 9; Anthropic best-practices; CC2 ch. 17] → `working-with-agents.md` §6, `context-engineering.md` §7
9. **Scale oversight to reversibility and blast radius.** Humans at spec, plan, diff and deploy; auth, payments, data, migrations, infra and CI get mandatory domain review; unattended agents produce proposals, never merges. [AINSE ch. 1–2, 8, 10; ESE ch. 13] → `working-with-agents.md` §5, `references/reviewing-agent-output.md` §6
10. **Least privilege for the agent.** Approve side effects; scoped tokens; no secrets or PII in prompts; bypass only in a disposable sandbox; run limits (time/step cap, allowed dirs, no push to main) for autonomous runs. Approved shell commands are not a sandbox. [AINSE ch. 4; Anthropic security, permissions; ESE ch. 13; BVC ch. 9] → `working-with-agents.md` §7, `templates/settings-permissions.md`
11. **Make tests and gates the agent's loop and the human's filter.** Tests first, informative failures, one `make check` it must pass; strict types, dead-code, contract, query and size gates for agent output; pin behavior before refactors; green is necessary, not sufficient, when the agent can edit tests. [AINSE ch. 2, ch. 8; ESE ch. 13; BVC ch. 8] → `references/verification-and-quality-gates.md`
12. **Review agent diffs criteria-first, for what agents get wrong.** Intent and scope before style; then hallucinated APIs/packages, happy-path-only code, silently removed features, contract "improvements", leftovers, N+1s, security misses, test theater. Fresh-context adversarial review, filtered by a human. [AINSE ch. 6, ch. 8–9; BVC ch. 5, ch. 8; GAISD ch. 1] → `reviewing-agent-output.md`, `checklists/agent-pr-review.md`
13. **Own it: "Don't merge code you don't understand."** The delegating developer owns and first-reviews the PR; "the AI did it" is never an explanation. [BVC ch. 3, ch. 8; GAISD ch. 8; AINSE ch. 1] → `reviewing-agent-output.md` §1
14. **Add agents only for a named limit, never by reflex.** Single agent by default; subagents to keep noise out of the main context; worktrees for parallel writers; ~3 streams is what one person can review. [AINSE ch. 9; Anthropic sub-agents] → `references/orchestration-and-subagents.md`
15. **Standardize the team's harness and measure outcomes, not usage.** Shared agent, context files, gates, spec workflow and permissions in the repo; sanctioned experiments; pairing on the agent for juniors; cycle time, escape and revert rates, human minutes per PR — not seats, LOC or acceptance rate. [AINSE ch. 10; ESE ch. 13; GAISD ch. 8] → `references/team-practices.md`, `references/junior-growth-with-ai.md`

## Workflow

1. **Frame.** What's the task, its risk and reversibility, and is it production? Trivial → just do it (or a one-paragraph brief). Should a human do the core? (rule 1)
2. **Brief.** Run `checklists/before-delegating.md`. Non-trivial → interview into `spec.md` (`templates/agent-task-brief.md`), then a fresh session.
3. **Plan.** Plan mode or plan.md; review with `checklists/plan-review.md`; tasks with done checks.
4. **Execute.** Small steps, `make check` each time, commits as checkpoints; interrupt loops; handoff file across sessions.
5. **Verify.** Gates green; fresh-context adversarial review for risky changes; evidence (command output, screenshot).
6. **Review.** `checklists/agent-pr-review.md`; route protected paths to their owner.
7. **Learn.** Ten minutes after merge: update spec, rules, skills and gates (`task-sizing-and-planning.md` §6).
8. **Hand off** to the owning skill for anything outside scope (security depth, test design, deploys, PR etiquette).

When auditing a setup or someone's workflow, treat these as blockers: production changes from unreviewed vibe sessions; agents with push-to-main, production credentials or bypass permissions outside a sandbox; secrets or customer data in prompts; must-hold rules that live only in CLAUDE.md; agent PRs too large to review or merged on green tests the agent rewrote; unattended runs without caps or logs; migrations or auth changes merged without domain review.

## Disagreements map (each has an Apply line)

| Debate | Where |
|---|---|
| Approve every tool call vs. allowlists/auto mode; debug yourself vs. hand it to the agent; *never unsupervised* vs. overnight agents; role prompts; dark factory; vibe-coding ban vs. prototypes | `working-with-agents.md` §9 |
| Architecture in CLAUDE.md; short prompts vs. long specs; flat rules; compaction vs. handoff files; many MCP servers | `context-engineering.md` §8 |
| Living specs vs. spec-first reality; spec everything vs. prototype; heavy review; regeneration vs. edits | `spec-driven-development.md` §9 |
| One pass vs. per-task sessions; sunk-cost agent PRs; conversational iteration | `task-sizing-and-planning.md` §7 |
| Tagging AI commits; green tests as confirmation; trusting agent explanations | `reviewing-agent-output.md` §8 |
| Same-model self-review; who writes tests; self-healing tests; fail-all vs. ratchet | `verification-and-quality-gates.md` §7 |
| Orchestration payoff vs. failure rate; messaging vs. shared files; overnight volume | `orchestration-and-subagents.md` §9 |
| Pasting standards per prompt; mandate vs. choice; "4 = 10" claims; headcount; productivity evidence | `team-practices.md` §8 |
| AI-heavy learning vs. AI-free practice; juniors managing agents early | `junior-growth-with-ai.md` §6 |

## References

| File | Use it for |
|---|---|
| `references/working-with-agents.md` | Delegate or not, modes, intent/constraints/done, writing requests, checkpoints and autonomy, steering and resets, safe permissions, ownership |
| `references/context-engineering.md` | Diagnosing context, budget and position, CLAUDE.md, rules that stick, skills/tools/MCP, task-time context, sessions, compaction, handoffs |
| `references/spec-driven-development.md` | When to spec, what goes in, interviewing, spec/plan/tasks artifacts, keeping specs alive, brownfield, frameworks |
| `references/task-sizing-and-planning.md` | Sizing, decomposition, plan review, executing task lists, commits, the Learn step |
| `references/reviewing-agent-output.md` | Review order, what agents get wrong, security misses, agent-written tests, routing, background-agent PRs |
| `references/verification-and-quality-gates.md` | Tests first, the self-check loop, gate menu, LLM review, what automation can't check, adoption order |
| `references/orchestration-and-subagents.md` | When to add agents, costs, worktrees, subagents, critic/goal/Ralph loops, workflows, unattended runs, model per phase |
| `references/team-practices.md` | Shared harness, review norms, coordination, policy, adoption, measurement |
| `references/junior-growth-with-ai.md` | Knowledge paradox, learning habits, AI-free practice, pairing, skills that grow |
| `references/failure-modes.md` | Vibe-coding trap and named failures with signs and recovery |
| `references/common-mistakes.md` | Audit catalogue: mistake → what breaks → fix → reference |
| `checklists/before-delegating.md` | Before handing any non-trivial task to an agent |
| `checklists/plan-review.md` | Reviewing an agent's plan |
| `checklists/agent-pr-review.md` | Reviewing an agent-written PR |
| `checklists/team-adoption.md` | Setting up or auditing a team's agent workflow |
| `templates/agent-task-brief.md` | spec.md skeleton and interview/plan/tasks/execute/review prompts |
| `templates/CLAUDE.md` | Project memory file skeleton |
| `templates/handoff.md` | Session handoff file and prompts |
| `templates/settings-permissions.md` | Permission baseline and policy for agent runs |
| `examples/worked-examples.md` | Two engineers, vague vs. specified, plan review, cache spec, tuned reviewer, login review, Ralph loop, implicit contract, delegate-or-not, spike-then-spec |
| `sources.md` | Books and docs, who read what, skipped items with owners, source issues |

## Related skills

- **code-review**: PR process, comment etiquette, and AI as a reviewer (`references/ai-reviews.md`); this skill keeps what's specific to reviewing agent-written code.
- **testing**: test design, mutation and property tests, characterization tests (`references/testing-legacy-code.md`); this skill keeps tests as the agent's verification gate.
- **code-quality**: the code bar every agent diff must meet.
- **design-decisions**: design docs and ADRs (`templates/design-doc.md`); this skill keeps specs written for agents.
- **security-audit**: secrets, supply chain, prompt injection as an attack (`references/supply-chain-and-dependencies.md`, `references/secrets-and-cryptography.md`); this skill keeps safe agent permissions in a dev workflow.
- **devops-sre**: CI/CD mechanics and deploy safety (`references/ci-cd-pipelines.md`, `references/deployment-strategies-and-release-safety.md`).
- **work-coach**: personal learning and career (`references/learning-and-growth.md`, `references/debugging-process.md`).
- **design-first**: the user leads design checkpoint by checkpoint before the agent codes.
- **own-the-project**: studying an AI-written codebase until you can defend it.
- **tech-lead-coach** (not built yet): leading AI adoption, team shape and resistance.
