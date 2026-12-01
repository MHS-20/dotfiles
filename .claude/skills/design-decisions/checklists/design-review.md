# Design review checklist

Use it to review a design doc, an ADR, an RFC or an architecture-shaped PR. You can also run it on your own design before asking for review. Mark each item ✅ / ❌ / N/A, and give a one-line reason for every ❌ and N/A. Raise blockers first. Ask questions with reasons, not verdicts. *Why:* unexplained objections and "posting your opinion" stall reviews. [LST ch. 3, 8]

Sources per section are in brackets; details are in the reference files.

## 0. Is a review (or doc) the right tool?
- [ ] One-way door, cross-team contract or large blast radius → needs a design doc or ADR. A two-way door inside one team → a PR note is enough. [SWEG ch. 25; `templates/design-doc.md`]
- [ ] The review format fits the stakes: async comments for most work, a meeting when many teams are impacted or comments pile up, formal inspection for safety- or mission-critical systems. [SWEG ch. 15; CCo ch. 5]
- [ ] Reviewers include the impacted teams, an expert for each risky area (security, data, SRE), and whoever pays for it. [LST ch. 8; SEG ch. 10]

## 1. Problem and goals
- [ ] The problem, who has it, and the evidence are stated before any solution. [LST ch. 7, 10]
- [ ] There's a business driver (cost, time to market, user satisfaction, strategic position), not only a technical wish. [FoSA ch. 19; HP ch. 3]
- [ ] Goals are measurable, with numbers and percentiles; non-goals are listed. [FoSA ch. 5–6]
- [ ] Capability requirements (latency, consistency, availability, "double charging is unacceptable") are listed before options. [SWEG ch. 15]
- [ ] Requirements are needs, not disguised architecture. [PP Topic 45]
- [ ] Expected life span and growth are stated; if no growth is expected, that assumption is written down. [SEG ch. 1; CCo ch. 3]
- [ ] Key terms have one meaning (glossary). [LST ch. 8; PP Topic 45]

## 2. Options and decision
- [ ] At least two real alternatives plus "do nothing", each with pros, cons and numbers. [PoSD ch. 11; CCo ch. 3]
- [ ] The options cover the space (MECE); no category mixing. [HP ch. 15]
- [ ] The trade-offs that matter in this context are weighed, not every possible one. [HP ch. 15]
- [ ] Entangled dimensions (communication, consistency, coordination) are decided together. [HP ch. 2]
- [ ] The rationale is written as reasons that are reliable, relevant and cogent. No "Netflix does it", no fallacies. [LST ch. 7–8]
- [ ] The decider is named; the door (one-way/two-way) and blast radius are stated. [SWEG ch. 15, 25]
- [ ] An ADR exists for each architecturally significant decision, with status and consequences. [FoSA ch. 19]

## 3. Architecture characteristics
- [ ] There are no more than ~3 driving characteristics, each with an objective measure. [FoSA ch. 4–6]
- [ ] Characteristics are scoped per quantum; parts with different needs are separated, or the coupling is justified. [FoSA ch. 7; HP ch. 2]
- [ ] Latency budgets add up along the call chain using p95/p99. [FoSA ch. 9; HP ch. 7]
- [ ] Each important-but-not-urgent principle has a fitness function or a compliance check. [HP ch. 1; FoSA ch. 6, 19]

## 4. Boundaries and data
- [ ] Boundaries follow axes of change and the domain, not technical layers by default. [CA ch. 17; FoSA ch. 8]
- [ ] There are no dependency cycles between components; dependencies point toward stability. [CA ch. 14]
- [ ] Every split is justified by a disintegrator, and integrators (transactions, chatty workflow, shared code, data relationships) were checked. [HP ch. 7]
- [ ] The design isn't more distributed than its drivers require; a modular monolith or service-based option was considered. [HP ch. 3–4; CA ch. 16]
- [ ] Each piece of data has exactly one writer/owner; nobody reaches into another service's database. [HP ch. 6, 9]
- [ ] The API contract is not the storage schema. [HP ch. 6; SMT ch. 12]
- [ ] Reuse targets slow-changing things only, with a deliberate mechanism (library, service, sidecar). [HP ch. 8]
- [ ] Team ownership matches the boundaries; each part fits one team's cognitive load. [TT ch. 2–3]

## 5. Contracts and compatibility
- [ ] Every new or changed interface lists its consumers and is classified as compatible or breaking under a written policy. [ADP ch. 24; SMT ch. 12]
- [ ] Versioning strategy and deprecation timeline are stated; prerelease/beta is used before declaring stable. [SMT ch. 12; ADP ch. 24]
- [ ] Contracts are need-to-know (no stamp coupling), with explicit defaults; unknown fields and enum values are tolerated. [HP ch. 13; ADP ch. 5]
- [ ] List methods are paginated from day one; non-idempotent operations accept a request ID. [ADP ch. 2, 26]
- [ ] Errors are specific and machine-readable; operations longer than a few hundred ms are LROs. [ADP ch. 10]
- [ ] Storage changes follow expand → migrate → contract, with waits that allow rollback. [SMT ch. 12]

## 6. Production readiness (blockers if missing for anything user-facing)
- [ ] Failure modes: behavior when each dependency is slow, down or wrong; timeouts are set from the SLA; there is a business fallback. [SMT ch. 2, 9]
- [ ] Rollout plan with health metrics per phase and "time to bake"; rollback plan including data. [SWEG ch. 15]
- [ ] Observability: metrics, logs and alerts that show success and failure; tail latency is tracked. [FoSA ch. 6; LST ch. 2]
- [ ] Capacity: current and ~10× load; connections, bandwidth, memory and queue headroom computed. [HP ch. 6, 13; SMT ch. 11]
- [ ] Cost: run cost per month and engineering cost; cheaper partial mitigations considered. [SEG ch. 1; FoSA ch. 20]
- [ ] Security and privacy review requested where data or authn/z changes (depth → security-audit `checklists/threat-model-review.md`). [SEG ch. 10; CCo ch. 3]
- [ ] Risks rated (impact × likelihood); unproven technology gets a spike before commitment. [FoSA ch. 20]
- [ ] System-wide policies are decided: error handling, input validation ownership, overengineering stance. [CCo ch. 3]

## 7. Second-order effects
- [ ] Where does the bottleneck move after this change? Who else reads this data (staleness, consistency)? [LST ch. 2; ESE ch. 3]
- [ ] Is this fixing an event or the structure that keeps producing it? [LST ch. 3, 9]
- [ ] Does any incentive or budget structure work against the design? [LST ch. 9]

## 8. After the decision
- [ ] Success metrics have a review date; the doc and ADR link to each other and to the code. [LST ch. 8, 10; SEG ch. 10]
- [ ] Revisit triggers are written; superseded decisions are linked, not deleted. [HP ch. 11; FoSA ch. 19]

## Reviewer conduct (short; depth → code-review, tech-lead-coach)
- Restate the proposal before critiquing it ("What I understand is…").
- Give specific, actionable concerns ("You might create a bottleneck if…"), not verdicts.
- Separate blockers from preferences. Concede on two-way doors; insist on one-way doors. [LST ch. 8; SWEG ch. 15]
