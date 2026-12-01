# Trade-off analysis

How to frame a design decision, generate real options, compare them, decide, and leave a record. Use for any decision the team will live with: style, boundaries, build vs buy, data store, sync vs async, library choice.

Format: **Rule** → *Why* (the failure it prevents) → [source].

Contents: 1. Stance · 2. Frame the decision · 3. Generate options · 4. Untangle and compare · 5. Numbers and estimation · 6. Decide · 7. Reasoning traps · 8. Build, buy, fork or copy · 9. Worked mini-examples

## 1. Stance

- **Assume every option has a downside; if you can't see it, you haven't finished.** "Everything in software architecture is a trade-off." *Why:* people who think they found a trade-off-free option "just haven't identified the trade-off yet". [FoSA ch. 1]
- **Aim for the least-worst combination of trade-offs, not the best design.** *Why:* a "best" design would maximize competing factors at once, which is impossible, and each architecture problem is new to the organization. [HP ch. 1; FoSA ch. 4]
- **Record why, not just how.** "Why is more important than how." *Why:* years later, an architect replaced gRPC with messaging "to better decouple" and caused latency spikes and upstream timeouts. Nobody knew gRPC had been chosen for low latency at the cost of coupling. [FoSA ch. 1, 19]
- **Judge by context, not by reputation or popularity.** "Once you know the pros and cons of your problem, you need to add context to make a good decision". *Why:* "You can't do what Netflix does and expect the same results"; a singleton that is free single-threaded becomes a contention point across threads. [SMT ch. 1; LST ch. 2]
- **Every decision has a reason you can state.** Valid reasons reduce to "because we must (legal requirements, customer requirements)" or "the best option… based on current evidence". *Why:* "'because I said so,' or 'because everyone else does it this way' are places where bad decisions lurk." Aim for "consensus, not unanimity", with a named decider. [SEG ch. 1]
- **Spend decision effort where change is hard.** Architecture is "the stuff that's hard to change later". Classify the door first (`reversibility-and-tracer-bullets.md` §1). [HP ch. 1; SWEG ch. 25]

## 2. Frame the decision

- **State the problem, for whom, and how you'll know it's solved, before any option.** *Why:* teams that can't agree "are usually solving different problems", and "We need Kubernetes!" is not a problem. [LST ch. 7, 10]
- **Tie every architecture decision to a business driver.** The common ones are cost, time to market, user satisfaction and strategic positioning. *Why:* splitting a monolith "to use fewer VM resources and deploy separately" without a business reason gets re-argued forever (the "Groundhog Day" anti-pattern). "nothing else we try seems to work" is "not a reasonable justification" for breaking a system apart. [FoSA ch. 19; HP ch. 3]
- **Map each observed pain to the characteristic it threatens, with evidence.** Sysops Squad example: >30% of tests commented out, freezes at >25 concurrent ticket creators, monthly releases bundling untested changes. *Why:* evidence turns a vague complaint that the monolith is bad into a decision stakeholders can weigh. [HP ch. 3]
- **List capability requirements first and judge options against them.** Examples: latency, consistency, "response times of no more than 500 ms", "double charging is unacceptable". *Why:* this avoids "solutions bias". [SWEG ch. 15]
- **Write the expected life span and scale next to the problem.** *Why:* reasonable life spans vary "by roughly a factor of 100,000", and "It is silly to assume that the same best practices apply universally on both ends of that spectrum". [SEG ch. 1]
- **Classify the decision as architecture or design.** Customizability can be met by structure (microkernel plug-ins) or by design (Template Method); decide by cost and impact on other characteristics. "There are no wrong answers in architecture, only expensive ones." [FoSA ch. 5]

## 3. Generate options

- **Design it twice, with radically different options.** "Even if you are certain that there is only one reasonable approach, consider a second design anyway". For a class this takes "an hour or two". *Why:* first ideas are rarely best, and the flaws of each option suggest a better third one. [PoSD ch. 11; CCo ch. 5]
- **Always include "do nothing", and ask "what happens if a quick solution isn't available?"** *Why:* they expose which fears are real ("The things organizations most fear are not usually the things that they should fear"). [LST ch. 4–5]
- **Make the option list mutually exclusive and collectively exhaustive (MECE).** *Why:* comparing "a simple message queue to an enterprise service bus" mixes categories. Comparing an ESB with a queue but not Kafka misses an option. For long-lived decisions, check whether "a new capability hasn't just arrived that changes the criteria". [HP ch. 15]
- **Know that several solutions exist before you pick one.** "it is more beneficial to know that five solutions exist for a particular problem than to have singular expertise in only one". [FoSA ch. 2]
- **Use scenarios (domain cases) to compare options, not abstract pros and cons.** Single payment service vs one per type: updating credit-card processing and adding reward points favor separate services; paying one order with several types needs an orchestrator, which costs performance and consistency. *Why:* options look equal in a vacuum and diverge on real cases. [HP ch. 15]

## 4. Untangle and compare

- **Find what is entangled first.** The three steps: (1) find which parts are coupled ("if someone changes X, will it possibly force Y to change?"), (2) analyze how they are coupled, (3) assess the trade-offs by the impact of change. *Why:* "the first step in trade-off analysis is untangle the dimensions of the problem". Communication, consistency and coordination "gravitate" on each other and must be decided together. [HP ch. 2, 15]
- **Rate each option against each criterion in a table, in isolation first, then consolidate and look for correlations.** For example, higher coupling went with lower scale and lower availability across all eight saga variants. [HP ch. 15]

| Criterion (weighted by the driver) | Option A | Option B | Do nothing |
|---|---|---|---|
| e.g. p99 latency at 2× peak | 120 ms (measured) | ~400 ms (est., +3 hops) | 900 ms (today) |
| Consistency guarantee | ACID in one service | eventual, needs saga | ACID |
| Change cost for likely change X | 1 service | 3 services + contract | 1 module |
| Run cost / month | … | … | … |
| Reversibility | two-way | one-way (public contract) | — |

- **Fix the most fundamental dimension first, then iterate on what it forces.** For example, decide sync vs async, then consistency, then coordination. "What's left is design." [HP ch. 15]
- **Balance the trade-offs that matter in this context, not every trade-off that exists.** In the shared-library vs shared-service matrix the library wins overall, but the specific situation (polyglot services, volatile code) flips the answer. *Why:* "Architects need to make sure they balance the correct set of trade-offs, not all available ones". [HP ch. 15]
- **Weigh each option's second-order effects.** Examples: a cache adds staleness that the frontend and analytics teams must handle; distributed builds hid dependency bloat. See `systems-thinking.md` §4. [ESE ch. 3; SEG ch. 1]
- **Score risk explicitly where it dominates.** Use impact (1–3) × likelihood (1–3): 1–2 low, 3–4 medium, 6–9 high. Rate impact first. "For unproven or unknown technologies, always assign the highest risk rating (9)." [FoSA ch. 20]

## 5. Numbers and estimation (the strict-reviewer bar)

- **Quantify what can be measured; rate the rest qualitatively and say so.** *Disagreement:* HP says "few opportunities for true quantitative analysis exist in architecture", while SMT insists "without the actual data, it is hard to make an entirely rational decision". **Apply:** put numbers on latency, throughput, cost, connections and bandwidth. Rate coupling and complexity on a stated scale. Turn the most important qualitative ratings into measurements with a spike or a fitness function before committing to a one-way door. [HP ch. 15; SMT ch. 1]
- **Keep a cost conversion table for routine trade-offs.** *Why:* "If I spend two weeks changing this linked-list into a higher-performance structure, I'm going to use five gibibytes more production RAM but save two thousand CPUs. Should I do it?" also depends on two engineer-weeks and their opportunity cost. [SEG ch. 1]
- **Weigh by rate × cost, not by the worst case.** 10,000 rps at p99 200 ms vs 10 rps at 500 ms: cutting the hot path by 10% saves 200,000 ms per second of traffic; halving the slow endpoint saves 2,500 ms, so the hot path is worth 80× more. [SMT ch. 5]
- **Add up latency along the call chain, using tails, not averages.** 100 ms × 10 chained calls = 1,000 ms. A 60 ms average can hide a 400 ms p95. Five hops × 300 ms of network and security overhead is "an additional 1500 ms just in latency alone". A remote read can cost "up to one second" (30–300 ms network + 20–400 ms security + 10–50 ms data). [FoSA ch. 9; HP ch. 7, 10]
- **Compute bandwidth and connections before distributing.** A customer-profile call at 2,000 req/s returning 500 KB when the caller needs a 200-byte name costs ~1,000,000 KB/s instead of ~400 KB/s. A 200-connection monolith becomes 50 services × 10 pool × 2 instances = 1,000 connections, or 1,700 after scaling half of them. [FoSA ch. 9; HP ch. 6, 13]
- **Check a remote dependency's tail against your SLA.** If its p99 exceeds your p99 budget, you cannot meet the SLA: relax the SLA, reduce its p99, or use a library. [SMT ch. 2]
- **Translate availability "nines" into downtime.** 99.9% ≈ 8 h 46 min a year (~86 s a day); 99.99% ≈ 52 min a year; 99.999% ≈ 5 min 15 s a year. *Why:* "Putting things in hours and minutes… is a much better way to have the conversation than sticking with the nines vernacular". Note: FoSA prints 5 min 35 s for five nines; the computed value is ~5 min 15 s. [FoSA ch. 23]
- **Price mitigations and offer cheaper partial ones.** Clustering plus splitting the database cost $20,000 and was rejected; a two-way split at $8,000 removed most of the risk and was approved. [FoSA ch. 20]

## 6. Decide

- **Reduce the analysis to a bottom line stakeholders can choose.** For example: "which is more important, a guarantee that the credit approval process starts immediately or responsiveness and fault-tolerance?" *Why:* overwhelming evidence stalls decisions; a bottom line lets stakeholders "focus on outcomes rather than design decisions". [HP ch. 15]
- **Turn conflicting technical drivers into a business trade-off statement for the product owner or sponsor.** Examples: volatility vs transactional integrity; security vs consistency; extensibility vs responsiveness ("only two, maybe three more payment types over the next couple of years" → responsiveness wins). [HP ch. 7]
- **Name the decider before the discussion; if it deadlocks, the people who will build and maintain it break the tie.** *Why:* naming a decider mid-conflict looks partial. "Who will do the coding, is the tie-breaker." Other tie-breakers: a prototype, product sponsorship. [SWEG ch. 15]
- **When the stakes are low, state the decision in cost and time.** "When all else fails, state things in terms of cost and time"; "Demonstration defeats discussion". [FoSA ch. 23]
- **Decide at the last responsible moment, not later.** Wait only as long as information is still arriving; deferring past that point (the "Covering Your Assets" anti-pattern) blocks teams. Keep working with the implementers so the decision can be adjusted. In one case, a well-justified decision to replicate reference data in memory met services that didn't have the memory, and close collaboration caught it quickly. [FoSA ch. 19]
- **Prefer "good enough" tied to a business goal over perfect.** "Good enough may be better than perfect"; architecture changes justified only by internal neatness lose to business work. Couple them to initiatives that touch the same area. [SWEG ch. 25, 13]
- **Write it down where everyone will find it** (`templates/adr.md` or `templates/design-doc.md`), with alternatives, consequences, and a revisit trigger (e.g. an orchestrator that "should be reconsidered if current scalability requirements change"). [FoSA ch. 19; HP ch. 11, 13]

## 7. Reasoning traps

| Trap | Sounds like | Reply |
|---|---|---|
| Anecdote | "We tried microservices, and it was a disaster." | What about that context applies here? [LST ch. 8] |
| Authority | "Our CTO said that microservices won't work for us." | Which concerns (X, Y, Z)? Let's check them. [LST ch. 8] |
| Bandwagon / evangelism | "We need Kubernetes; everyone is using it now." | "nothing in software architecture is all good"; ask for the honest bad side. [LST ch. 8; HP ch. 15] |
| Burden of proof | "This looks like a graph, and graphs don't scale." | What limit, at what size, from what evidence? [LST ch. 8] |
| Slippery slope | "If we host parts of our system in AWS, we will be locked in and paying exorbitant fees." | Show the steps and the cost at each. [LST ch. 5, 8] |
| Middle ground | Car team + boat team → "carboat" | A compromise isn't a decision; what does the system need? [LST ch. 2, 8] |
| Out of context | The matrix favors A overall | Weigh only the criteria that matter here. [HP ch. 15] |
| Frozen caveman | "But what if we lose Italy?" (one old incident) | Separate genuine from perceived risk; score its likelihood. [FoSA ch. 2] |
| Tradition | "We've always done it that way" | The pot-roast story: the ends were cut off because grandma's pan was small. Find the original constraint. [CCo ch. 3] |
| Fad | "Forgo Following Fads"; trendy framework | First confirm and measure that you have the problem it solves. [PP Topic 11; SMT ch. 13] |

- **Ask for reasons with every objection and support every proposal with reasons.** A proposal is a premise + 3–5 reasons + "why it matters now" + known downsides. *Why:* a bare "we should do X" or "that won't work" "put[s] everyone else on the defensive". Check reasons for reliable / relevant / cohesive / cogent. [LST ch. 7]

## 8. Build, buy, fork or copy

- **Bias toward adopting an existing solution, with explicit "good enough" criteria.** Check whether the differences between it and your ideal "actually impact user value"; compare total cost of ownership (build, maintain, security, opportunity cost); evaluate at least three existing options; document why custom was chosen and when to reconsider. *Why:* not-invented-here re-creates tested functionality and its bugs. [ESE ch. 5; SSSE ch. 7]
- **Build what is core to the domain; buy the rest.** FedEx would "build software for package tracking and buy software for HR tasks". If you build, the architecture "should explain the ways in which it expects custom-built components to surpass ready-made libraries". [LST ch. 10; CCo ch. 3]
- **You own every library you import.** "we take full responsibility for this piece of software". Check: defaults (OkHttp read timeout 10 s, JDK HttpClient infinite; set timeouts from your SLA), concurrency model (blocking calls in an event loop stall everything), multi-node behavior (a single-node scheduler run on 3 nodes double-executes or serializes), testability (injectable clock), transitive dependencies (shaded is better), size (a 20 MB app became a 120 MB fat jar), maintenance and backing, license (GPL obligations), security update cadence. [SMT ch. 9]
- **Treat frameworks as heavier decisions than libraries.** "The more framework imports are in our codebase, the more tightly coupled it is". Wrap a library behind your own interface so swapping it is local. [SMT ch. 9; PP Topic 11]
- **Copy a small function (license permitting, with its tests) instead of importing a large library; fork only if you accept tracking upstream forever.** [SMT ch. 9]
- **Fork vs depend is a time-vs-scale trade.** Forks give control and isolate you from upstream changes, but multiply security patching. "If your project life span is short, forks are less risky… avoid forks for interfaces that could operate across time or project-time boundaries (data structures, serialization formats, networking protocols)." [SEG ch. 1]
- **Before inventing a protocol, use what your infrastructure already guarantees** (atomic insert-if-absent, transactions). *Why:* "chances are great that the problem we want to solve is already solved". [SMT ch. 10]

## 9. Worked mini-examples

- **Topic vs queues (pub/sub vs point-to-point).** Topics give extensibility and decoupling (add Bid History without touching the producer). Queues give heterogeneous contracts, per-consumer security and per-consumer autoscaling (you can monitor queue depth). Bottom line: "which is more important: extensibility or security?" [FoSA ch. 2; HP ch. 15]
- **Shared code: duplicate vs library vs service** (SMT/HP tables, compact):

| | Duplicate | Shared library | Shared service | Sidecar |
|---|---|---|---|---|
| Best for | simple, static code | homogeneous stack, low–moderate change | polyglot, frequently changing code | operational concerns only |
| Cost | bug fixed N times, drift | version mgmt, transitive deps, deprecation | network latency, fault/scale dependency, runtime breakage | one per platform, can grow |
| Coupling | none | build-time | runtime API | infra |

  Exceptions: never duplicate security-critical logic; reuse targets things with a slow rate of change ("Reuse is derived via abstraction but operationalized by slow rate of change"). [SMT ch. 2; HP ch. 8]
- **Shared ticket-data service vs shared DLL.** Repo history showed "the changes are fairly minimal", so the team chose a shared library and avoided latency, fault-tolerance risk and runtime-change risk. "It's not about opinions." [HP ch. 8]
- **Sync vs async between Auction and Payment.** Payment handles one request per 500 ms. Bursts of auction endings would time out synchronous calls, so a queue absorbs the mismatch. Default otherwise: "Use synchronous by default, asynchronous when necessary." [FoSA ch. 7, 18]
- **Pass-through vs abstracted dependency config.** Passing a client library's `auth` block straight through costs nothing per new setting. When the library replaced plaintext passwords with hashed ones, every user broke. Abstracting it costs a mapping change for each new setting, but users were "not impacted". Abstract when the dependency may change incompatibly and you don't control it. [SMT ch. 6]
