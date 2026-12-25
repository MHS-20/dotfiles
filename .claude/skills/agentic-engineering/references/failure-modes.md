# Failure modes

The named ways agent-assisted development goes wrong, the signs, and the recovery. Quick review catalogue → `common-mistakes.md`.

Format: **Failure** → sign → recovery →. Quotes are verbatim.

Contents: 1. The vibe-coding trap · 2. Output failures · 3. Process failures · 4. Session and loop failures · 5. Multi-agent failures · 6. Team and system failures

## 1. The vibe-coding trap

- **What it is:** describe loosely, accept everything, paste errors back — Karpathy: "I 'Accept All' always, I don't read the diffs anymore." It conflates "using AI to accelerate implementation and giving up the engineering judgment that makes implementation reliable. The first is a superpower. The second is a trap."
- **Signs:** you can't explain the code you own; tests missing or superficial; security assumptions wrong; architecture that "seemed fine in isolation" cascading as the system grows.
- **When it's fine:** check the three conditions — no existing codebase, no existing business (a hallucination costs little), no team (all context in one head). If any is false, add review, tests and QA. Throwaway weekend projects, spikes and demos qualify.
- **Recovery:** stop; write the spec from what the prototype taught you; start a fresh branch; treat the vibe code as reference, not foundation.

## 2. Output failures

| Failure | Sign | Recovery |
|---|---|---|
| **Plausibility gap** | clean, idiomatic, wrong | review against criteria, not by feel |
| **70% problem** | fast to almost-done, then stuck on edge cases, architecture, maintainability | own the last 30% yourself; spec edge cases up front |
| **Majority solution** | generic answer that ignores your constraints | state constraints; review assumptions |
| **Hallucinated APIs/packages** | unknown calls, invented packages, wrong imports | strict types, docs in context, verify packages exist |
| **Unknown constraint violated** | wrong library/layer/test type, passes tests | write constraints down; memory files |
| **Feature deletion to "fix"** | the error is gone and so is a core feature | re-verify required features after debug loops |
| **Demo-quality trap** | happy path wows; real users hit crashes, confusing states, no accessibility | test with real users and slow devices; polish is human work |
| **Test theater** | 95% coverage, assertions that check nothing; tests edited to pass | mutation tests, review test diffs first |
| **Coherent incorrectness** | a consistent, multi-file implementation of the wrong requirement | re-read the requirement first; plan review before execution |
| **Security over-confidence** | developers with AI were "more confident in the security of the code they wrote even when it was objectively less secure" | security checklist + SAST + tests |

## 3. Process failures

- **Skipping the human checkpoint to go faster:** "Engineers who skip the review to save time typically spend twice as long remediating the aftermath."
- **Specless delegation:** "Fix the login bug" → the agent fixes an imagined bug. Recovery: interview → spec → fresh session.
- **Spike promoted to production:** prototype shortcuts leak into shipped code and the spec becomes "a reverse-engineered description of decisions made under uncertainty".
- **Spec drift:** code changed, spec didn't — "the single most common failure mode in production SDD". Recovery: spec in the same PR; mandatory Learn step.
- **Cheap to build ≠ cheap to own:** at high throughput, people build things nobody asked for or clever heavy solutions, because "The old brake was 'that would take too long.'"
- **Big ball of mud at agent speed:** frictionless features accelerate architectural decay; recovery: name the pattern in prompts, fitness functions, hardening sprints.
- **Leading questions:** the model agrees with your premise ("fetch wonky responses").
- **Regeneration drift:** "rewrite it" regenerates the whole program and silently changes what worked (the second version looked "written by two different programmers"). Prefer in-place edits.
- **Unstable prompts:** the same prompt gives different, sometimes vulnerable code, and breaks after model updates; you can debug code, not reliably a prompt.
- **Over-trust drift:** check less, then skip your own review ("we don't exercise our own analytical and critical thinking skills as often").

## 4. Session and loop failures

- **Two steps back / whack-a-mole:** each fix breaks something else. Recovery: stop prompting, reproduce and understand the bug yourself, then give a precise fix request.
- **Flailing loop:** "an agent in a failing loop will often try more variations of the same wrong approach rather than escalating." Signs: three iterations failing for the same reason; ~30 iterations without convergence; repeated dependency rabbit holes. Recovery: interrupt; add the missing constraint; tell it to drop the library or simplify; `/clear` after two failed corrections.
- **Vibe debugging:** debugging AI code takes longer than writing it ("Spend more time debugging than if I wrote the code"). Recovery: write it yourself.
- **Context rot:** repeated mistakes, forgotten early constraints, a banned library reappears, hedging. Recovery: handoff file + fresh session; reinject constraints.
- **Compaction loss:** "a summary of a summary"; details dropped silently. Recovery: decisions in files, not chat.
- **Environment mismatch:** the agent can't run tests and opens a PR with failures. Recovery: environment parity, one `make check`.

## 5. Multi-agent failures

- **Error compounding and context poisoning** across handoffs.
- **Async coordination paradox:** more parallel agents, harder integration (refactor vs. new callers of the old version).
- **Environmental drift** between sandboxes.
- **Review flood:** five 500-line PRs on Monday morning.
- **Assumption mismatch between agent-made components** (date formats).
- **Runaway spend** (~15× chat tokens).

## 6. Team and system failures

- **Silent divergence** of agents across engineers; **tool fragmentation**; **trapped knowledge**.
- **Rubber stamping:** LGTM rates climb with PR volume — "a rubber stamp is not a safety net. It is the illusion of one."
- **Bot fatigue, ignored findings, AI overconfidence** in reviewers and risk scorers.
- **Review complacency:** an AI pass makes people stop reviewing peers.
- **Usage mistaken for readiness:** "84% of developers use or plan to use AI tools, but only a fraction trust the accuracy".
- **Skill atrophy:** the judgment needed to catch AI mistakes weakens first. → `junior-growth-with-ai.md`
- **Fleet fatigue and addiction:** shipping ten days of work in one day: "It’s a fast road to burnout." Cap streams.
- **Hidden agent damage** with write access: a misdirected agent "actively commits it and potentially even deploys it". Permissions → `working-with-agents.md` §7.
