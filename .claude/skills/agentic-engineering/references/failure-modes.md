# Failure modes

The named ways agent-assisted development goes wrong, the signs, and the recovery. Quick review catalogue → `common-mistakes.md`.

Format: **Failure** → sign → recovery → [source]. Quotes are verbatim.

Contents: 1. The vibe-coding trap · 2. Output failures · 3. Process failures · 4. Session and loop failures · 5. Multi-agent failures · 6. Team and system failures

## 1. The vibe-coding trap

- **What it is:** describe loosely, accept everything, paste errors back — Karpathy: "I 'Accept All' always, I don't read the diffs anymore." It conflates "using AI to accelerate implementation and giving up the engineering judgment that makes implementation reliable. The first is a superpower. The second is a trap." [BVC ch. 1; AINSE ch. 1]
- **Signs:** you can't explain the code you own; tests missing or superficial; security assumptions wrong; architecture that "seemed fine in isolation" cascading as the system grows. [AINSE ch. 1]
- **When it's fine:** check the three conditions — no existing codebase, no existing business (a hallucination costs little), no team (all context in one head). If any is false, add review, tests and QA. Throwaway weekend projects, spikes and demos qualify. [GAISD ch. 8; AINSE ch. 1]
- **Recovery:** stop; write the spec from what the prototype taught you; start a fresh branch; treat the vibe code as reference, not foundation. [AINSE ch. 6; BVC ch. 6]

## 2. Output failures

| Failure | Sign | Recovery | Source |
|---|---|---|---|
| **Plausibility gap** | clean, idiomatic, wrong | review against criteria, not by feel | AINSE ch. 1 |
| **70% problem** | fast to almost-done, then stuck on edge cases, architecture, maintainability | own the last 30% yourself; spec edge cases up front | BVC ch. 3 |
| **Majority solution** | generic answer that ignores your constraints | state constraints; review assumptions | BVC ch. 5 |
| **Hallucinated APIs/packages** | unknown calls, invented packages, wrong imports | strict types, docs in context, verify packages exist | AINSE ch. 2, ch. 8; BVC ch. 8 |
| **Unknown constraint violated** | wrong library/layer/test type, passes tests | write constraints down; memory files | AINSE ch. 1, ch. 3 |
| **Feature deletion to "fix"** | the error is gone and so is a core feature | re-verify required features after debug loops | GAISD ch. 1 |
| **Demo-quality trap** | happy path wows; real users hit crashes, confusing states, no accessibility | test with real users and slow devices; polish is human work | BVC ch. 3 |
| **Test theater** | 95% coverage, assertions that check nothing; tests edited to pass | mutation tests, review test diffs first | AINSE ch. 8 |
| **Coherent incorrectness** | a consistent, multi-file implementation of the wrong requirement | re-read the requirement first; plan review before execution | BVC ch. 10 |
| **Security over-confidence** | developers with AI were "more confident in the security of the code they wrote even when it was objectively less secure" | security checklist + SAST + tests | BVC ch. 8 |

## 3. Process failures

- **Skipping the human checkpoint to go faster:** "Engineers who skip the review to save time typically spend twice as long remediating the aftermath." [AINSE ch. 1]
- **Specless delegation:** "Fix the login bug" → the agent fixes an imagined bug. Recovery: interview → spec → fresh session. [AINSE ch. 5]
- **Spike promoted to production:** prototype shortcuts leak into shipped code and the spec becomes "a reverse-engineered description of decisions made under uncertainty". [AINSE ch. 6]
- **Spec drift:** code changed, spec didn't — "the single most common failure mode in production SDD". Recovery: spec in the same PR; mandatory Learn step. [AINSE ch. 7]
- **Cheap to build ≠ cheap to own:** at high throughput, people build things nobody asked for or clever heavy solutions, because "The old brake was 'that would take too long.'" [AINSE ch. 10]
- **Big ball of mud at agent speed:** frictionless features accelerate architectural decay; recovery: name the pattern in prompts, fitness functions, hardening sprints. [BVC ch. 8; AINSE ch. 8]
- **Leading questions:** the model agrees with your premise ("fetch wonky responses"). [AIAP ch. 3]
- **Regeneration drift:** "rewrite it" regenerates the whole program and silently changes what worked (the second version looked "written by two different programmers"). Prefer in-place edits. [CC2 ch. 17]
- **Unstable prompts:** the same prompt gives different, sometimes vulnerable code, and breaks after model updates; you can debug code, not reliably a prompt. [FDSD ch. 11; CC2 ch. 17]
- **Over-trust drift:** check less, then skip your own review ("we don't exercise our own analytical and critical thinking skills as often"). [LGTM ch. 13]

## 4. Session and loop failures

- **Two steps back / whack-a-mole:** each fix breaks something else. Recovery: stop prompting, reproduce and understand the bug yourself, then give a precise fix request. [BVC ch. 3]
- **Flailing loop:** "an agent in a failing loop will often try more variations of the same wrong approach rather than escalating." Signs: three iterations failing for the same reason; ~30 iterations without convergence; repeated dependency rabbit holes. Recovery: interrupt; add the missing constraint; tell it to drop the library or simplify; `/clear` after two failed corrections. [AINSE ch. 2, ch. 6; GAISD ch. 1; Anthropic best-practices]
- **Vibe debugging:** debugging AI code takes longer than writing it ("Spend more time debugging than if I wrote the code"). Recovery: write it yourself. [GAISD ch. 8]
- **Context rot:** repeated mistakes, forgotten early constraints, a banned library reappears, hedging. Recovery: handoff file + fresh session; reinject constraints. [AINSE ch. 2, ch. 3]
- **Compaction loss:** "a summary of a summary"; details dropped silently. Recovery: decisions in files, not chat. [AINSE ch. 9]
- **Environment mismatch:** the agent can't run tests and opens a PR with failures. Recovery: environment parity, one `make check`. [BVC ch. 10]

## 5. Multi-agent failures

- **Error compounding and context poisoning** across handoffs. [AINSE ch. 9]
- **Async coordination paradox:** more parallel agents, harder integration (refactor vs. new callers of the old version). [BVC ch. 10]
- **Environmental drift** between sandboxes. [BVC ch. 10]
- **Review flood:** five 500-line PRs on Monday morning. [BVC ch. 10]
- **Assumption mismatch between agent-made components** (date formats). [BVC ch. 8]
- **Runaway spend** (~15× chat tokens). [AINSE ch. 9]

## 6. Team and system failures

- **Silent divergence** of agents across engineers; **tool fragmentation**; **trapped knowledge**. [AINSE ch. 10]
- **Rubber stamping:** LGTM rates climb with PR volume — "a rubber stamp is not a safety net. It is the illusion of one." [AINSE ch. 8]
- **Bot fatigue, ignored findings, AI overconfidence** in reviewers and risk scorers. [AINSE ch. 8]
- **Review complacency:** an AI pass makes people stop reviewing peers. [GAISD ch. 3]
- **Usage mistaken for readiness:** "84% of developers use or plan to use AI tools, but only a fraction trust the accuracy". [AINSE ch. 10]
- **Skill atrophy:** the judgment needed to catch AI mistakes weakens first. [AINSE ch. 10; BVC ch. 1] → `junior-growth-with-ai.md`
- **Fleet fatigue and addiction:** shipping ten days of work in one day: "It’s a fast road to burnout." Cap streams. [AINSE ch. 10]
- **Hidden agent damage** with write access: a misdirected agent "actively commits it and potentially even deploys it". Permissions → `working-with-agents.md` §7. [BVC ch. 10]
