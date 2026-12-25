# Spec-driven development (specs written for agents)

When a spec is worth writing, what a spec for an agent contains, how to write it with the agent, the spec → plan → tasks artifacts, keeping specs in sync, brownfield specs, and SDD frameworks. Design docs and ADRs for humans → **design-decisions** (`templates/design-doc.md`, ADR template). Sizing tasks → `task-sizing-and-planning.md`.

Format: **Rule** → *Why* →. Quotes are verbatim.

Contents: 1. Why specs matter more with agents · 2. When to write one, when not · 3. What goes in it · 4. Writing it with the agent · 5. Artifacts: spec, plan, tasks · 6. Keeping specs alive · 7. Brownfield: spec islands and implicit contracts · 8. Frameworks · 9. Disagreements and Apply lines

## 1. Why specs matter more with agents

- **Agents resolve ambiguity silently.** On "Fix the login bug" the agent fixes whatever looks most like a login bug in its training data; "the agent doesn't know what it doesn't know about your context, and it won't ask."
- **Speed scales the damage:** "A developer working from a vague ticket might write 50 lines of misaligned code... An agent can produce 500 lines in the same time, all built on the same wrong assumption"; output from a vague prompt looks as confident as output from a precise one.
- **Early wrong assumptions compound:** the agent "has built subsequent decisions on top of its original assumption" (sync chosen where the system needs async). The spec fixes intent decisions so the agent only makes implementation decisions.
- **The failure mode is semantic, not syntactic:** "the code implements the wrong behavior, not broken behavior."
- **Writing the spec is how you find the open questions.** "add authentication to the admin panel" expands into mechanism, expiry, refresh, mid-session expiry, UI location, 401 vs 403, existing sessions, "stay logged in"; "That conversation costs minutes. Discovering the disagreement in code review costs hours."
- **Requirements failures predate AI:** Denver baggage, FBI Virtual Case File ("The FBI had only a vague idea of what it wanted"), HealthCare.gov.

## 2. When to write one, when not

- **Write a spec when** the agent will work more than ~30 minutes, the change touches a public interface or shared infrastructure, or constraints are non-obvious. Rule of thumb: "if you'd want a human teammate to ask you clarifying questions before starting, write a spec."
- **Skip it for** "rename this function", "add a docstring", genuinely trivial fixes; scale the spec with stakes ("a simple app... could be just a few pages"). A plan-mode conversation is enough for small tasks.
- **Don't spec what you're still exploring:** "SDD is an execution tool, not a discovery tool"; "if you can't write acceptance criteria, you're still exploring." Prototype first under real uncertainty (feasibility, product direction, cross-team disagreement, non-deterministic behavior), then *explore → specify → build*.
- **Never promote the spike:** "Don't promote this branch to production. Read the code, write a proper spec from what you learned, and start fresh in a new branch."
- **Economics:** "a spec that takes 20 minutes to write can easily prevent a correction cycle that takes 2 hours"; "A 15-minute spec is right-sized for most nontrivial features." (author's estimates)

## 3. What goes in it

- **Four headings beat the blank page:** Goal / Constraints / Acceptance Criteria / Out of Scope (plus Context for existing systems). No file paths or tech choices — those are the plan's. Template → `templates/agent-task-brief.md`.
- **A good spec makes the agent's decisions for it.** "Add a caching layer to improve performance" vs. node-cache, TTL 5 min, key = category ID, invalidate on `product.updated` within 1 s, hit/miss on dashboards, out of scope: distributed caching, warming.
- **Every acceptance criterion is independently testable;** "the feature works correctly" is noise.
- **For money, data, security or external integrations, include all four production criteria:** failure mode (write fails → UI restores saved state), concurrency (toggle doesn't affect queued notifications), observability (metric within 5% of baseline), rollback (flag off restores the old path within a minute, tested). Skip most for cosmetic or internal work.
- **Out of Scope stops "helpful" extras** (other endpoints, admin bypass, distributed limiting).
- **Add stop conditions** (ask before choosing between two architectural options, after 3 failed fixes of one test, on behavior contradicting the spec, before any data deletion or migration outside tests).
- **Separate functional from non-functional requirements and make both verifiable.**
- **Write it short and factual:** one to three pages for most features ("the agent's attention gets uneven across the document"); trim AI-padded specs of half-formed implementation detail.
- **EARS phrasing for testable rules:** "When a user toggles a notification preference, the system shall persist the change within 200 milliseconds and confirm the save via UI feedback."
- **Specs are never complete — humans still own scope and acceptance.** AI-generated tests only test what was written; last-minute feedback, sales asks or "a phone call from the CEO" never reach the spec.

## 4. Writing it with the agent

- **Have the agent interview you before drafting:** "Ask me as many questions as you need until you have enough detail to write a complete spec, then write the spec." Its default answers are a "sensible average" that rarely fits your system.
- **Then build in a fresh session:** "Once SPEC.md exists, start a fresh session to build from it".
- **Make it a cross-functional session** (PM, designer, engineer answering together) — "most spec failures are not technical but organizational". Review significant specs live, at design altitude (scope, goals, criteria — not function signatures).
- **Start from Plan Mode if you don't write specs yet:** use it on every non-trivial task, notice what you keep correcting, and capture those corrections in `spec.md` next time.

## 5. Artifacts: spec, plan, tasks

- **One folder per change** (`specs/001-notification-preferences/` with spec.md, plan.md, tasks.md, optional risks.md, rollback.md, adr.md), in the code repo, reviewed in the same PRs.
- **plan.md = Approach, Trade-offs, Files Affected, Sequencing,** generated with "Do not write any implementation code. Return only the plan for review." The trade-offs section is the one future readers need most. Review → `task-sizing-and-planning.md` §3.
- **tasks.md: each task fits one session and has a "Done when:" check,** ordered by real dependencies, independent tasks marked. → `task-sizing-and-planning.md`.
- **Optional files only when they pay:** risks.md for critical paths, rollback.md when hard to revert, adr.md for decisions that constrain the future (format → design-decisions).
- **Map acceptance criteria to tests in the PR description** so review becomes "does this implementation satisfy these acceptance criteria?"

## 6. Keeping specs alive

- **Two tiers work in practice:** a few living strategic docs (project rules/constitution, ADRs, system requirements) plus per-task specs that are archived after merge. Update a task spec for direct continuations; write a new one for follow-on work.
- **Spec changes ship in the same PR as the code (5–10 minutes);** "A PR that modifies a feature without touching its spec is a warning sign"; "A stale spec is worse than no spec".
- **Drift is "the single most common failure mode in production SDD"**; no framework removes it. Run the Learn step after every merge (`task-sizing-and-planning.md` §6).
- **Link, don't duplicate, the tracker:** ticket ID in the spec folder name, spec link in the ticket.
- **Spec-as-source (code regenerated from specs) isn't ready:** "no well-recognized tool implements spec-as-source effectively on larger codebases".

## 7. Brownfield: spec islands and implicit contracts

- **Spec only what you're about to change,** starting with high-churn × high-blast-radius modules and knowledge held by one person; deprioritize stable, well-tested code ("Specify it when you need to change it").
- **Write down the *why* the code can't show,** or the agent will "helpfully" consolidate two auth paths kept apart for compliance or add a sync call where async was chosen for performance.
- **Reverse-engineer intent with the agent, then validate it:** "Describe what this module appears to be designed to do... Do not suggest improvements." Give all files of the feature; the result may describe bugs and workarounds as intent; cross-check in a second session.
- **Protect implicit contracts:** run the tests first and add characterization tests if thin; add an "Observed Behaviors" / "Assumed Contracts" section; during plan review ask "What callers of this function exist in the codebase, and what behavior do they appear to depend on?" (the currency formatter parsed back into a float downstream). Characterization-test design → **testing**.

## 8. Frameworks

| Framework | Shape | Fits | Doesn't fit |
|---|---|---|---|
| Spec Kit | constitution + spec/plan/tasks per feature | medium/large greenfield features, GitHub-centric teams | quick legacy fixes, brownfield |
| OpenSpec | delta specs (ADDED/MODIFIED/REMOVED) per change, merged into a living spec library | long-lived codebases with many small changes | strict phase gates, deep greenfield modeling |
| BMAD | multi-persona PRD → architecture → stories; Quick Flow for small work | complex or regulated products needing audit trails | solo devs, quick fixes, speed-first work |

Source: AINSE ch. 7 (summer 2026; details dated). Choose by greenfield vs. brownfield and the ceremony your team will actually run ("whether the artifacts the framework produces would survive your next review week"); "The real failure mode here is spending two weeks comparing frameworks instead of starting." A plain `specs/` folder plus this skill's templates is a valid choice.

## 9. Disagreements and Apply lines

| Debate | Apply |
|---|---|
| Spec-anchored, always-living specs vs. most teams stay spec-first | Keep project-level docs living; archive per-task specs; update a task spec only for direct continuations. |
| Long specs in files vs. short prompts | Short instruction + pointer to a 1–3 page spec file. |
| Spec everything vs. prototype first | Prototype only when one of the four uncertainties is real; then the spike's lessons become the spec. |
| "If the review feels heavy, the spec is doing its job" | True for real features; if review is heavy for a trivial change, the process is too heavy for that task. |
| Regenerate modules from updated examples (CC2 ch. 13; spec-as-source) vs. regeneration silently breaks what worked | Regenerate only when the examples/tests are the full contract and run green before and after; otherwise edit in place. Martin: without intent stated two ways, AI-built systems are "doomed to spectacular failure". |
