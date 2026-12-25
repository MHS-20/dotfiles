# Design review checklist

Use it to review a design doc, an ADR, an RFC or an architecture-shaped PR. You can also run it on your own design before asking for review. Mark each item ✅ / ❌ / N/A, and give a one-line reason for every ❌ and N/A. Raise blockers first. Ask questions with reasons, not verdicts. *Why:* unexplained objections and "posting your opinion" stall reviews.

Sources per section are in brackets; details are in the reference files.

## 0. Is a review (or doc) the right tool?
- [ ] One-way door, cross-team contract or large blast radius → needs a design doc or ADR. A two-way door inside one team → a PR note is enough.
- [ ] The review format fits the stakes: async comments for most work, a meeting when many teams are impacted or comments pile up, formal inspection for safety- or mission-critical systems.
- [ ] Reviewers include the impacted teams, an expert for each risky area (security, data, SRE), and whoever pays for it.

## 1. Problem and goals
- [ ] The problem, who has it, and the evidence are stated before any solution.
- [ ] There's a business driver (cost, time to market, user satisfaction, strategic position), not only a technical wish.
- [ ] Goals are measurable, with numbers and percentiles; non-goals are listed.
- [ ] Capability requirements (latency, consistency, availability, "double charging is unacceptable") are listed before options.
- [ ] Requirements are needs, not disguised architecture.
- [ ] Expected life span and growth are stated; if no growth is expected, that assumption is written down.
- [ ] Key terms have one meaning (glossary).

## 2. Options and decision
- [ ] At least two real alternatives plus "do nothing", each with pros, cons and numbers.
- [ ] The options cover the space (MECE); no category mixing.
- [ ] The trade-offs that matter in this context are weighed, not every possible one.
- [ ] Entangled dimensions (communication, consistency, coordination) are decided together.
- [ ] The rationale is written as reasons that are reliable, relevant and cogent. No "Netflix does it", no fallacies.
- [ ] The decider is named; the door (one-way/two-way) and blast radius are stated.
- [ ] An ADR exists for each architecturally significant decision, with status and consequences.

## 3. Architecture characteristics
- [ ] There are no more than ~3 driving characteristics, each with an objective measure.
- [ ] Characteristics are scoped per quantum; parts with different needs are separated, or the coupling is justified.
- [ ] Latency budgets add up along the call chain using p95/p99.
- [ ] Each important-but-not-urgent principle has a fitness function or a compliance check.

## 4. Boundaries and data
- [ ] Boundaries follow axes of change and the domain, not technical layers by default.
- [ ] There are no dependency cycles between components; dependencies point toward stability.
- [ ] Every split is justified by a disintegrator, and integrators (transactions, chatty workflow, shared code, data relationships) were checked.
- [ ] The design isn't more distributed than its drivers require; a modular monolith or service-based option was considered.
- [ ] Each piece of data has exactly one writer/owner; nobody reaches into another service's database.
- [ ] The API contract is not the storage schema.
- [ ] Reuse targets slow-changing things only, with a deliberate mechanism (library, service, sidecar).
- [ ] Team ownership matches the boundaries; each part fits one team's cognitive load.

## 5. Contracts and compatibility
- [ ] Every new or changed interface lists its consumers and is classified as compatible or breaking under a written policy.
- [ ] Versioning strategy and deprecation timeline are stated; prerelease/beta is used before declaring stable.
- [ ] Contracts are need-to-know (no stamp coupling), with explicit defaults; unknown fields and enum values are tolerated.
- [ ] List methods are paginated from day one; non-idempotent operations accept a request ID.
- [ ] Errors are specific and machine-readable; operations longer than a few hundred ms are LROs.
- [ ] Storage changes follow expand → migrate → contract, with waits that allow rollback.

## 6. Production readiness (blockers if missing for anything user-facing)
- [ ] Failure modes: behavior when each dependency is slow, down or wrong; timeouts are set from the SLA; there is a business fallback.
- [ ] Rollout plan with health metrics per phase and "time to bake"; rollback plan including data.
- [ ] Observability: metrics, logs and alerts that show success and failure; tail latency is tracked.
- [ ] Capacity: current and ~10× load; connections, bandwidth, memory and queue headroom computed.
- [ ] Cost: run cost per month and engineering cost; cheaper partial mitigations considered.
- [ ] Security and privacy review requested where data or authn/z changes (depth → security-audit `checklists/threat-model-review.md`).
- [ ] Risks rated (impact × likelihood); unproven technology gets a spike before commitment.
- [ ] System-wide policies are decided: error handling, input validation ownership, overengineering stance.

## 7. Second-order effects
- [ ] Where does the bottleneck move after this change? Who else reads this data (staleness, consistency)?
- [ ] Is this fixing an event or the structure that keeps producing it?
- [ ] Does any incentive or budget structure work against the design?

## 8. After the decision
- [ ] Success metrics have a review date; the doc and ADR link to each other and to the code.
- [ ] Revisit triggers are written; superseded decisions are linked, not deleted.

## Reviewer conduct (short; depth → code-review, tech-lead-coach)
- Restate the proposal before critiquing it ("What I understand is…").
- Give specific, actionable concerns ("You might create a bottleneck if…"), not verdicts.
- Separate blockers from preferences. Concede on two-way doors; insist on one-way doors.
