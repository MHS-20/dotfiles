# Working with agents

When to use an agent and when not to, which mode to work in, what a request must contain, where the human checkpoints go, how to steer and restart, and how to keep the agent's permissions safe in a dev workflow. Context and memory files → `context-engineering.md`. Specs → `spec-driven-development.md`. Sizing → `task-sizing-and-planning.md`.

Format: **Rule** → *Why* →. Quotes are verbatim.

Contents: 1. Delegate or do it yourself · 2. Pick the mode · 3. Intent, constraints, done · 4. Writing the request · 5. Human checkpoints and autonomy · 6. Steering, diagnosing, restarting · 7. Safe permissions · 8. Ownership · 9. Disagreements and Apply lines

## 1. Delegate or do it yourself

- **Delegate patterned, well-understood work with a checkable result:** CRUD, glue and integration code, framework boilerplate, repetitive generation from one or two examples, test backfill, dependency bumps, mechanical migrations, docs. *Why:* that is the ~70% models do reliably; the last 30% (edge cases, architecture, maintainability) "needs serious human expertise."
- **Keep the core yourself when it's novel, subtle or critical:** "Performance-critical paths, subtle algorithmic decisions, novel problems with limited training-data coverage, and code that requires deep context about your specific system still benefit from careful human implementation." Use AI there as explainer, reviewer or research assistant.
- **Weigh explain-time against do-it-yourself time.** A small task with many corner cases (e.g., *add a default timezone to a datetime*) often ends in "a long correspondence with ChatGPT pointing out its errors"; "gauge the time it takes to explain a task versus what it will take for you to implement it yourself."
- **Expect gains on routine work, not on complex work.** McKinsey (40+ devs): documentation time halved, but "for complex tasks... The time trimmed was shy of 10%"; "improvements are usually not in orders of magnitude."
- **High-stakes domains don't get "move fast and break things":** finance, healthcare, security, firmware — "The cost of failure in these systems far outweighs any speed advantages". Agents can still help, under tighter gates (§5).
- **The book list of "when not":** architecture decisions, security-critical paths (auth, crypto, payments), concurrency and distributed state, core algorithms, regulated code, and "time-critical production hotfixes where deep system knowledge is essential". "AI doesn't reliably foresee race conditions or subtle memory issues."
- **Be most skeptical of agent-written infrastructure code** (IaC, pipelines): security, reliability and repeatability are where it is weakest; boilerplate yes, design and hardening yours.
- **Use the agent for research legwork on a design choice, not for the choice:** "This doesn't replace the engineer's critical thinking—you still need your depth of experience to evaluate the trade-offs in your specific context."
- **Debug cheap bugs yourself first.** Reproduce and localize with a debugger when it's fast; bring the agent in for cryptic errors, cross-component interactions and large search spaces. See §9.

## 2. Pick the mode

- **Name the mode before you start: prototype (learning, throwaway) or production.** Vibe-coded production leaves engineers "owning codebases they could not fully explain"; "The key is knowing which mode you are in, and not confusing a prototype workflow for a production one."
- **Vibe mode is fine for:** a feasibility spike, a UI experiment, a one-off script, a stakeholder demo in a scratch repo, internal tools with read-only access. Delete or rewrite before anything ships.
- **Switch to engineering mode when** code becomes complex, touches critical systems, or a prototype "gains traction and moves toward production" — then refactor, add error handling, tests and boundaries, or start fresh using the prototype as reference.
- **Pick the interaction for the task:** inline/IDE for tight control over complex logic; a CLI or chat agent for a well-specified hand-off; background/cloud agents when "the task is well specified and the output is inherently reviewable", and "poorly when the task is exploratory".
- **Use the right effort:** a reasoning model or high effort for ambiguous, multistep or high-stakes work (architecture trade-offs, race conditions, invariant-heavy schemas) or after a "structurally wrong" first answer; a standard model for routine, quickly verifiable work.

## 3. Intent, constraints, done

- **State intent as outcomes, not steps.** Weak: "Add a user profile page." Strong: "Return a user profile response containing display name, avatar URL, member since date, and the 2 most recent public posts. Return 404 if the user does not exist. Exclude email address from the response for unauthenticated callers." *Why:* the weak version leaves the agent to "training-data assumptions about what profile pages typically look like."
- **Write constraints down before the task:** technical (existing auth library, p99, no new DB), business (locales, backward compatibility), quality (coverage, security scan, naming). "The most common failure mode in AI-assisted development is that the agent violates a constraint it does not know about."
- **Say what *done* looks like as something that passes or fails:** a test, a build exit code, a linter, an output diff, "A browser screenshot next to the mockup". "If you give it something that comes back pass or fail, Claude can close that loop itself."
- **Start with one habit:** before prompting anything significant, write down what you want, the constraints, and what done looks like — Engineer B's 10 minutes of notes vs. Engineer A's incident (`examples/worked-examples.md` §1).
- **Never accept code you can't verify:** "never accept AI-generated code for functionality that you can't immediately verify".
- **Define your terms:** an undefined *sentence* or *word* gave code that "works—after a fashion"; and for anything subtle, state intent two ways — definitions/constraints plus Given-When-Then scenarios — so one catches errors in the other ("we should state our intent in at least two different ways").
- **Structure the request as a context sandwich:** goal → smallest relevant context (annotated) → constraints and done criteria → the ask; "More context is not always better".

## 4. Writing the request

- **Brief it like "a very literal and pedantic junior developer"** who has no context: "Always assume it knows nothing about your project beyond what you provide."
- **Name the files, the symptom and the target:** "If you name the file, describe the symptom, and say what "fixed" looks like up front". Paste the exact error, the sample input and the expected output (the `mapUsersById` off-by-one example in BVC ch. 2). Spell out the stack and acronyms ("connection timeout... PostgreSQL database using JDBC", not "DB connection issues").
- **Write function requests as mini-specs:** name, parameter types, return value, error behavior, docs (`safeDivide` example).
- **One clear ask per request; split overloaded ones.** "Fix these 5 bugs and also add these 3 features in one go" → separate prompts; many *and*s is the signal.
- **Define success concretely:** not "Make this function faster" but "Optimize this function to run in linear time (current version is quadratic)."
- **Ask neutral, closed questions.** Leading questions ("Isn't it true that... will always improve...") "fetch wonky responses"; open-ended ones invite hallucination — offer options, ask yes/no, or give numbered steps.
- **Tell the agent to ask rather than guess:** "If you encounter ambiguous requirements or are unsure which of two approaches aligns better with the team's conventions, ask rather than guess." Answer its clarifying questions; don't repeat the request over them.
- **Skip persona fluff and emphasis.** "You are a world-class programmer..." adds noise; "piling on emphasis mostly makes Claude over-apply the rule." A role that changes the *focus* ("Act as a security analyst" for a review) is fine.
- **Listen when the agent pushes back on the premise** (REST API in assembler → "highly unconventional").

## 5. Human checkpoints and autonomy

- **Put the human at artifact boundaries, not on every tool call:** spec → plan → diff → deploy. "A two-minute review of the plan that catches a wrong assumption saves 30 minutes of reworking code".
- **Plan before executing anything non-trivial.** Plan mode: "For changes you want to review before they touch disk, switch to plan mode." A plan answers *how*, not *what*; it doesn't question whether your description is complete — that's the spec's job.
- **Set autonomy by reversibility and blast radius.** High autonomy for docs, prototypes, format transforms, fixtures; low for auth, payments, production data, migrations, anything hard to reverse. "A SQL migration to run against production data? Review before running. A change to the authentication middleware serving all users? Review the plan, the implementation, the tests, and the diff before merging."
- **Calibrate review depth to risk:** "Overreviewing everything is expensive... but underreviewing the wrong things is dangerous."
- **Never skip the spec/plan review to go faster:** "A 10-minute spec review can prevent hours of correcting a misaligned implementation."
- **Unsupervised execution is fine in a sandbox; unsupervised merge is not.** Background and overnight agents produce "proposals, not merges".

## 6. Steering, diagnosing, restarting

- **Iterate by diagnosis, not rephrasing.** Ask whether the spec missed a case, a constraint was unclear, or context was missing; "If you respond to a bad result by rephrasing the prompt and hoping for different output, you're on a random walk".
- **Give specific feedback:** "This code doesn't handle negative numbers correctly. It should treat them as 0 in the sum." — not "No, that's wrong."
- **Interrupt early and reset after two misses:** Esc the moment it drifts; "after two failed corrections run /clear and write a better prompt instead of a third."
- **Interrupt non-converging loops:** "If you see three iterations that fail for the same underlying reason, interrupt", then add the missing constraint explicitly. A task unresolved after ~30 iterations "is almost certainly stuck, not converging".
- **On a surprise, stop, fix the spec/plan, then resume** — don't let the agent patch around it ("Implementation decisions made to accommodate a surprise have a way of becoming invisible constraints").
- **Read agent behavior through the loop:** it re-reads files to re-ground; it stops mid-task at caps; it misuses a tool because of the tool's description; it degrades as history grows. Read the raw tool calls, not the agent's summary.
- **Debug with the agent as a tracer:** "Walk through this function line by line and track the value of total at each step"; ask "Can you explain why that change solves the problem?" before accepting.
- **Fix causes, not symptoms:** appending "separated by just one space" to the prompt was "just a patch to fix the symptom".
- **Prefer incremental edits to *regenerate it*:** each regeneration can silently change behavior that worked ("how can I be sure that the regenerated program doesn't break something that worked in the previous one?").
- **Localize a fix to one small unit** instead of re-prompting the whole thing; "The source of the problem will be easier to pinpoint".

## 7. Safe permissions

Security mechanics (prompt injection as an attack, secrets, supply chain) → **security-audit**. This section is the daily-use floor.

- **Know what each mode means.** Default/manual starts read-only; auto mode is "a classifier model judging each action rather than a hard rule"; bypass "Only use this mode in isolated environments like containers or VMs where Claude Code can't cause damage."
- **Approved shell commands are not a sandbox:** "a Bash command you approve can still write anywhere your user account can"; a Bash deny rule "isn't a security boundary around the program". Use the sandbox or a VM for real isolation.
- **Rules that must hold go in deny rules or hooks, not CLAUDE.md:** "If it's a rule that can't bend, turn it into a hook or a deny rule." Precedence: "Rules are evaluated in order: deny, then ask, then allow." Template → `templates/settings-permissions.md`.
- **Least privilege on every token the agent can use:** "The scope of your credentials determines the scope of any compromise" (a malicious public issue made an agent with an all-repos PAT read private repos). A read-only server needs read-only tokens.
- **Approve side effects; avoid YOLO once write-capable tools are connected.** "Approving each tool call takes a few seconds; recovering from an unintended database mutation, a committed secret, or a pushed change you didn't authorize can take hours." A surprising tool call "means the agent's plan diverged from your intent".
- **Treat everything the agent reads as possible instructions:** issue bodies, web pages, tool output. "Avoid piping untrusted content directly to Claude"; "Review suggested commands before approval".
- **Secure defaults:** start with no MCP servers and add them for a concrete need; read a server's or plugin's source before installing; never commit tokens in agent config ("Many engineers learn this the hard way: they hardcode a token into an mcp.json file, commit it to a shared repository, and then have to rotate everything.").
- **Keep sensitive data out of prompts:** "don't feed actual user records to ChatGPT. Use sanitized or synthetic data instead"; no production IPs or PII.
- **Unattended agents get the narrowest permissions, no production credentials or real customer data, a spend cap, and logs.** "A pipeline agent that can push to main branches or execute database migrations without review is a real risk even if it's usually correct." Protect main with a branch rule the agent can't bypass.
- **Concrete run limits for agents:** a sandbox branch, a time or step cap ("if it hasn't finished after 30 minutes or 50 steps, stop it"), an allowed-directories list, no deploy or destructive actions, no direct push to main.
- **Make the safe setup the default:** "the secure path must be the easy path", or people bypass it.

## 8. Ownership

- **"Every commit is yours. The agent is a collaborator, not a coauthor who shares accountability."** Never answer "I don't know; Copilot did that."
- **"Don't merge code you don't understand."**
- **Orchestration doesn't move ownership:** "When five agents finish their work, the design choices, tradeoffs, and bugs are still yours."
- **Reliability requirements don't change because AI wrote the code** (banking accuracy, healthcare safety).

## 9. Disagreements and Apply lines

| Debate | Apply |
|---|---|
| Approve every tool call vs. auto mode, allowlists and the trust ladder | Allowlist read-only and routine local commands; require approval for side effects on external systems (push, deploy, DB writes, messages); use bypass only inside a disposable container or VM. |
| Debug yourself first vs. hand the failure to the agent | Reproduce and localize yourself when it takes minutes or the code is yours to learn; delegate when the search space is large or the stack is unfamiliar — with the exact repro command and stack trace. |
| "Never let the AI work unsupervised" vs. background agents working overnight | Unsupervised *execution* in a sandbox with caps is fine; unsupervised *merge or deploy* is not. |
| Role prompts help vs. persona fluff is noise | Use a role only when it changes what the agent looks for (security reviewer); drop flattery and emphasis. |
| Interactive conversation vs. hands-off "dark factory" | Use interactive mode to discover the spec and its checks; hand off only when both exist and the work is easy to write down and machine-checkable. |
| "Don't vibe code." unconditionally vs. vibe-prototype allowed | Vibe only for throwaway work that meets the three conditions (no codebase, no business, no team); never let it reach a PR. |
