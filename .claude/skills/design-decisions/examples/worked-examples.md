# Worked examples

Short, realistic examples of the skill's main moves. Numbers and stories come from the sources unless marked *(illustrative)*.

Contents: 1. Writing a design doc · 2. Writing an ADR · 3. Choosing between options with a trade-off table · 4. API versioning and evolution · 5. Monolith vs services at the decision level · 6. Reversible vs irreversible decisions · 7. When NOT to write a design doc · 8. Reviewing someone else's design

---

## 1. Writing a design doc: "Make checkout latency predictable" *(illustrative, built from source rules)*

**Weak opening (what reviewers reject):**
> We will move checkout to microservices with Kafka to improve performance.

Problems: it opens with a solution, has no measured problem, no alternatives, no numbers and no rollback. [LST ch. 7, 10; SWEG ch. 15]

**Strong opening:**
> **Problem.** Checkout p99 is 2.4 s at peak (Black Friday 2025: 6.1 s); 38% of abandoned carts happen on the payment step (product analytics). Payment-provider calls are synchronous and chained (3 hops × ~300 ms network+auth). 
> **Goal.** p99 ≤ 800 ms at 2× last peak; no double charges ("double charging is unacceptable"). Non-goal: changing payment providers.
> **Options.** (A) parallelize provider calls inside the monolith; (B) extract a payment service with async confirmation; (C) do nothing and add capacity.
> **Recommendation.** A now, because it meets the goal (prototype: p99 610 ms on replayed traffic), is a two-way door, and keeps ACID within one service; B only if payment volume needs independent scaling (revisit trigger: >5× current payment rps).
> **Rollout.** Flag per region, 1% → 10% → 100% with p99 and charge-reconciliation checks per phase; rollback = flag off (no schema change).

Why it works: the problem and capability requirements come first; there are three options including do-nothing; the numbers come from a prototype; the door and a revisit trigger are stated; production concerns are covered. [`templates/design-doc.md`; SWEG ch. 15; PoSD ch. 11]

---

## 2. Writing an ADR

From HP ch. 7 (Sysops Squad), condensed:

> **12. Consolidated service for ticket assignment and routing** — *Accepted*
> **Context.** Assignment algorithms change two to three times a month (volatility → split?). Routing failures must loop back to assignment synchronously (workflow → keep together). Options: two services; one service.
> **Decision.** We will keep assignment and routing in one service, with separate namespaces for assignment, routing and shared code. They are tightly bound in one workflow, scale the same way, and fault isolation is not a driver; splitting would require distributed workflow and error handling.
> **Consequences.** Algorithm changes widen the test scope and deployment risk of routing. We accept that in exchange for simpler workflow and error handling.
> **Compliance.** Namespace dependency rule (fitness function): routing may not import assignment internals.
> **Revisit when.** Assignment needs a different scaling profile or a separate team owns it.

The original framing question was "Which is more important—isolating the assignment functionality for change control purposes, or combining… for better performance, error handling, and workflow control?" Note the affirmative voice ("We will…") and the honest negative consequence. [HP ch. 7; FoSA ch. 19]

**Anti-example:** "Decided in the Tuesday sync to use gRPC" in a chat thread. No context and no alternatives, so years later someone replaces gRPC "to better decouple" and latency spikes. [FoSA ch. 19]

---

## 3. Choosing between options with a trade-off table

**Question (HP ch. 8):** should common ticket-database logic be a shared service or a shared library?

| Criterion (weighted for this context) | Shared service | Shared library (DLL) |
|---|---|---|
| Latency on customer-facing ticket creation | + network & security hops | in-process |
| Fault tolerance | new runtime dependency | none added |
| Change risk | a "simple" change can take everything down at runtime | versioned, rolled out per service |
| Scaling | must scale with all callers | scales with each service |
| Data abstraction / pooling | better | each instance owns its pool |
| Observed change rate (repo history) | — | "the changes are fairly minimal" |

**Decision:** shared library. The deciding evidence was the repo's change history, not opinion ("It's not about opinions."). If the code had been volatile and the services polyglot, the out-of-context matrix would have flipped toward a shared service. [HP ch. 8, 15]

**Bottom-line framing for stakeholders (HP ch. 15):** sync vs async credit-card approval reduces to "which is more important, a guarantee that the credit approval process starts immediately or responsiveness and fault-tolerance?"

---

## 4. API versioning and evolution

**Scenario (SMT ch. 12, DWA ch. 9):** a person resource gains `occupation` in v1.1.

- With **server-controlled** versioning (clients send only the major), a v1.0 client does GET then a full UPDATE and erases the `occupation` a v1.1 client had set. **Fix:** patch semantics with a field mask, so the v1.0 update touches only the fields it names. [SMT ch. 12; ADP ch. 8]
- **Change `balance: 2034.67` to `balance: {value, currency}`?** That's a breaking output change ("Expected a number but got an object"). Add `currency` as a new field instead. [DWA ch. 9]
- **Rename `amt` → `amount` because it's ugly?** Don't. It crashed Android, hid amounts on iOS, and made a stats consumer read 0. Live with it until the next major version. [DWA ch. 9]
- **Add a mandatory OTP validation step to transfers?** That silently breaks old clients, whose transfers never execute. It needs a new major version or a migration window with consumer outreach. Adding a parallel "secure" goal "secures nothing". [DWA ch. 9]
- **Rename a storage field.** Expand (add new) → dual-write and read new-else-old → backfill → wait → remove old reads → wait → clear and reserve the old field. [SMT ch. 12]
- **Release:** a path version (`/v2/…`) or per-consumer config; publish v2 docs only after rollout is complete; support v1 for 12 months, which means running two backends for that time. [DWA ch. 9; SMT ch. 12]

---

## 5. Monolith vs services, at the decision level

**Sysops Squad business case (HP ch. 3):**
- *Evidence:* >30% of tests commented out; the whole suite runs for every change; monthly releases bundle untested changes; freezes at >25 concurrent ticket creators and when operational reports run during the day.
- *Mapping to drivers:* fault tolerance (reports crash ticketing), scalability (ticket creation peaks), testability and deployability (weekly or daily releases).
- *Decision path:*
  1. One quantum or several? Ticketing and reporting need different characteristics → separate quanta. [FoSA ch. 7–8]
  2. Fix with a modular monolith? Not for fault isolation and scale, so distribute those parts. [HP ch. 3]
  3. How far? **Service-based first** (coarse domain services, shared DB at first), as "a stepping-stone to microservices", learning which domains need finer granularity. [HP ch. 4]
  4. Granularity per pair: run the disintegrator/integrator tables (`modularity-and-boundaries.md` §5); e.g. keep customer profile + password + card together because "We absolutely cannot have… a customer record without a corresponding credit card or password record. Ever." [HP ch. 7]
- *Consequences recorded honestly:* feature delays, extra cost "(cost estimates to be determined)", release engineering must manage several units, the DB must be split later. [HP ch. 3]

**Counter-example (keep the monolith):** a five-person team, one set of characteristics, no peak differences. Use a modular monolith with domain components and separate table groups, so a later split stays cheap. [CA ch. 15–16; FoSA ch. 18; SMT ch. 1]

---

## 6. Reversible vs irreversible decisions

| Decision | Door | Effort to spend | Source |
|---|---|---|---|
| Swap test framework / linter / CSS preprocessor | two-way | decide in minutes; add the new one for new code | [SWEG ch. 25] |
| Feature-flagged behavior change | two-way | ship, measure, keep or revert | [SWEG ch. 25] |
| Which DB vendor behind a repository interface | two-way if hidden | prototype both behind the boundary; FitNesse deferred MySQL "into nonexistence" | [CA ch. 17] |
| Kafka partition count | one-way (migration to a new topic) | performance-test first | [SMT ch. 11] |
| Public API protocol, versioning scheme, "stable" label | becomes one-way once customers depend on it | beta first; written policy | [SWEG ch. 25; SMT ch. 12] |
| Monolith ↔ microservices, language, cloud vs on-prem | one-way | prototype / PoC; make the first phase reversible | [SWEG ch. 25] |

**Deadlock resolution:** if two engineers disagree on a two-way door, concede and move on ("going with one choice beats being stuck in a deadlock!"); frame it as "We're going to try this decision and see how it goes. Next month, we can undo…". Spend the argument budget on one-way doors. [SWEG ch. 15; SEG ch. 6]

---

## 7. When NOT to write a design doc

- **Adding a retry with a request ID to an internal client** (two-way door, one team): describe it in the PR. [SWEG ch. 25]
- **A one-off migration script with a lifetime of weeks:** low detail and formality (CCo Table 5-2); a comment in the script header plus a short e-mail summary of what was decided. [CCo ch. 5; SEG ch. 1]
- **"Will library X handle our 1,000 tx/s?"** Write a two-day throwaway prototype with that exact question, then a paragraph with the result. [CCo ch. 5; PP Topic 13]
- **Write one anyway** if the change creates or changes a contract other teams consume, touches data ownership, or is likely to be questioned later (Groundhog Day risk). [FoSA ch. 19]

---

## 8. Reviewing someone else's design (comment style)

| Weak comment | Strong comment |
|---|---|
| "This won't scale." | "At 2,000 req/s the profile call returns ~500 KB per request (≈1 GB/s); Wishlist only needs `name`. Can we add a field selector or a narrower endpoint?" [HP ch. 13] |
| "We tried microservices before, it was a disaster." | "Last time we split by technical layer and every feature touched 3 teams. Here the split is by domain; which of the integrators (shared transaction? chatty workflow?) apply?" [LST ch. 8; HP ch. 7] |
| "Use Kafka." | "Producer at 50 rps, consumer SLA 100 rps: a 5 s outage buffers 250 events and catches up in 2.5 s. Is that acceptable for this flow, and who owns the consumer lag alert?" [SMT ch. 11] |
| "Needs more docs." | "What's the rollback if the backfill in step 3 fails halfway? Schema changes are the hard part to undo." [SWEG ch. 15; SMT ch. 12] |
