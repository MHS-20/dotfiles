# Safe process: whether, when, how

Contents: 1. What counts as refactoring · 2. Whether and when · 3. The safety net · 4. The step loop · 5. Commits, PRs, review · 6. Tools and the compiler · 7. Interfaces, databases, performance · 8. Stopping and backtracking · 9. Disagreements

Rule → *Why* (the failure it prevents) → source.

## 1. What counts as refactoring

- **Call it refactoring only if observable behavior is unchanged.** *Why:* teams that called feature freezes and behavior changes "refactoring" got "no new features, possible damage, and nothing to show for it", and lost trust in the word. [TF Part I; Fowler ch. 2; WELC ch. 1]
- **Label optimization, bug fixes and rewrites separately.** *Why:* optimization often makes code harder to read and needs a profiler loop, not a readability loop; a fix changes behavior the tests then must change for. [Fowler ch. 2; WELC ch. 1]
- **Don't use "refactoring" as a cover for code-and-fix.** *Why:* "tweaking the code, hoping to find a way to make it work" changes behavior blindly while claiming it doesn't. [CCo ch. 24]
- **Remember outputs include side effects** (logs, network calls, DB writes, timing for hard real-time). *Why:* a refactor that preserves return values but drops a metric or doubles a network call has changed behavior. [RaS ch. 1; Fowler ch. 14]

## 2. Whether and when

- **Refactor to make the next change easy, then make the change.** "When you find you have to add a feature … and the program's code is not structured in a convenient way … first refactor … then add the feature." *Why:* adding behavior to the wrong structure copies the mess (two statement printers to fix on every rule change). [Fowler ch. 1–2; TF ch. 4; RaS ch. 1]
- **Tidy first** when the messy change is clearly harder *and* you know what to tidy and how, or when you're reading to understand. **Tidy after** when you'll change the area again soon and context is fresh, at most about as much time as the change itself. **Tidy later** (a written list) for big batches with eventual payoff. **Never** for code that won't change. *Why:* `cost(tidy) + cost(change after) < cost(change without)` is the only unconditional "yes"; otherwise you're spending money now for an uncertain return. [TF ch. 21, 25, 27; CCo ch. 24]
- **Bias toward tidying first, but cap it.** "More than an hour of tidying at a time before making a behavior change likely means you've lost track of the minimum set of structure changes." *Why:* tidyings are "potato chips"; a week of tidying delays the change someone is waiting for. [TF ch. 19, 21, 33]
- **Rule of three:** duplicate once with a wince; refactor the third time. *Why:* two cases rarely show the right abstraction; generalizing early bakes in the wrong one. [Fowler ch. 2; CCC ch. 12]
- **Refactor when adding a feature, fixing a bug, reviewing, or understanding code; don't schedule "refactoring weeks".** *Why:* refactoring disconnected from a task has no stopping point and no payoff test. [Fowler ch. 2; CCo ch. 24; ACC ch. 4]
- **Target where change happens:** hotspots (change frequency × complexity), error-prone and high-complexity modules, and the parts you touch; "Code that is never modified doesn't need to be refactored." *Why:* ~80% of changes hit ~20% of files, so tidyings there pay back repeatedly. [CCo ch. 24; TF ch. 19; RaS ch. 3]
- **Not when:** the code doesn't work mostly correctly (rewrite, component by component); you're close to a deadline (defer, track as debt); for fun, boredom or to try a pattern; to make code "more extendable" with no concrete next change; when you can't finish (half-refactored code is worse than either state). [Fowler ch. 2; CCo ch. 24; RaS ch. 1]
- **Not in other teams' code without them.** *Why:* drive-by refactors disorient the owners during incidents, erode trust, and undo trade-offs you didn't know about ("every line of 'bad' code attempted to solve a problem"). Ask, tag owners for review, or leave a note. [RaS ch. 1, 9]
- **Learn why the code looks like it does before changing it** (git history, original authors). *Why:* requirement shifts vs deadline debt call for different fixes; Slack's split membership tables were a security boundary nobody remembered. [RaS ch. 2, 10]
- **Imagine the refactoring before over-designing.** If moving from the simple design to the flexible one later looks easy, build the simple one now. [Fowler ch. 2; TF Preface]

## 3. The safety net

- **Self-checking, fast tests around the code you'll change, run after every step.** *Why:* "Because each change is so small, any errors are very easy to find"; a 0.1 s "unit" test makes 30,000 tests take an hour, so nobody runs them. Tests that hit the DB, network, file system or need config edits aren't unit tests — keep them, but separately. [Fowler ch. 1, 4; WELC ch. 2]
- **Check coverage is adequate, not just present.** 100% line coverage from two tests still missed negatives on `primeFactors`; good refactoring tests are reliable, not coupled to implementation, and include several levels. Split coarse tests that only exercise a top-level flow. [RaS ch. 3, 8] (test design depth → testing)
- **No tests? Write characterization tests:** call the code, assert something false, read the failure, assert the actual value; mark surprising values as "suspicious", don't fix them now. *Why:* "what the system does is more important than what it is supposed to do"; tests written from the spec turn the refactor into bug hunting. [WELC ch. 13]
- **Cover the exact branch and conversions you'll touch.** Ask "could this test pass without executing that branch?"; pick inputs that expose truncation (12.0 vs 12.5 through an `int`). *Why:* sunny-day tests pass after an extract that silently changed `double` to `long`. [WELC ch. 13; Fowler ch. 1]
- **Bug report → failing test first.** [Fowler ch. 4; RaS ch. 1]
- **Tests can be copy-pasted; production can't.** Test code may break encapsulation if it stays readable. [Fowler ch. 4; WELC ch. 9]

## 4. The step loop

- **Save the starting point; one refactoring at a time; list the steps first; keep a parking lot.** *Why:* "The more you dig, the more stuff you turn up … Eventually you dig yourself into a hole you can't get out of." [CCo ch. 24; Fowler Foreword]
- **Compile/test after each step; commit at each green.** "We clean one little thing. We run the tests. If the tests fail, we revert … typically between five seconds and two minutes." [CC2 ch. 9; Fowler ch. 5; TF ch. 7]
- **Single-goal editing:** when you notice another needed change, write it down and finish the current one. "Programming is the art of doing one thing at a time." [WELC ch. 23]
- **Prove new code runs:** throw a deliberate failure into the old branch (`throw "should be overridden"`) or the new code once to see the tests catch it; make each new test fail once. [Fowler ch. 1, 4, 9]
- **Adjust ceremony to risk:** trivial, tool-checked steps → retest; risky ones (hierarchy changes, concurrency, persisted data) → more tests, review, pairing. [CCo ch. 24; WELC ch. 23]
- **Delete the obsolete right away** (old method, flag branch, dead field) while the interactions are fresh. [RaS ch. 8; TF ch. 2]

## 5. Commits, PRs, review

- **Structure and behavior in separate PRs (or at least separate commits), as few tidyings per PR as possible.** *Why:* mixed diffs are hard to review and hide behavior changes inside "renames"; separate ones can be reviewed in seconds or reverted alone. [TF ch. 16, 18; CCC ch. 13; RaS ch. 8]
- **Untangle if you mixed them:** split into commits, or (often best) throw the work away and redo it tidying first — re-implementation often reveals something new. [TF ch. 20]
- **Keep batches small.** Bigger batches raise merge collisions ("the cost of merging … rises by an order of magnitude"), accidental interactions and speculative tidying. 300 call sites in one commit → cascading CI failures, painful reverts, unreviewable diffs. [TF ch. 18; RaS ch. 8]
- **Use history-preserving moves** (`git mv`), and say in the description that it's part of a named refactor, with no intended behavior change. [RaS ch. 8]
- **Review refactors too; reviewers should check equivalence, not style.** "If reviews are important the first time through, they are even more important during subsequent modifications." [CCo ch. 24; Fowler ch. 13]
- **Refactor during review to see the idea** — author and reviewer try the suggestion together. [Fowler ch. 2]

## 6. Tools and the compiler

- **Prefer automated refactorings, then verify what the tool checks.** Sanity-check a new tool: extract a method using a name that already exists in the class or a superclass — does it warn? A known tool inlined `v = ++alpha` into a loop and incremented 10× instead of once. [WELC ch. 5; Fowler ch. 14]
- **With a tool and no tests, use only the tool** — no hand reordering, no splitting expressions, between automated steps. [WELC ch. 22]
- **Lean on the compiler**, knowing its blind spots: overridden/inherited members (comment out `getX()` and the superclass one silently wins), shadowed fields, reflection and string-based dispatch, `const`/`mutable` loopholes. Use text search for those. [WELC ch. 11, 20, 23; Fowler ch. 5, 14]
- **Find references with the computer, then inspect each.** "Don't just search and replace blindly." [Fowler ch. 5]
- **Pointers, casts, `sizeof`, reflection** make "safe" moves unsafe (moving a field breaks pointer arithmetic; removing one changes `sizeof`). [Fowler ch. 13]

## 7. Interfaces, databases, performance

- **Published interfaces:** keep old and new, old delegates to new (never copy the body), deprecate, migrate, remove. Don't publish interfaces inside a team; loosen code ownership instead. [Fowler ch. 2, 10]
- **Databases:** schema changes force data migration. Put a layer between object model and schema where it's volatile; use accessors to "give the illusion that the data has moved" until you migrate. [Fowler ch. 2] → migrations: `large-scale.md`.
- **Performance:** refactor first, measure, then tune hot spots with a profiler, backing out changes that don't help. A refactoring that adds a loop pass or a query is fine *until measured otherwise*; caching temps (`Inline Temp`, `Replace Temp with Query`) and short-circuit conditions (`Extract Variable`) are the common real regressions. [Fowler ch. 1–2; RG Inline Temp, Extract Variable] (measurement → **performance** `references/when-not-to-optimize.md` §3, `benchmarking-and-profiling.md`)

## 8. Stopping and backtracking

- **Backtrack, don't debug.** Several steps without tests → failure → "Go back to your last known good configuration. Replay your changes one by one." An hour of work replays in ~10 minutes; debugging forward can take two hours. [Fowler ch. 15]
- **Stop when unsure;** ship what's already better, flush the rest. [Fowler ch. 15]
- **Refactor with a partner on risky work.** "When your partner doesn't understand what you are doing, it is a sure sign that you don't either." Feathers insists on pairing for dependency-breaking without tests. [Fowler ch. 15; WELC ch. 23]
- **Scratch refactoring to learn:** refactor freely to understand, then throw it all away. Don't fall in love with the result. [WELC ch. 16]

## 9. Disagreements (Apply lines)

- **Tidy first vs tidy after.** TF ch. 21 biases to first; TF ch. 25 (time value of money) favors after. **Apply:** first when it makes *this* change cheaper or you need to understand the code; otherwise after, if you'll be back soon; else list it.
- **Reviews for tidying PRs.** TF ch. 16/18 suggests skipping review in high-trust teams; CCo ch. 24 and code-review practice review everything. **Apply:** review tidying PRs by default but keep them tiny so review takes minutes; skip only where the team explicitly agreed.
- **"Don't tell" your manager** (Fowler ch. 2) vs visible, planned work (TF ch. 16; RaS ch. 4–5). **Apply:** don't ask permission for refactoring that's part of a task — include it in the estimate; make it visible as separate commits/PRs; get explicit buy-in for anything multi-day or multi-team.
- **Rewrite vs refactor.** Fowler ch. 2 and CCo ch. 24 allow rewrites when code doesn't work; WELC ch. 24 and Fowler ch. 13 warn that replacement projects chase a moving target. **Apply:** rewrite only a component that doesn't work or can't be tested, behind an interface, with the old one as the oracle (dark comparison); never a whole system in parallel.
- **Performance work as refactoring.** RaS ch. 1 counts it; Fowler ch. 2 and WELC ch. 1 don't. **Apply:** label it optimization and measure it; refactoring may enable it.
- **Boy Scout rule vs no drive-bys.** CC2 ch. 1, ACC ch. 4, TF ch. 32 vs RaS ch. 1. **Apply:** clean code you're changing or your team owns, as separate commits; elsewhere, ask owners.
