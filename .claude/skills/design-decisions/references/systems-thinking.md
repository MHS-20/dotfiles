# Systems thinking for design decisions

Use this when a problem keeps coming back, when a fix moved the failure somewhere else, or when a design debate is really about people, money or incentives. Distributed-systems mechanics (consistency, retries, queues) → **distributed-systems**; team leadership and running the discussion → **tech-lead-coach**.

Format: **Rule** → *Why* (the failure it prevents) → [source].

Contents: 1. When to think in systems (and when not) · 2. Frame the problem before the solution · 3. Look below the event · 4. Second-order effects and delays · 5. Decision structures shape the system · 6. Reasoning and fallacies · 7. Modeling, not diagramming

## 1. When to think in systems (and when not)

- **Use plain decomposition for local problems; switch to systems thinking for recurring, cross-team ones.** *Why:* linear thinking is right for finding a bug or splitting a module, but "linear approaches cannot resolve systemic issues": patching each recurrence reinforces what causes it. [LST ch. 1, 3]
- **When not to:** a repeated syntax error in production can be fixed with a linter "and calling it good". Go deeper only if the pattern persists or the fix keeps being needed. *Why:* systems analysis "adds conceptual load onto people who are already at capacity"; most single events are just events. [LST ch. 9]
- **Treat a rare cascade and a chronic failure differently.** A one-off outage from a cascade of third-party failures gets impact reduction and a write-up. The 32nd outage this year gets a look at structure (who stays, who decides, what is funded). *Why:* the same event comes from very different patterns, and the wrong diagnosis produces "2 a.m. patches" that never end. [LST ch. 9]

## 2. Frame the problem before the solution

- **Agree on the problem, for whom, and how it will be measured before discussing solutions.** *Why:* "when a group is unable to solve a problem, they are usually solving different problems". At MAGO, six people held six problems: obsolete software, not digital-first, product control, cloud, fragmented data, ad revenue. Each pushed a different solution. [LST ch. 10, 7]
- **Ask what changed before redesigning anything.** "How does the system no longer serve its purpose? (And if the system is serving its purpose just fine, why are you redesigning it?)" *Why:* redesigns without a changed purpose spend money and move the problem. [LST ch. 2]
- **Turn vague complaints into a discrepancy you can measure.** For a "too slow" complaint, ask: define "too slow"; why is faster valuable; "Do our measurements actually measure the problem we are solving?"; what benefits come from the delay (e.g. cheaper failover); who loses if it changes. *Why:* without this you optimize the wrong number or remove a benefit nobody listed. [LST ch. 3]
- **Reject technology-first problem statements.** "'We need Kubernetes!' 'Why?' 'Because we don't have Kubernetes!'" *Why:* the value of a solution depends on how well it solves a high-impact problem; a tool is not a problem. [LST ch. 10, 8]
- **Treat the first statement of need as an invitation to explore, then feed back consequences.** "Shipping should be free on all orders costing $50 or more" hides questions (tax? shipping included? international?) and an exploit (a $25 book + $30 overnight shipping). *Why:* clients don't know exactly what they want; "Requirements Are Learned in a Feedback Loop". [PP Topic 45]

## 3. Look below the event (Iceberg)

- **For a recurring problem, go from event → pattern over time → structure (rules, incentives, budgets, tools) → mental model.** *Why:* "As long as we stay on the surface, we are likely to reinforce whatever is causing the problem"; root causes "are almost always our mental models". [LST ch. 3]
- **Expect blame to point at the wrong thing.** In the Beer Game, a 4-week brewing delay and no shared information made every team over-order. Players then blamed each other, not the structure. *Why:* "Structure produces behavior". The fix is to redesign the feedback loops and the information sharing, plus "a few patience-promoting constraints". [LST ch. 3]
- **Ask the seven pattern questions when you join or redesign a system:** how information flows (created, transformed, monitored?); what events happen; where the boundaries are and whether they "mirror the capabilities of the domain"; what the building blocks are; how delivery and prioritization work; how people are organized; how discussion is structured ("Are reasons given for decisions?"). *Why:* stuck spots are invisible from inside one part, and events are often the highest-leverage place to intervene. [LST ch. 9, 10]
- **Listen to the pain and watch real use.** Ask "What works now? Why does it work? What sucks now? Why does it suck?" *Why:* frustrations point to the stuck places where change pays off. [LST ch. 4]

## 4. Second-order effects and delays

- **Before scaling one part, ask where the bottleneck moves.** Autoscaling a slow service worked until a third-party time-zone dependency couldn't keep up, and then "The critical information isn't merely slow now—it's dead". *Why:* "We increase the number of connections and the failure point shifts elsewhere". Model every place the system would fail to scale. [LST ch. 2, 10]
- **Expect efficiency gains to raise consumption.** Google's distributed build saved engineer time, but it hid bloated dependencies, so builds grew (Jevons paradox). "Even a relatively simple trade-off… had unforeseen downstream effects". *Why:* the cost you removed was also the incentive that kept usage in check. [SEG ch. 1]
- **Trace a cache decision to every reader of the data.** A cache fixed a DB bottleneck but introduced stale reads. The frontend needed a loading state for slightly stale data, and the analytics team relied on fresh updates. *Why:* local optimizations push consistency costs onto other teams. [ESE ch. 3]
- **Make a slowly degrading characteristic a measured, first-class goal.** Web Search latency crept up through thousands of small "quality" changes. Periodic "code yellow" fixes regressed within months. The lasting fix was to treat latency as a metric traded against quality and capacity on every change ("even… 10 ms matter"). *Why:* commons problems have no single owner and return after every cleanup. [SEG ch. 6]
- **Account for delays when judging a change.** Caching, eventual consistency and designed delays hide effects; "I need insight, through observability, into what happens over time." *Why:* with delays, people react to old information and overcorrect, as in the Beer Game. [LST ch. 2, 3]
- **"Delivered" is not done.** Shipping "see past purchases" surfaced new gaps: lag, breakage, wrong fields, requests for reorder and order status. *Why:* every output is a new input, so plan to observe and iterate. [LST ch. 2]

## 5. Decision structures shape the system

- **Follow the money.** If each initiative's budget "only covers new development", nobody can fund test coverage or debt paydown in the legacy core. *Why:* "The organizational decision-making structure leaves no space to resolve these competing needs", and that structure "will inherently architect the system". [LST ch. 9]
- **Don't resolve two conflicting asks with a compromise product.** One group wants a car, another a boat, and engineers build a "carboat" nobody wants. *Why:* a middle-ground compromise avoids the system-level decision; "everybody lost". [LST ch. 2, 8]
- **Make "who owns the decision" explicit, neither everyone's opinion nor one person deciding without feedback.** *Why:* both extremes produce decisions nobody trusts or that miss key facts. [LST ch. 10; SWEG ch. 15]
- **Don't make a replacement decision in crisis mode.** MAGO's vendor failure "isn't an unexpected crisis; it's the logical outcome of decisions over 20 years". Replacing it with similar software "will be making the problem worse". Instead, model "what happens if a quick solution isn't available?" and keep the old system running while the new one comes online. [LST ch. 2, 5]
- **Add "What if we do nothing?" as an option.** *Why:* it exposes which fears are real, and "The things organizations most fear are not usually the things that they should fear". [LST ch. 4]

## 6. Reasoning and fallacies

- **Expect a real leverage point to look wrong at first.** Example: replacing two teams' shared relational database with semantically keyed data behind an API ("And nobody believes you"). *Why:* counterintuitiveness. Meadows: "hardly anybody will believe us". Show it with a prototype and evidence over time rather than by argument alone. [LST ch. 2]
- **Name fallacies in design debates and ask for the reason behind them:** anecdote ("We tried microservices, and it was a disaster."), authority ("Our CTO said…"), bandwagon ("everyone is using it"), burden of proof ("graphs don't scale."), slippery slope ("AWS… locked in… exorbitant fees"), strawman, ad hominem, middle ground. *Why:* fallacies "trigger a maelstrom of noise" and replace the reasoning a decision needs. Table with replies in `tradeoff-analysis.md` §7. [LST ch. 5, 8]
- **Treat heuristics as heuristics.** "When we turn heuristics (or any type of constraint) into a Rule, we limit the system's ability to evolve". *Why:* the paradigm around the system changes; rules frozen from the old one block the new. [LST ch. 11]

## 7. Modeling, not diagramming

- **Model together to reach shared understanding; use diagrams to record it.** "A model doesn't unify—modeling does". A "north star" diagram commissioned to make teams agree failed. The real gap was disagreement about purpose and a culture of backchanneling. *Why:* you can't fix social relationships with a technology model. [LST ch. 10]
- **Start small; don't adopt a Big Framework first.** *Why:* tool and framework choice follows familiarity bias, not the problem's needs. [LST ch. 10]
- **Link artifacts instead of maintaining one giant model.** Link a high-level capability view to its models, ADRs, stories and repos; "Link your ADRs to the overall description of why a decision mattered". *Why:* in most systems nobody can answer "Where can I look to understand your system?", and one model is never sufficient. [LST ch. 10]
- **Model capabilities before writing requirements for a new system.** "Access the Platform" → Create an Account, Log In → activities → built / prioritized / to-do → MVP vs launch. *Why:* the author "didn't trust that they would actually generate the software system we were designing". [LST ch. 10]
