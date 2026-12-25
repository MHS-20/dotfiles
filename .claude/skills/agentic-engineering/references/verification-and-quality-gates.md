# Verification and quality gates

Tests and checks as the agent's feedback loop and as the gate before a human looks; what to automate, in what order, and what automation can't check. Test design (unit vs. integration, mutation, property, characterization) → **testing**. CI/CD mechanics and deploy safety → **devops-sre**. SAST/secrets/supply-chain tooling → **security-audit**.

Format: **Rule** → *Why* →. Quotes are verbatim.

Contents: 1. Define verification before code · 2. The self-check loop · 3. Deterministic gates for agent output · 4. LLM review as a gate · 5. What automation can't check · 6. Adopting gates · 7. Disagreements and Apply lines

## 1. Define verification before code

- **Know which tests must pass and which criteria apply before asking for the implementation.**
- **Write tests first, or make them the agent's first task;** test results are the main correctness signal. "A well-written test with a clear failure message is worth far more to an agent than a vague manual description".
- **Make failures information-dense:** "Expected 200, got 500" gives the agent "almost nothing"; "Expected 200 with a body matching UserSchema, got 500 with body `{error: missing field email}`" tells it what to fix. "Test quality directly bounds how quickly an agent converges."
- **Validate behavior, never output strings:** the same prompt gives different results run to run, so check "Does the test suite pass?", not "does it look right?"
- **Tests-first loop:** describe behavior, have the agent write tests, review them, run them and watch them fail, then ask for the implementation; "The tests define what “done” looks like." "Never merge without a failing test first turning green."
- **Vet the tests rather than every line** when the agent generates a whole module from your examples — and run them: a spec with scenarios still produced code that failed 3 of 4 of its own tests.
- **Pin behavior before an optimization or refactor task:** add characterization assertions first "to ensure the agent doesn't optimize by changing behavior".
- **Green is the agent's done criterion:** "If tests aren't green, the agent's job isn't done."
- **Ask for evidence:** "ask Claude for evidence: the command it ran and its output, or the screenshot."

## 2. The self-check loop

- **Give the agent one command that runs the full local gate set** (lint, types, tests, build) and require it green before a commit or PR; put it in CLAUDE.md.
- **Let it drive the real app** (browser tool, end-to-end scenario) for UI work.
- **Make the agent's environment match a developer's;** with a tool missing, an agent opened a PR "that still had two failing tests".
- **Hook the gate to turn end:** a stop hook can send the agent back when checks fail (as of 2026-12, Claude Code).

## 3. Deterministic gates for agent output

A menu, not a to-do list: "Start where it actually hurts, and add layers as the stakes climb." A small internal tool needs secrets scanning and decent tests more than SBOMs; a public API needs contract gates first.

| Gate | Why it bites harder with agents |
|---|---|
| Formatter + linter in pre-commit and CI | style drifts "from one prompt and one session to the next" |
| Strict type check | "the highest-signal cheap gate you have for AI code" — catches invented methods and wrong arity |
| Tests (unit, integration, e2e) | the agent's observations and the regression lock |
| Mutation score on critical modules | catches tests that "assert almost nothing" |
| Property tests on pure logic | agents miss the empty list, negative number, Unicode, boundary |
| Dead code / unused deps (knip, vulture) | "agents leave a trail of abandoned work behind them" |
| SAST, secrets (pre-commit *and* CI), dependency and IaC scans | insecure training patterns; hardcoded keys "to get unblocked"; popular-but-stale packages |
| Architecture fitness functions | an agent "will reach across a boundary to make a single task simpler" |
| Contract diff (OpenAPI/Protobuf, consumer contracts) | agents "love to 'improve' signatures and response shapes" |
| Query gates (N+1 detector, EXPLAIN diff, >~20 queries per request) | naive queries "by reflex"; prod data shapes unseen |
| Performance/bundle budgets at today's level | "agents add code far more readily than they delete it" |
| Accessibility and i18n checks | frontend output misses labels, contrast, keyboard use; hardcodes English |
| PR size flag | agents produce 2,000-line PRs nobody can review |

- **Hard rails:** "No implementation advances to integration unless all applicable verification gates are green." On legacy code, forbid only *new* findings.
- **Every agent-drafted fix carries a regression test** that fails on the old code.
- **Re-check AI-computed numbers with an independent, readable script** (an AI tool reported a £13 billion customer LTV).
- **Turn every AI-introduced flaw into both a prompt rule and a lint rule** (MD5 instead of SHA-256, injectable SQL: "we updated our prompt templates to explicitly forbid these patterns and added linter rules to catch them").
- **Retest prompt templates after model upgrades;** "a prompt that works today may not work tomorrow when the model is updated".

## 4. LLM review as a gate

Depth on AI reviewers' limits → **code-review** `ai-reviews.md`.

- **Use it for what deterministic gates can't see:** spec conformance ("Did it slip in something the spec never asked for?"), architecture fit, test quality, privacy (new PII in logs), cost (fan-out queries, paid calls on hot paths), docs, leftovers.
- **Run it in a fresh context, with an adversarial brief, ideally a different model:** the authoring session "mostly agrees with itself"; "Find what is wrong with this change. Assume it has bugs." (Different model: "a rule of thumb rather than a proven result".)
- **Filter findings before fixing:** an adversarial reviewer "will find problems, even when they don't exist"; without filtering, the agent "obediently 'fixes' imaginary problems". Cap at two or three rounds and define "pass" first.
- **Start with one checklist reviewer tuned to your codebase** (conventions as concrete rules, past incidents, do-not-review paths, fixed output format, "If the PR is solid, say so and stop. Do not invent problems."); add specialist reviewers only where an area (usually security) earns it. Example → `examples/worked-examples.md` §5.
- **Layer it on deterministic checks, never instead of them:** in one test, three AI reviewers missed both performance bugs; LLMs are "weak at tracing how data flows across many files".

## 5. What automation can't check

- **Whether it's the right thing to build, and whether it matches intent.** That's the human review.
- **Requirements nobody wrote down:** AI tests take the written requirements "as the ultimate instructions to test against" and miss the exceptions. Humans own test scope, edge cases and acceptance; point human QA at changed flows and high-impact paths.
- **Real-world UX:** manual exploratory testing (Back button, odd sequences, slow devices) still finds what generated tests miss.
- **Production-only behavior:** deploy safety (flags, canaries, automated rollback) and observability → **devops-sre** `deployment-strategies-and-release-safety.md`, `observability.md`.

## 6. Adopting gates

- **Bottom-up:** tests + strict types + lint + secrets scanning as one blocking CI gate (~a week) → LLM review → risk routing → AI ops. "Routing changes to automerge before your gates are solid amounts to just shipping bugs faster."
- **Measure the gate system together:** PR cycle time, escape rate, revert rate, false-positive rate, human minutes per PR.
- **Watch for rot:** bot fatigue (comments resolved without reply), ignored findings (fail only on new high-severity ones), AI overconfidence ("Never let a confident machine be the only thing standing between a change and production").

## 7. Disagreements and Apply lines

| Debate | Apply |
|---|---|
| Same model reviews its own output vs. fresh context / different model | Self-review in the same session is a cheap first pass only; real review uses a fresh context, and for risky changes a different model plus a human. |
| AI writes tests vs. independent verification | Let the agent write tests from criteria you define; for critical logic, write or review the key assertions yourself. |
| Self-healing tests as a backstop | Disable auto-rewrite of assertions; healing locators is fine, healing expected values hides regressions. |
| Fail all findings vs. ratchet | Fail on new high-severity findings; burn down old ones on a schedule. |
