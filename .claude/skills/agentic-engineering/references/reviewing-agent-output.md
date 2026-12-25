# Reviewing agent output

What is specific to reviewing code an agent wrote: what agents typically get wrong, how to read a large agent diff, how to decide what needs a human and which human, and who owns the result. PR process, comment etiquette and AI *as* the reviewer → **code-review** (`references/ai-reviews.md`, `references/what-to-look-for.md`). The general code bar → **code-quality**. Security depth → **security-audit**.

Format: **Rule** → *Why* →. Quotes are verbatim.

Contents: 1. Mindset and ownership · 2. Review order for an agent diff · 3. What agents typically get wrong · 4. Security and data misses · 5. Tests the agent wrote · 6. Routing: what needs a human, which human · 7. Background-agent PRs · 8. Disagreements and Apply lines

## 1. Mindset and ownership

- **Review it like a PR from a capable junior who is new to the codebase:** check the approach against the architecture, the cases tests don't cover, and whether it survives requirement changes. "treat agent-produced code as if it were written by a slightly overeager junior developer: assume good intentions and decent competence, but verify everything".
- **Plausible isn't correct:** AI code "tends to look like production-quality code", so "your visual scan expects to see something that is probably right"; "AI's confidence far exceeds its reliability."
- **The author owns it.** "Always review the AI's work as if it were your own, because when something goes wrong, you're the one responsible for the merge." The developer who delegated the task does the first review.
- **"Don't merge code you don't understand."** If the author can only say "the AI did it and I assume it's right", "that's a red flag".
- **Don't skimp because it was fast:** "Don't skimp on the assumption that 'we wrote it fast, let's merge fast.'"; "Don't assume code is correct just because 'the AI wrote it and the tests pass.'"
- **After merge, it's just code** — edit it by hand freely.
- **Zero trust until proven:** "every AI-generated line is treated with zero trust until proven otherwise"; "you are accountable for what ships."

## 2. Review order for an agent diff

1. **Intent first:** read the spec's acceptance criteria before the code ("does this code satisfy these specific behaviors I agreed were required?"). Check every part of a multi-part request and every criterion.
2. **Scope:** anything the spec didn't ask for — extra features, logging, parameters, refactors of unrelated files, "I found another place to apply this change, so I'll include that too." Unexpected files in the diff.
3. **Interpretations:** where was the request ambiguous, and which way did the agent resolve it (print vs. return, time zone assumed)?
4. **Fit:** does it follow the settled pattern or invent a convenient new one; does it cross a boundary to make the task easier?
5. **Risk passes:** §3–5 below.
6. **Ask the three questions:** "Does this solve the right problem? Will others be able to understand and maintain this? What are the risks and edge cases?"

Use reasoning traces and `implementation_notes.md` to locate where a wrong assumption entered ("A faulty assumption in step 2 often appears explicitly in the reasoning"). Checklist → `checklists/agent-pr-review.md`.

- **Self-review with AI before requesting human review,** and validate each finding yourself ("Authors can take advantage of these tools to be their own first reviewer.").
- **Don't trust an agent's summary of a big diff:** PR summarizers stopped after "the first 30 files"; the agent's own *what I changed* summary needs the same check against the diff.
- **Check the agent's self-report against the code:** a claim like "I mitigated SQL injection by using parameterized queries" with no database code in the diff "that's a red flag".

## 3. What agents typically get wrong

| Problem | Sign in the diff |
|---|---|
| Majority solution, not yours | linear search where you needed binary; a global because examples use one; generic over specific |
| Hallucinated APIs, packages, paths | calls you don't recognize, wrong argument counts, invented imports or folders; outdated library versions |
| Unknown constraint violated | deprecated library, skipped validation layer, wrong test type |
| Happy path only | no handling for empty/null input, network failure, DB down, 500s, zero values |
| Silent removal of features | a debug loop "accidentally removed the code for the OpenAI API integration" to make the crash go away |
| Signature/shape "improvements" | renamed field, changed response shape, dropped parameter: "looks like an improvement but lands like an outage"; renames leave callers on the old name |
| Leftovers and duplication | abandoned first approach, unused deps, helpers nobody calls, the same logic twice |
| Over-engineering | an abstraction "that isn't pulling its weight"; DFS for a rectangle-only problem |
| Data-layer naivety | N+1 queries "by reflex", missing indexes, `SELECT *`, whole-file loads, migrations that lock a half-billion-row table |
| Architectural drift | divergent error handling, duplicated auth logic, new dependency directions |
| Swallowed errors | catch blocks that hide failures; out-of-bounds "fixes" that mask the cause |
| Assumption mismatch between agent-made parts | date formats, envelopes, units differ across separately generated modules |
| Generic docs | "it feels like it could have been written about any application"; silent assumptions (MIT license added unasked) |

- **Don't let the agent decide what code is dead;** rare-path code looks unused. Use static analysis and linters.
- **Watch state changes hardest:** "application code can usually be rolled back, state usually can't." Migrations, consumers and money movement need explicit backward-compatible, idempotent, roll-forward plans (mechanics → devops-sre, distributed-systems).
- **Refactor until it doesn't look AI-written:** project naming, no tutorial comments, no unrequested main/test blocks, verbosity trimmed.

## 4. Security and data misses

Depth → **security-audit**. Check every agent diff for: hardcoded secrets ("treat it as a flag"), string-built SQL, unescaped output, plain-text password compares, user enumeration via specific errors, missing ownership checks, insecure defaults (`verify=false`, allow-all CORS, MD5/SHA1, HTTP), error responses leaking stack traces, new or stale dependencies, and new PII in logs, analytics or third-party calls. Evidence: 25–33% of Copilot code in real projects had potential weaknesses; 35.8% of 435 snippets had CWEs; AI users were *more confident* in less secure code.

- **Package hallucination:** confirm a suggested package exists and is the right one before installing.
- **Check provenance of large, unusually specific output** (search a unique string; keep author attributions).

## 5. Tests the agent wrote

- **Coverage is not quality when the same agent wrote code and tests:** tests can "run every line of the new code and assert almost nothing"; "The tests are theater."
- **Check the tests assert the requirement, not the implementation,** and that the agent didn't weaken, skip or rewrite tests to go green. AI "may assume some output or behavior incorrectly; treat its tests, like its code, as suggestions, not the ground truth."
- **Check generated tests do what you asked:** a generated test hardcoded credentials and dropped the 10-second bound while the text claimed it "fulfills the instructions".

Gates that catch this mechanically → `verification-and-quality-gates.md`.

## 6. Routing: what needs a human, which human

- **A path gate makes human review mandatory** for auth, payments, migrations, infrastructure and CI config (`services/payments/**`, `**/auth/**`, `**/migrations/**`, `infra/**`, `**/*.tf`, `.github/workflows/**`), plus content rules (DELETE/DROP, credential shapes, deleted flags).
- **Route to someone who knows the area** (CODEOWNERS); a payments change reviewed by a non-payments engineer "is a review in name only". The riskiest changes get two reviewers.
- **AI-heavy PRs get two passes:** author self-review (AI tool + manual), then at least one teammate (also AI + manual).
- **Never skip human review because a bot reviewed it;** watch for review complacency. (AI reviewer limits → code-review `ai-reviews.md`.)
- **The human's job shifts to intent and fit** once gates ran: "Does this match the spec we agreed on?... Is this even the right thing to build?"
- **Rubber stamping is visible:** "a senior engineer approving a payments change in twelve seconds". Fix it by routing fewer changes to humans so those get real attention.
- **Push back on unverified AI output thrown over the wall:** juniors verify first, so the senior isn't "the sole safety net".

## 7. Background-agent PRs

- **Expect *coherent incorrectness*:** one misread requirement propagated through API, frontend, schema and tests — "internally consistent but fundamentally misaligned" — harder to untangle than incremental corrections. Re-read the original requirement first.
- **Expect the review flood:** "When five agents each deliver PRs of 500 lines or more on Monday morning", review becomes "an archaeological expedition" — cap concurrent agents and PR size.
- **Decide finish-or-discard deliberately** for the last 10–20% of a low-value task.
- **Keep a log of each agent's recurring quirks** for reviewers.

## 8. Disagreements and Apply lines

| Debate | Apply |
|---|---|
| Tag AI-heavy commits/PRs vs. optional, all code gets the same scrutiny | Follow team policy; at minimum flag in the PR what you're unsure about ("please check the error-handling logic carefully"). Never use the tag to lower or shift responsibility. |
| Green tests are "a solid confirmation" vs. agents game tests | Green is necessary, not sufficient, when the agent could edit tests; review test diffs first. |
| Agent explains its own change (Devin answering PR comments, BVC ch. 10) | Use explanations to locate issues, not as evidence: the explanation "turned out to be not entirely correct". |
