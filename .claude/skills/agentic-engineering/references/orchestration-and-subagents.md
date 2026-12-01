# Orchestration and subagents

When more than one agent pays off, which pattern to use, how to isolate parallel work, how to hand off context, and what it costs. Scope: using agents to develop software, not building agent products.

Format: **Rule** → *Why* → [source]. Quotes are verbatim.

Contents: 1. Default to one agent · 2. Costs · 3. Parallel work and isolation · 4. Subagents · 5. Generator–critic and goal loops · 6. Pipelines, workflows, unattended runs · 7. Model per phase · 8. Your attention is the cap · 9. Disagreements and Apply lines

## 1. Default to one agent

- **"A single agent is the right default for most work".** Move to more only on these signals: the window keeps filling, independent work waits in series, you pay frontier prices for trivial steps (or use a weak model for hard ones), or one bad early assumption poisons the whole run. [AINSE ch. 9]
- **"Most engineering tasks don't require multiagent architecture, and adding it unnecessarily multiplies your system's complexity."** [AINSE ch. 2]
- **Before adding agents, use a scratchpad:** a handoff file plus a fresh session often solves the context problem (`context-engineering.md` §7). [AINSE ch. 9]

## 2. Costs

- **Failure spreads:** context poisoning across agents, error compounding through handoffs (`105K` passed on for `10.5K`), incompatible choices that "looks finished". Berkeley found 41–86.7% failure rates in seven multi-agent frameworks. [AINSE ch. 9]
- **Tokens and money:** agents use ~4× the tokens of chat; multi-agent ~15×. Subagent requests "count toward the same usage limits as your main conversation", and a subagent "can end up slower than doing the task where you are". [AINSE ch. 9; Anthropic sub-agents]
- **Coordination:** keep teams to "three to five agents" with non-overlapping file ownership. [AINSE ch. 9]

## 3. Parallel work and isolation

- **Isolate context and files.** A read-only agent is always safe beside others; writers must own non-overlapping files; otherwise give each its own checkout: "give each its own checkout so the edits can't collide". [AINSE ch. 9; Anthropic best-practices]
- **Git worktrees:** one folder and branch per agent; gitignored files (.env) aren't copied; remove after merge; merge branches one at a time like teammates' work. [AINSE ch. 9; Anthropic workflows]
- **Cloud/background agents** remove the laptop limit; the limits become budget and review capacity ("getting 10 PRs at once can become its own kind of bottleneck"). "Pick the lightest option that keeps your agents from stepping on each other." [AINSE ch. 9]
- **Plan integration order and scopes up front:** assign agents to different modules or layers; a feature agent may wait on an infrastructure agent. Without that you get the *async coordination paradox* (Agent A refactors a utility while Agent B adds calls to the old version). [BVC ch. 10]
- **Keep sandbox environments identical** (runtime versions, system libraries, time zones) or the drift surfaces at integration. [BVC ch. 10]
- **A second session is a cheap independent reviewer:** "A second session is also the easiest independent reviewer you can get." [Anthropic best-practices]

## 4. Subagents

- **Use one to keep noise out of the main context:** "Use one when a side task would flood your main conversation with search results, logs, or file contents you won't reference again". Only the short answer returns ("often 1,000-2,000 tokens"). [Anthropic sub-agents, context-eng; AINSE ch. 9]
- **Split work into subagents "when the job is genuinely big or genuinely parallel, not by reflex."** A thin or wrong summary misleads the lead. [AINSE ch. 9]
- **Write the delegation as a complete brief:** subagents start without your conversation (built-in Explore/Plan even "start without your CLAUDE.md files"), so include goal, paths, constraints, what to return and the format. Ask for short summaries. [Anthropic sub-agents, best-practices]
- **Scope by model and tools:** a reviewer on "a fast model with read-only tools"; tool limits are "enforced by Claude Code rather than requested in a prompt". [AINSE ch. 3; Anthropic best-practices]
- **Define a reusable subagent when "you keep spawning the same kind of worker with the same instructions,"** and check team subagents into version control. [Anthropic sub-agents]
- **Shapes:** orchestrator-worker (pieces decided at runtime), sequential pipeline (each step in a clean window), fan-out/fan-in (pieces known in advance, uniform, mechanical merge), router (cheap vs. strong model per task). Prefer a shared file (blackboard) to agent-to-agent messaging, which is "harder to follow and harder to debug". [AINSE ch. 9]

## 5. Generator–critic and goal loops

- **Generator–critic:** a fresh-context critic finds problems; you or the lead filter them; stop after two or three passes; define "pass" first; use it when correctness beats speed (tricky fix, security-sensitive change, migration plan, spec). [AINSE ch. 9]
- **Goal loop:** a separate model decides whether a *demonstrable* goal is met ("every test in the auth folder passes", not "make the code good"), with a turn cap. "The agent doesn't get to declare itself finished." [AINSE ch. 9]
- **Ralph loop (same prompt, fresh context each run, state on disk):** needs a hard cap, a finish token, one task per run, "Search the code first to confirm it is not already done", "No placeholders", and tests before each commit ("The tests are the brake"). Fits well-specified work with strong checks; it can "thrash, fill in stubs instead of real code, or wander off". [AINSE ch. 9] Example → `examples/worked-examples.md` §7.

## 6. Pipelines, workflows, unattended runs

- **Write a script for work you repeat; let the agent orchestrate one-offs.** A workflow script holds the plan and intermediate results, so nothing gets compacted. [AINSE ch. 9]
- **Pilot batches small:** "Try it on three files first, see what goes wrong, fix the prompt, then run the rest." Cap turns or spend; "have a person approve the result at the end." [Anthropic best-practices]
- **Unattended agents retrieve and analyze; they don't push, deploy or migrate without confirmation.** Good uses: PR analysis comments, alert → pre-diagnosed issue, weekly dependency report, overnight chores that end as PRs. Narrowest permissions, no prod credentials or customer data, a spend cap, logs. [AINSE ch. 4, ch. 10]
- **Quote prompt arguments when scripting agents** (the book's `codex exec ${prompt}` example is a shell-injection hazard). [AINSE ch. 9, source issue]
- **"Dark factory" (spec in, PR out) only for work whose intent is easy to write down and that a machine can check:** CRUD, boilerplate, test expansion, framework migrations, bugs with a repro. [AINSE ch. 9]

## 7. Model per phase

- **Strongest model for specify and plan, cheaper for mechanical execution, a different one for verify;** escalate single hard tasks to a strong advisor. "Saving money by putting a cheap model on a hard step is not a saving; it is a false economy". Safe only because the handoff is a written artifact: "The artifact is the contract". [AINSE ch. 9]
- **Run each phase in a fresh session that reads only the artifacts it needs.** [AINSE ch. 7, ch. 9]

## 8. Your attention is the cap

- **The bottleneck is how many streams you can follow, review and steer, not how many agents you can start.** The author manages "about three agents, each with its own subagents, working on three separate streams"; people report "I do this for four hours, and then my head melts." Cap streams; pair related or fully unrelated work. [AINSE ch. 9, ch. 10]

## 9. Disagreements and Apply lines

| Debate | Apply |
|---|---|
| Orchestration payoffs (90.2% better research results) vs. failure rates (41–86.7%) (AINSE ch. 9) | Add an agent only for a named limit (context, parallelism, cost, isolation) and measure whether review got easier. |
| Messaging between agents vs. shared files (AINSE ch. 9) | Shared files by default; messaging only when workers must talk back and forth. |
| Many background agents overnight (BVC ch. 10; AINSE ch. 10) vs. the review flood (BVC ch. 10) | Launch only as many as you can review the next morning; cap PR size per agent. |
