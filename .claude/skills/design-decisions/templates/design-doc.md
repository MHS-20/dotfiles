# Design doc template

Use for a non-trivial change: a new system or service, a cross-team contract, a one-way-door decision, or work that many people need to understand before it starts. **Delete sections that don't apply** and keep it as short as the decision allows. For a single decision with few stakeholders, write an ADR instead (`adr.md`). For a one-pager, use only §1–4 + §7 (the "top-down elaboration" form).

Sources for the structure: [SEG ch. 10; SWEG ch. 15; CCo ch. 3; LST ch. 7–8, 10; PP Topic 45]. Why each section exists is in the comment under it; delete the comments when writing.

---

# <Title: what changes, in plain words>

**Author(s):** · **Reviewers (by role):** · **Decider:** <one named person or group, set before review> · **Status:** draft / in review / approved / superseded by <link> · **Last updated:** <date>

**Review flow:** prototype → doc → build / doc → wait → build / doc → build while awaiting feedback / build → doc (record only)
<!-- Pick explicitly. Many unknowns: prototype first. Many dependent teams: wait for feedback. Few expected questions: build in parallel. [SWEG ch. 15] -->

## 1. Summary
<!-- One paragraph: the problem, the proposal, the main trade-off accepted. Readers who stop here should know what is being decided. [LST ch. 7 TDE] -->

## 2. Why: problem and goals
- **Problem:** what is wrong or missing, for whom, with evidence (metrics, incidents, user reports).
- **Why now:** what changes if we wait a quarter. Include "do nothing" as a real option in §5.
- **Goals:** measurable outcomes, e.g. *p99 checkout latency < 300 ms at 2× current peak*, *add a payment method in ≤ 3 days instead of ~1 month*.
- **Non-goals:** what this explicitly does not try to do.
<!-- Agree on the problem before the solution; groups that can't agree are "usually solving different problems". A WHY is not "a world-class solution" (that's a WHAT) and not "save money" unless that is the system's purpose. [LST ch. 7, 10; SWEG ch. 15] -->

## 3. Context and constraints
- Current system and data flow (link diagrams, don't paste them).
- **Capability requirements** the solution must meet: latency, consistency, availability, data residency, "double charging is unacceptable", limits on cost.
- Assumptions, each marked *verified* or *unverified*.
- Glossary of the domain terms used. One word per concept, e.g. user vs customer vs subscriber.
<!-- Capability requirements stated before solutions remove "solutions bias" and let options be compared. [SWEG ch. 15; PP Topic 45; LST ch. 8] -->

## 4. Proposal
- Building blocks and their responsibilities; what each may and may not call.
- Data model and **data ownership** (which component is the only writer of each piece of data).
- Interfaces and contracts: APIs, events, schemas. Note which become one-way doors once published.
- How it meets each goal in §2 and each capability requirement in §3, with **estimates and numbers**.
<!-- Major building blocks, communication rules, data design with justification, business rules with architectural impact. [CCo ch. 3] -->

## 5. Alternatives considered
| Option | How it works (1 line) | Pros | Cons | Why not chosen |
|---|---|---|---|---|
| Do nothing | | | | |
| A (proposed) | | | | |
| B | | | | |
<!-- At least two real alternatives, radically different if possible; "design it twice". The best docs "cover alternative designs, denoting their strong and weak points". [PoSD ch. 11; SEG ch. 10; CCo ch. 3] Full method: references/tradeoff-analysis.md. -->

## 6. Cross-cutting concerns
<!-- Cover each or write "N/A because …". Checklist: checklists/design-review.md. -->
- **Compatibility and migration:** who consumes what changes; the backward-compatible path; dual-write/read or adapter; deprecation timeline.
- **Rollout:** phases, health metrics per phase, "time to bake", owner. (Mechanics → devops-sre `references/deployment-strategies-and-release-safety.md`, `checklists/release-change-review.md`.)
- **Rollback:** how to undo each phase, especially data and schema changes.
- **Failure modes:** what happens when each dependency is slow, down or wrong; blast radius; degraded mode.
- **Observability:** the metrics, logs and alerts that show it works and show it failing.
- **Security and privacy:** threat-model delta, data classification, authn/z changes. (Depth → security-audit `templates/threat-model.md`.)
- **Performance and capacity:** expected load (current and 10×), resource estimates, budgets.
- **Cost:** infra $/month at current and projected load, plus engineering time to build and to run.
- **Operability:** on-call impact, runbooks, who owns it after launch.
<!-- Google's templates force security, i18n, storage and privacy review by domain experts. [SEG ch. 10] Resource estimates for nominal and extreme cases; explicit scalability assumption, even "not expected to grow". [CCo ch. 3] Rollout/rollback/pre-mortem. [SWEG ch. 15] -->

## 7. Risks, unknowns and how we'll learn
| Risk / unknown | Likelihood · impact | How we'll reduce it (prototype, spike, staged rollout) | Signal we're wrong |
|---|---|---|---|
<!-- "What are you most unsure about? How will you monitor these risks…?" Pre-mortem: if this fails, why? [LST ch. 7; SWEG ch. 15] -->

## 8. Plan and estimate
- Milestones with what is usable after each one (tracer bullets, not layers).
- Honest estimate with its uncertainty (e.g. *~3 months for the first iteration, not yet sized*).
<!-- [LST ch. 7 TDE "WHEN"; PP Topic 12] -->

## 9. Success measures and review date
- The metrics from §2, how they'll be measured, and when (date) the team will check them and revisit this doc.
<!-- "Extend the feedback… past the decision-made point"; review the doc before launch to confirm the goals still hold. [LST ch. 8; SEG ch. 10] -->

## 10. Open questions for reviewers
<!-- Ask specific questions, not "any feedback?": "What am I missing?", "Is what I'm saying factually correct?", "What is the point, as you understood it?", "Does the conclusion make sense to you?" Name the impacted teams and the person who funds it as reviewers. [LST ch. 8] -->

---

## When NOT to write a design doc
- **Two-way door with a small blast radius:** a PR description or a short ADR is enough. [SWEG ch. 25]
- **Short-lived code** (weeks to months), or a small team deeply experienced in this domain: low detail, low formality. [CCo ch. 5; SEG ch. 1]
- **The question can be answered faster by a prototype.** Prototype first, then write up what you learned. [SWEG ch. 15]
- **Lighter capture works:** a decision paragraph in the module header, a wiki page, an e-mail summary of "what was decided", a whiteboard photo. [CCo ch. 5]
- **Don't write one after the fact as a tick-box** to satisfy process. If you must document a built system, call it a record, not a request for comments. [SWEG ch. 15]
- **Don't let polish crowd out exploring alternatives.** Aim for roughly "80 percent of the design effort… exploring numerous design alternatives and 20 percent… less polished documentation". [CCo ch. 5]
