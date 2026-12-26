# Changelog

## 2026-12-26: after evals round 2
- Evals round 2: rule added to open only the needed files and sections; proposed edits applied (TechBooks/_evals/agentic-engineering/REPORT-R2.md).

## 2026-12-26: evals round 1
- Edits proposed in evals round 1 applied (list and reasons in TechBooks/_evals/agentic-engineering/REPORT.md).

## 2026-12-03: initial build (steps 3 + 3b of SKILLS_PLAN)

- Built from 2 primaries (AI-Native Software Engineering, Beyond Vibe Coding; both read in full by the main session), 2 secondaries (AI-Assisted Programming, Generative AI for Software Development; read in full by agents), the Anthropic Claude Code docs (fetched 2026-12-03), and the agent-routed chapters of Clean Code 2e, The Effective Software Engineer, Fundamentals of DevOps and Looks Good to Me (see `sources.md`).
- SKILL.md: 15 core rules, workflow, audit blockers, disagreements map, references table, related skills; description 995 characters.
- 11 references as planned: working-with-agents (with safe permissions §7), context-engineering, spec-driven-development, task-sizing-and-planning, reviewing-agent-output, verification-and-quality-gates, orchestration-and-subagents, team-practices, junior-growth-with-ai, failure-modes, common-mistakes.
- Checklists: before-delegating, plan-review, agent-pr-review, team-adoption. Templates: agent-task-brief (spec + prompts), CLAUDE.md, handoff, settings-permissions. Examples: worked-examples (10).
- Changes from the planned structure: safe permissions placed in `working-with-agents.md` §7 (not a separate file); added `before-delegating`, `plan-review` and `team-adoption` checklists and the `handoff` and `settings-permissions` templates.
- Quote audit: 421 quoted fragments checked by script against all source texts, with 0 misses. Own phrases are in italics. The frontmatter description and the JSON in `templates/settings-permissions.md` are not quotes.
- Two-way links added in code-review (`ai-reviews.md`, SKILL.md), testing, code-quality, design-decisions, security-audit, devops-sre (SKILL.md and common-mistakes) and work-coach (`learning-and-growth.md`); `_shared/rule-owners.md` updated.
- No evals run (per user instruction).
