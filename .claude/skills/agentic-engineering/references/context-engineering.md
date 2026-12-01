# Context engineering

What the agent sees: memory files (CLAUDE.md, AGENTS.md, rules), skills, tools and MCP servers, references and payloads, session history, compaction and handoffs. Specs → `spec-driven-development.md`. Subagents as a context tool → `orchestration-and-subagents.md`.

Format: **Rule** → *Why* → [source]. Quotes are verbatim.

Contents: 1. Diagnose context before rewording · 2. Budget and position · 3. Memory files · 4. Rules that stick · 5. Skills, commands, tools, MCP · 6. Task-time context · 7. Sessions, rot, compaction, handoffs · 8. Disagreements and Apply lines

## 1. Diagnose context before rewording

- **When the output is wrong for your system, ask what the agent was missing.** The agent used deprecated Moment.js, skipped required Zod validation and wrote a unit test where CI gates on integration coverage: "Nothing the agent produced was wrong in the abstract–it was just wrong for your system." [AINSE ch. 3]
- **When it ignores a constraint, check in order:** (1) was it loaded at all; (2) where in the window; (3) was it prominent; (4) does something contradict it; (5) has it rotted into compacted history. [AINSE ch. 3]
- **Ask why it made the mistake and turn the answer into a standing rule or review item** (e.g., it keeps ignoring empty inputs → always specify and check them). Add a rule when "Claude makes the same mistake a second time". [BVC ch. 5; Anthropic memory]

## 2. Budget and position

- **Context is finite: aim for "the smallest possible set of high-signal tokens that maximize the likelihood of some desired outcome".** Too little → the agent fills gaps with the most common pattern for the stack; too much → worse output, slower, costlier. [Anthropic context-eng; AINSE ch. 3]
- **Put what matters first.** "A security constraint buried on line 800 of a 1,200-line rules file gets less attention than the same constraint stated in the first ten lines"; lead with acceptance criteria and the relevant code, not background. [AINSE ch. 2, ch. 3]
- **Treat roughly half the advertised window as the reliable working space** (author's rule of thumb), and keep always-on context lean because it shrinks room for files, test output and conversation. [AINSE ch. 3]
- **Make each always-on item earn its place:** "How often does this information actually influence the output in a positive direction? What would break if this were absent for a session?" Rarely + nothing → load it on demand. [AINSE ch. 3]

## 3. Memory files (CLAUDE.md, AGENTS.md)

- **Keep it short:** "target under 200 lines per CLAUDE.md file"; "every line in it takes a little of Claude's attention on every task". Imports organize but don't save context. *(As of 2026-12.)* [Anthropic memory, best-practices]
- **Write only what the repo can't show:** "Only write down what Claude can't find by reading the repo"; test each line with "Could it find this by reading the code?" [Anthropic best-practices]
- **Always include the verification commands:** "the single most useful line in your CLAUDE.md is the command that runs it." Add one `make check` that runs lint, types, tests and build. [Anthropic best-practices; AINSE ch. 8]
- **Include what no file says:** banned libraries and why, required layers (validation at the service layer, soft deletes), sensitive or off-limits areas, team invariants, stop-and-ask triggers. An orientation section answers "where am I, and what is this system?" so the agent doesn't burn turns exploring. [AINSE ch. 1, ch. 3, ch. 6]
- **Version it with the code, review it like code, prune it.** Rules files are "infrastructure"; stale rules mislead; conflicting rules make the agent "pick one arbitrarily". [AINSE ch. 1; Anthropic memory]
- **Personal preferences go in a local, gitignored file; area-specific rules in path-scoped rule files; procedures in skills.** [Anthropic best-practices]
- **Pin versions and internal API shapes the model can't know:** framework versions, internal function contracts. Otherwise output is "more academic than production-grade". [AIAP ch. 8; BVC ch. 8]

Template → `templates/CLAUDE.md`.

## 4. Rules that stick

- **Fewer rules, each earning its place:** at 95% per-rule adherence, 5 rules → 77% all-followed, 10 → 60%, 20 → 36% ("curse of instructions"). "A system prompt with ten focused constraints will outperform one with 30". Merge rules that protect the same invariant; delete rules enforced elsewhere. [AINSE ch. 3]
- **One constraint per rule, with the reason and the alternative:** "Do not do X because Y; do Z instead." Flat rules lose to training-data habits ("the model's training corpus is full of codebases where X is normal"). Example: "Use date-fns instead of moment.js because Moment is deprecated and adds 70 KB to the bundle". [AINSE ch. 3, ch. 7]
- **Be concrete:** "Use 2-space indentation" instead of "Format code properly". EARS shapes help: "When [trigger], the system shall [action]", "If [situation], the system shall [response]". [Anthropic memory; AINSE ch. 3]
- **Right altitude:** neither a hardcoded rule per case (brittle) nor vague guidance — "specific enough to guide behavior effectively, yet flexible enough". [AINSE ch. 3; Anthropic context-eng]
- **Prefer examples to rule lists when behavior is hard to describe:** "curate a set of diverse, canonical examples". Hand-write the first integration test or handler so the agent copies the pattern. [Anthropic context-eng; AIAP ch. 9]
- **Rules that must never break are not prompts:** use deny rules, hooks or CI gates. "They aren't enforced configuration." [Anthropic memory, best-practices]

## 5. Skills, commands, tools, MCP

- **Promote recurring context:** when you re-explain the same thing for a task type, make it a rule (constraint) or a skill (workflow: "When adding a new API endpoint, follow these eight steps"). Skills load on demand; side-effecting skills (e.g., "a skill that sends emails") should be user-invoked only. [AINSE ch. 3]
- **Write skills as process, not prose:** steps, red flags, the agent's common rationalizations with rebuttals, and the verification evidence required ("Verification is non-negotiable. Seems right is never sufficient."). [AINSE ch. 7]
- **Expose only the tools the task needs.** Overlapping tools confuse ("if a human engineer can't tell which tool to use in a given situation, an agent won't do better"); a few MCP servers can take "over 20% of your context window with tool descriptions alone". Use task profiles and deferred tool loading. [AINSE ch. 3, ch. 4; Anthropic context-eng]
- **Prefer a skill that documents an existing CLI or script over a new MCP server:** "if you would solve the problem by typing a command in your terminal, a skill that documents that command is probably enough." [AINSE ch. 4]
- **Ask narrowly so tool results stay small** ("List the five most recent open issues labeled bug"); fetch text not HTML; sample with `limit`. [AINSE ch. 4]

## 6. Task-time context

- **Hand over the context itself:** reference the exact files (`@file`), paste the error, the schema slice, the doc snippet, the screenshot. Point to the existing handler to copy and the interface to stay compatible with. [AINSE ch. 3; Anthropic best-practices; BVC ch. 2]
- **Ground facts the model can't know:** current library versions, post-cutoff APIs, your schema names (otherwise it invents `user_id` when you use `userId`), current security standards. "The fix is to put the correct information in context." [AINSE ch. 2; BVC ch. 7, ch. 8; AIAP ch. 6]
- **Slice, don't dump:** one table's schema, the log lines around the error, one module; reference big files by path and let the agent read them; summarize long documents first. "Large payloads injected speculatively ... are the most common way sessions run out of context". [AINSE ch. 3; BVC ch. 2]
- **Separate instructions from pasted content with delimiters** (`"""`, `###`). [AIAP ch. 3]
- **Agent exploration fills gaps, it doesn't replace written context:** "The agent also has no way to know what it doesn't know." It won't find the audit-logger rule unless it's written where it looks. [AINSE ch. 3]

## 7. Sessions, rot, compaction, handoffs

- **One session per task; clear between unrelated tasks** ("/clear between unrelated tasks. It costs nothing"); one topic per chat thread. [Anthropic best-practices; AINSE ch. 2; AIAP ch. 4]
- **Recognize context rot:** it repeats mistakes, forgets an early constraint, uses a library it was told to avoid, loses the goal — all while the output still looks plausible. [AINSE ch. 2, ch. 3]
- **Write anything that must survive to a file, not chat history:** decisions, discovered constraints, status (spec.md, plan.md, tasks.md, PROGRESS.md). "If you want an agent to 'remember' a decision, have it write the decision to a file." [AINSE ch. 2, ch. 3]
- **Prefer an edited handoff file over repeated compaction.** Compaction "is a summarization process, so some detail is inevitably lost" and repeated compaction gives a summary of a summary. Have the agent write HANDOFF.md (goal, decisions with reasons, done, next, open questions, key files and commands), fix it yourself, then start fresh with "Read HANDOFF.md and continue the work from where it left off." [AINSE ch. 9] Template → `templates/handoff.md`.
- **If you compact, compact with a focus** (keep the API changes and the test commands). [Anthropic best-practices]
- **Reinject key constraints in each new session;** don't assume session three remembers session one. [AINSE ch. 2]
- **Start a fresh session when wiping a wrong assumption is cheaper than arguing it out:** "Sometimes wiping away the context prevents the model from sticking to a potentially wrong earlier assumption." [BVC ch. 2]

## 8. Disagreements and Apply lines

| Debate | Apply |
|---|---|
| Describe architecture in rules files (AINSE ch. 1, ch. 3) vs. "Describe your architecture and file layout in CLAUDE.md" is no longer needed (Anthropic best-practices) | Don't map what the agent can read; do write the non-obvious *why*: decisions, invariants, banned options, off-limits areas. |
| Keep prompts under a page, no detailed requirements (AIAP ch. 3) vs. detailed specs (AINSE, BVC) | Short instruction that points to a spec file; the detail lives in the file. |
| Flat rules vs. rules with reasons (AINSE ch. 3, ch. 7) | Always give the reason and the alternative; flat rules only for trivial style already enforced by a formatter (better: delete them). |
| Compaction vs. scratchpad files (AINSE ch. 3, ch. 9) | Compaction for straightforward sessions; a reviewed handoff file for complex, multi-session or critical work. |
| Lots of MCP servers vs. secure defaults (AINSE ch. 4) | Start with none; add one per concrete recurring need, with scoped credentials; prefer CLI + skill. |
