# Common design-decision mistakes

Each entry gives the mistake, the failure story from the source, the fix, and when the "mistake" is actually fine. Use it as a review lens: if a design matches one of these patterns, name it in the review and ask for the fix or the justification. Code-level smells → **refactoring** / **code-quality**.

Contents: 1. Process and reasoning · 2. Architecture shape · 3. Boundaries and data · 4. Contracts and evolution · 5. Dependencies and technology · 6. Characteristics and operations

## 1. Process and reasoning

| Mistake | Failure story | Fix | When it's fine |
|---|---|---|---|
| Solution before problem | "We need Kubernetes!" "Why?" "Because we don't have Kubernetes!"; six MAGO stakeholders were solving six different problems | Write the problem, who has it, and the success metric first; agree on it | Never; even a spike needs a question |
| One option considered | Smart engineers "insist on implementing the first idea" and underperform | Design it twice, radically different; include "do nothing" | Two-way door with tiny blast radius |
| Decision without the why | gRPC replaced by messaging years later; latency rose and callers timed out because nobody knew gRPC was chosen for latency | ADR with context, rationale and consequences | — |
| Groundhog Day | The same decision is re-argued every month | Give both a technical and a business justification; link one record | — |
| Covering your assets | Deferring to avoid being wrong blocks teams | Decide at the last responsible moment; keep collaborating and adjust | Real information still arriving soon |
| Email-driven architecture | Decision lost in a thread; several "systems of record" | Link to the single record; notify only those impacted | — |
| Analysis paralysis | Two months, "hundreds of pages of RFCs", no consensus | Time-box; frame as reversible; prototype for two weeks | One-way doors deserve more time, not endless time |
| Opinion contests and fallacies | "We tried microservices, and it was a disaster."; "graphs don't scale." | Ask for reasons and context (`tradeoff-analysis.md` §7) | — |
| Compromise product ("carboat") | Two groups' needs merged into something nobody wanted | Decide at the system level which need matters | — |
| Crisis-mode replacement | Vendor failure → "Replace the Software, Quick!" with a similar product, "making the problem worse" | Model the 20-year cause; keep the old system running while the new one comes online | True emergency stopgap, labelled as temporary |
| Rewrite from scratch to escape a mess | "Their overconfidence will drive the redesign into the same mess as the original project." | Incremental redesign (strangler) with the habits fixed first | "bankruptcy via tech debt is real": rewrite when it's cheaper, with evidence |
| Frozen caveman | "But what if we lose Italy?" years after a one-off outage | Score likelihood × impact; separate genuine from perceived risk | — |
| Ivory tower / walk-away advisor | Architect's assumptions fail during build, with nobody accountable | Architect stays on the team, codes, owns outcomes | — |
| Evangelism / snake oil | Past success with a style "rarely scale[s] outside narrow confines of a particular problem space" | Force a good/bad assessment; trial with metrics and guardrails (monorepo story) | — |
| Fixing people problems with a diagram | A "north star" diagram commissioned to make feuding teams agree; backchanneling continued | Model together; address the decision structure | — |

## 2. Architecture shape

| Mistake | Failure story | Fix | When it's fine |
|---|---|---|---|
| Premature distribution | Company P: a 3-tier "architecture" for a server farm that never existed. Adding one field meant 3 tiers × classes, 4 messages and 8 handlers on a single server. "three-tier is not an architecture; it's a topology" | Keep components separable in one process; distribute on a measured driver | Characteristics truly differ by part |
| Premature enterprise SoA | Company W: adding a contact meant registry lookups, faked required fields and a message bus; "Hell starts to seem like a nice place" | Start simple; add services when the problem shows | — |
| Too fine-grained services | Teams "must embrace all of the trappings of microservices… without the need"; "microservice" is "a label, not a description" | Service-based first; split on disintegrators | — |
| Distributed monolith | Services deployed together in order; end-to-end test of all before each release | "put them back in a monolith"; or fix boundaries and contracts | — |
| Monolith past its teams | Merge conflicts in the same files, coupled deploys between teams | Modular monolith with domain components; split where drivers exist | Small team, one quantum |
| Service per negotiation-avoidance | A new service built each time to avoid extending another team's service → many languages, dependency versions | Negotiate the change or co-own; the team API | Owning team can't support it |
| Generic architecture (Vasa) | Ship built as troop transport and gunship capsized on its maiden voyage | Top 3 characteristics; "least worst" | — |
| Central orchestration of everything (SOA) | Orchestration engine became a giant coupling point; "in practice it was mostly a disaster" | Keep coordination per workflow; prefer domain partitioning | Complex workflow needing control → a per-workflow orchestrator |
| Optimizing one entangled dimension | Going async + choreographed for speed while keeping atomicity → "Horror Story" saga with very high complexity | Decide communication, consistency and coordination together | — |
| Accidental architecture | Teams that "just start coding" end up layered by default | Choose the style explicitly, early | Throwaway or tiny systems |
| Architecture sinkhole | ~80% of requests pass through layers that do nothing | Different style, or open layers deliberately | ~20% pass-through is normal |

## 3. Boundaries and data

| Mistake | Failure story | Fix | When it's fine |
|---|---|---|---|
| Shared database between services | "42 separately deployed services for a single breaking database change"; forgotten services fail in prod; connection pools explode | One writer per data; contract ≠ schema; split with justification | Service-based style with deliberate data domains |
| Entity trap | One "Manager" service per table; workflows don't map | Partition by workflow/domain capability | Pure CRUD → scaffolding |
| Enterprise-wide shared entity | Unified `CustomerService` for all divisions → "architectural disaster" | Bounded contexts, each with its own model | Slow-changing, truly common data |
| Knee-jerk de-duplication | Similar screens or records merged, later diverge and are painful to separate | Check for true duplication; wait for an abstraction to emerge | Bugs that must be fixed everywhere at once |
| Passing rows/entities across boundaries | UI coupled to table structure | View/DTO per boundary | Read-only internal tooling |
| Ignoring integrators | Split services lose an ACID transaction → partial records, error-prone compensation | Weigh integrators too; consolidate when the business needs one unit of work | — |
| No plan for the leftover | Splitting one part leaves "SMS-Letter Service" | Split into nameable cohesive parts | — |
| Elephant migration | Bite-by-bite extraction without a plan → "big ball of distributed mud" | Component-based decomposition plan; size with the dependency graph | — |
| Glue by hand | MAGO: "an ad hoc collection of mostly dissociated software parts" "glued" together by people moving information by hand; "Very few people could name all the parts" | Model information flow; design integration | "by hand is sometimes the right answer" for rare tasks |

## 4. Contracts and evolution

| Mistake | Failure story | Fix | When it's fine |
|---|---|---|---|
| Stamp coupling | 2,000 req/s × 500 KB for a 200-byte need; `state` change broke Wishlist | Need-to-know contracts; field selection | Choreographed workflow state, on purpose |
| Leaking dependency types or config | Passed-through `auth` config broke all users when the library switched to hashed passwords; leaked `FileExistsException` breaks clients' compile on a library swap | Wrap in your own types and config with defaults | Private/internal code you own end to end |
| Hyrum's-Law surprise | Loosening a null check printed "Welcome, null"; callers relied on hash order | Treat observable behavior as contract; add a new method rather than change validation | — |
| "Versioning is simple" | "the ninth fallacy of distributed computing"; too many versions = "integration nightmare" | Versioning strategy from day one; deprecation policy by rate of change | — |
| Breaking schema change in one step | One service "didn't get the memo" | Expand → migrate → contract, with waits for rollback | Tiny internal data you can take offline |
| Overspecified requirements | "organized as a number of front-end processes and a back-end server" stated as a requirement | "Requirements are not architecture… Requirements are need." | — |
| Prototype shipped | "balsa wood and duct tape" car driven in rush hour | Different stack; refuse to ship; or build tracers | — |

## 5. Dependencies and technology

| Mistake | Failure story | Fix | When it's fine |
|---|---|---|---|
| Library defaults in production | OkHttp read timeout 10 s, JDK infinite; slow dependency starves threads → cascading failure | Set timeouts and pools from the SLA | Prototypes ("Implicit settings can be suitable for prototyping") |
| Single-node library on a cluster | Scheduler on 3 nodes double-executes or serializes; fails at traffic surges "when there is a high business opportunity" | Verify multi-node behavior before relying on it | — |
| Trend adoption without the problem | DI container hides lifecycle and spreads annotations; reactive `Flux` "leaks to all callers" | "first understand and measure whether we have those problems" | You've measured the need |
| Not-invented-here | Rebuilding tested functionality and its bugs | ≥3 existing options evaluated; total cost of ownership; document why custom | Core domain differentiator |
| Database chosen for developer convenience | Document DB requested "just so Skyler can have an easier job" | Find the business case (survey changes took "literally days") and model both | Case exists |
| Never upgrading | Five years without a compiler upgrade → "extremely painful"; ~25% compute left on the table; security gaps | Upgrade regularly; make the first upgrade a project | Short-lived code |
| Boring-tech dogma or new-shiny dogma | Old schooler blocks needed change; new-shiny chaser hits unknown bugs | Stable versions; standardize what crosses boundaries | — |

## 6. Characteristics and operations

| Mistake | Failure story | Fix | When it's fine |
|---|---|---|---|
| Average-only latency | 60 ms average hid 400 ms p95; 10 chained calls | Budget with p95/p99 per hop | — |
| Five nines by default | Sponsor asks for 99.999% (~5 min/yr) where three nines would do | Translate to downtime and cost; divide by area | Truly critical slice |
| Optimizing without data | parallelStream on an assumed 10,000 accounts: 0.027 → 0.030 ms/op, added complexity | Measure the hot path (rate × latency) first | You have SLA + traffic data |
| Testing cache with toy keys | 6 test words flattered the cache; with 100 random words latency rose | Realistic key distribution | — |
| Network assumptions | "minor" 2 a.m. network upgrade broke latency assumptions; Monday timeouts | Talk to ops; the eight fallacies | — |
| Scaling one part blindly | Autoscaling moved the failure to a third-party dependency: "it's dead" | Model where the system fails to scale | — |
| Partition count / schema "simplest thing" | Kafka partitions or a primitive storage field chosen casually → expensive migration | Decide hard-to-change things deliberately; prefer a small message over a primitive in schemas | Prototypes |
| Unknown tech rated low risk | — | "For unproven or unknown technologies, always assign the highest risk rating (9)" + spike | — |
| Everything a fitness function | "impossibly complex, interlocking set of fitness functions that merely frustrate developers" | A few executable checks on important-not-urgent things | — |
