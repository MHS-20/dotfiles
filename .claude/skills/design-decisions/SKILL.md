---
name: design-decisions
description: "Use when choosing between technical options (\"should we use X or Y\"), writing or reviewing a design doc, RFC or ADR, splitting or merging services, designing or changing an API contract, or planning a migration. Architecture level; for classes use object-design."
---

# Design Decisions

The standard in one sentence: **state the problem and the measurable goal first, compare at least two real options plus "do nothing" on the trade-offs that matter here, with numbers where they can be measured, spend effort in proportion to how hard the decision is to reverse, and write down why, so the decision can be checked, revisited and not re-argued.**

Bar: a strict senior reviewer at a top company. Production concerns are first-class, not appendix material: backward compatibility, rollout and rollback, failure modes, observability, cost, and performance with numbers. No dogma: every rule here has a "when not" or a stated disagreement.

## When this applies

- Writing or reviewing a design doc, RFC, ADR or architecture-shaped PR.
- *should we use X or Y?*, build vs buy, choosing a store, a style, sync vs async.
- Splitting, merging or drawing boundaries for modules, components or services; deciding who owns which data.
- Designing or changing an API contract, or planning a breaking change, migration or deprecation.
- A recurring production or organizational problem that patches haven't fixed.

Not for: class design, SOLID, GoF patterns, layers inside one service (**object-design**); sagas, distributed transactions, messaging semantics, retries (**distributed-systems**); tuning (**performance**); threat models and auth (**security-audit**); feature flags, canaries, CI/CD (**devops-sre**); facilitating the meeting and influencing people (**tech-lead-coach**); library SemVer for packages you publish (**open-source**).

## Core rules

1. **Problem before solution.** Write who has the problem, the evidence, and a measurable goal; agree on it before discussing options. Teams that can't agree "are usually solving different problems".
2. **Tie it to a business driver.** Cost, time to market, user satisfaction, or strategic position. Without one, the decision gets re-argued ("Groundhog Day") or shouldn't be made.
3. **Classify the door first.** Two-way doors get a quick decision; one-way doors (public contracts, data model, language, monolith ↔ services, cloud) get prototypes and a reversible first phase. Also weigh the blast radius of a later reversal.
4. **Design it twice.** Use at least two radically different options plus "do nothing", from a list that is mutually exclusive and collectively exhaustive (MECE).
5. **Untangle, then compare.** Find which dimensions are coupled (communication, consistency, coordination; *if X changes, must Y?*). Compare options in a table on the criteria that matter in this context, not every criterion that exists.
6. **Numbers where measurable, stated scales where not.** Use tail latency along the call chain, rate × cost, bandwidth, connections, $/month and engineer-weeks. Turn the critical qualitative ratings into measurements with a spike before committing to a one-way door.
7. **Few characteristics, measured and guarded.** Pick about three driving "-ilities", define each objectively, scope them per quantum, and protect the important-but-not-urgent ones with fitness functions. Aim for the "least worst" architecture.
8. **Boundaries follow axes of change and the domain.** No dependency cycles; depend toward stability; one writer per piece of data; the API contract is not the storage schema.
9. **Distribute only for a driver that needs it.** If the needs are maintainability, testability or deployability, try a modular monolith first; elasticity, fault isolation or differing characteristics justify separate deployables. Go service-based before fine-grained. Decide granularity with disintegrators vs integrators, not gut feel.
10. **Team structure is part of the design.** Conway's law: size each owned part to one team's cognitive load, and treat unexpected cross-team chatter as a boundary bug.
11. **APIs are contracts you can't recall.** Design from consumer goals, paginate and wrap responses from day one, write an explicit compatibility policy, decide versioning before launch, and evolve with expand → migrate → contract. All observable behavior counts as contract (Hyrum's Law).
12. **Learn before you commit.** Use throwaway prototypes for one specific question, tracer bullets for an end-to-end skeleton you keep, and an MVP for product assumptions. Never ship a prototype.
13. **Look for second-order effects and structure.** Ask where the bottleneck moves, who else reads the data, and whether you are fixing an event or the structure that produces it (incentives, budgets, decision rights).
14. **Decide, record, revisit.** Name the decider beforehand. Write an ADR in affirmative voice with consequences, compliance and a revisit trigger. Concede on two-way doors; supersede decisions rather than delete them; review outcomes after they bake.
15. **Production readiness is part of the design.** Every design states failure modes and fallbacks, timeouts from the SLA, rollout phases with health metrics, rollback (including data), observability, capacity at ~10×, and cost.

## Workflow

1. **Size the process.** Is this a two-way door inside one team? Then a PR note is enough. If the user explicitly asked for a design doc anyway, write a short one (about a page: problem, options, decision with its reason, how to reverse it) and open the reply with one line: "a PR note would have been enough here, because this is cheap to reverse". Otherwise use an ADR, or a design doc for multi-team or one-way decisions (`templates/`). Choose the review flow: prototype → doc, doc → wait, doc ∥ build, or build → record.
2. **Frame:** problem, evidence, business driver, capability requirements, life span, scale, glossary (`references/tradeoff-analysis.md` §2, `systems-thinking.md` §2).
3. **Pick the driving characteristics** and their measures (`architecture-characteristics.md`).
4. **Generate options**, including do-nothing; sketch boundaries and contracts for each (`modularity-and-boundaries.md`, `api-design.md`, `team-and-architecture.md`).
5. **Compare** in a table with numbers and risk; check second-order effects; decide what needs a spike (`tradeoff-analysis.md`, `reversibility-and-tracer-bullets.md`).
6. **Decide** with the named decider; reduce to a bottom line stakeholders can choose.
7. **Write it down** (ADR or design doc) with compatibility, rollout, rollback, failure modes, observability, cost, a compliance check and a revisit trigger.
8. **Review** with `checklists/design-review.md`; fix blockers before approving. In a review, lead with the verdict and the blockers; leave out what doesn't change the decision.
9. **After launch:** check the success metrics on the review date; supersede or confirm the ADR.

When reviewing someone else's design, run steps 2–8 as questions, raise blockers first, and give reasons with every objection ("You might create a bottleneck if…"). See `examples/worked-examples.md` §8.

## Disagreements map (each has an Apply line in the reference named)

| Debate | Where |
|---|---|
| Upfront design vs evolve / tracer bullets (BDUF vs ENUF vs YAGNI) | `reversibility-and-tracer-bullets.md` §3 |
| Deep modules vs fine-grained services; team-sized services | `team-and-architecture.md` §2; `modularity-and-boundaries.md` §4–5 |
| Component structure top-down vs emergent | `modularity-and-boundaries.md` §2 |
| ADR for every decision vs lightweight capture | `templates/adr.md` (end) |
| Quantitative vs qualitative trade-off analysis | `tradeoff-analysis.md` §5 |
| DRY/reuse vs duplication and decoupling | `modularity-and-boundaries.md` §7 |
| Standardization vs team autonomy | `team-and-architecture.md` §4 |
| "The database is a detail" vs data as an architectural concern | `modularity-and-boundaries.md` §6 |
| RFC/comment review vs targeted feedback questions | `checklists/design-review.md`; `systems-thinking.md` §6 |
| REST vs RPC vs GraphQL; DELETE idempotency; 403 vs 409/422; pagination; batch atomicity; lenient vs strict input | `api-design.md` (Disagreements table) |
| Prototype robustness vs MVP reliability | `reversibility-and-tracer-bullets.md` §5 |

## References (load on demand)

Open only what the task needs: usually one or two files, none when this file is enough. When a pointer names a section (§), find its heading with Grep and read only that part. Do the same in any other long file; read a short one whole.

| Topic | File |
|---|---|
| Framing, options, comparison tables, numbers and estimation, deciding, reasoning traps, build vs buy vs fork | `references/tradeoff-analysis.md` |
| "-ilities": what counts, finding them, keeping few, measuring, fitness functions, quanta, conflicts, style scorecard | `references/architecture-characteristics.md` |
| Axes of change, component principles, domain vs technical partitioning, monolith/service-based/microservices, granularity tables, data ownership, reuse, crossing boundaries | `references/modularity-and-boundaries.md` |
| Consumer goals, styles, resources/names/data, methods, errors, pagination, LROs, idempotency, contracts, compatibility, versioning, network efficiency, docs and API reviews | `references/api-design.md` |
| Problem framing, iceberg, second-order effects, decision structures, fallacies, modeling | `references/systems-thinking.md` |
| One-way/two-way doors, deferring details, how much design up front, prototypes, tracer bullets, MVPs, rollback and revisiting | `references/reversibility-and-tracer-bullets.md` |
| Conway's law, team cognitive load, fracture planes, hidden monoliths, team APIs, who decides | `references/team-and-architecture.md` |
| Catalog of decision mistakes with failure stories, fixes and when they're fine | `references/common-mistakes.md` |
| Design doc template + when not to write one | `templates/design-doc.md` |
| ADR template + ceremony vs speed | `templates/adr.md` |
| Design review checklist | `checklists/design-review.md` |
| Worked examples: design doc, ADR, trade-off table, API evolution, monolith vs services, doors, when not to doc, review comments | `examples/worked-examples.md` |

## Related skills

- **object-design** for the inside of a service: roles, SOLID, patterns, dependency rule (`boundaries-and-layers.md`).
- **code-quality** for everyday code rules; deep modules at function/class level.
- **refactoring** for executing extractions and large migrations safely.
- **testing** for contract tests and test strategy depth.
- **distributed-systems** for the mechanics behind a decision: sagas and compensation (`sagas-and-distributed-transactions.md`), consistency models (`transactions-and-consistency.md`), messaging and idempotency (`messaging-and-events.md`), retries and timeouts (`service-communication.md`), replication and partitioning, DB-split and strangler steps (`service-decomposition.md`), and `checklists/distributed-design-review.md` for designs with network calls.
- **performance**: requirements and budgets, napkin numbers, measuring percentiles (`references/latency-budgets-and-compounding.md`, `measuring-and-percentiles.md`). **security-audit**: threat model and security review of designs (`references/threat-modeling.md`, `checklists/threat-model-review.md`), API authN/Z and signing mechanics (`references/api-security.md`, `authentication.md`). **devops-sre**: rollout, rollback and flag mechanics (`references/deployment-strategies-and-release-safety.md`), SLOs (`references/slos-and-error-budgets.md`), production readiness (`checklists/production-readiness.md`), platform teams (`references/platform-and-cluster-operations.md`). **tech-lead-coach**: facilitating the design review and holding a decision (`references/running-design-discussions.md`), roadmap and debt (`references/technical-direction.md`).
- **open-source** `references/maintaining-a-project.md` §5 for SemVer and compatibility promises of published libraries.
- **code-review** for PR-level review mechanics and comment writing.
- **agentic-engineering**: specs written for coding agents (`references/spec-driven-development.md`, `templates/agent-task-brief.md`); this skill keeps design docs and ADRs.
