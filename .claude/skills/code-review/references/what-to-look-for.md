# What to look for

Review in this order. Higher items matter more. Don't spend effort on lower items while higher ones have open problems.

**Contents:** 1. Context and scope · 2. Correctness · 3. Security and data · 4. Design fit · 5. Comprehension · 6. Tests · 7. Simplification · 8. Concurrency · 9. Style, rules and readability · 10. Smells (spot it in a diff) · Focus by change type · Obvious / expected / tough issues

**Pace.** Review in sessions of 25–45 minutes and never more than about 60. After that, attention drops and you start missing things. Split a long review across sessions instead of skimming.

## 1. Context and scope

- **Is the change focused on one logical piece of behavior?** If it mixes a feature with a refactor or unrelated fixes, ask for a split. *Why:* mixed changes are hard to review and hard to roll back.
- **Does the PR say why the change was made** (or link to where that is explained)? If not, ask before judging the code.
- **Does the code match the stated intent and the acceptance criteria?** Code that solves the wrong problem or only part of the request is a *tough* issue (see the end of this file).
- **Is the change needed at all?** Code is a liability. Check whether an existing utility or library already does this. Deleting dead or obsolete code is one of the best changes there is.

## 2. Correctness

- Does the code do what the description, comments, tests or spec say it should?
- **Passing tests don't prove correctness.** A PR with a clear description, a linked ticket and green tests can still read from the wrong cache. Review catches the bugs that tests and static analysis don't.
- Walk through at least one realistic input and one edge case (empty, null, zero, max, a second concurrent call) by hand. If the checks aren't automated, pull the branch and run it.
- Are there scenarios or edge cases the author missed?
- Is there history or nuance you know about that the change ignores? Examples: a past incident, a deprecated API, a hidden caller, a framework quirk, a customer with an unusual setup.
- Flag anything that doesn't look right even if you can't prove it's a bug yet:
  - a name that doesn't match the behavior
  - an inverted-looking condition
  - a comment that contradicts the code
  - a swallowed exception ("very rarely correct to do nothing in response to a caught exception")
  - an unused return value
  - a test that asserts something trivial
- Flag dead code, unreachable branches, and copy-pasted blocks that were only partly adapted (stale comments are a sign).
- **Resources and errors.** Are memory, connections, file handles and I/O released on every path, including error paths? Are errors handled the way the rest of the codebase handles them?
- **Risky code needs logging.** Ask: if this goes wrong in production, will the logs show that it went wrong and why?

## 3. Security and data

- **Secrets and sensitive data block the PR.** Look for API keys, connection strings, plain-text credentials, card or bank numbers, home addresses and medical data. Then:
  - Rewriting git history is not enough. Anything that was pushed counts as exposed, so the credential must be rotated.
- Look for vulnerabilities that automated scanners can't see, plus any industry security standard the change breaks.
- **Dynamic access driven by data is a hidden attack surface.** Examples: reflection, `getattr(obj, name)`, or a dynamic dispatch where the name comes from an RPC, a request or a datastore. One weak validation becomes a security flaw that nobody can find by searching the code. Ask for explicit code.
  - *Exception:* this is valid in very limited cases.
- For deep security review, use the **security-audit** skill: `checklists/security-review.md` for the pass, `references/security-review-method.md` for rating and writing findings, `references/common-vulnerabilities.md` for the quick catalog.

## 4. Design fit

- Does the change fit the larger system and its existing patterns, or does it introduce a second way of doing something?
- **New patterns, libraries or tools need agreement before the PR.** Introducing one without prior discussion is a *tough* issue. Raise it as `needs rework:` and move to a direct conversation.
- Will this be easy to maintain? Does it add technical debt? Could the team maintain it? (These are the owner's questions.)
- Look for "workaround" or "temporary" code. Ask about the thinking behind it, and ask for a ticket that tracks the permanent fix. A hack can be fine if it is explained.
- Does it follow the agreed design, if there is one? Don't reopen settled design decisions; raise them only if the code shows the design is broken.
- Platform assumptions: does it add a dependency or a path that won't run "out of the box" for other developers or other platforms?
- SOLID: see `solid.md`. Class structure, hierarchies and patterns in depth: **object-design** `checklists/class-design-review.md`.

## 5. Comprehension

- Can you understand the code without the author explaining it? Are there parts you had to reread? Would someone who isn't familiar with this codebase understand it?
- A reviewer's confusion is a valid finding ("the customer is always right"). The fix may be structure, naming or a comment, not necessarily a different approach.
- **Optimize for the reader, not the writer.** Code that is tedious to type is better than code that is hard to read. Prefer the verbose `if` over a dense conditional expression when it reads better.
- **Intent should be visible where the code is called.** A reader at the call site should be able to tell what happens without opening the implementation ("local reasoning"). Examples:
  - `override` annotations
  - explicit ownership transfer (`std::move` of a `unique_ptr`)
  - named arguments where the language has them
- **Some places must have a comment:** switch fall-through, an intentionally empty `catch`, and non-obvious metaprogramming.
- **Avoid error-prone and surprising constructs.** Power features (reflection, heavy metaprogramming, clever operator tricks) may be clear to their author. They won't be clear to the maintainer, or to an SRE debugging an outage in a language they barely know.
- **Naming:** a method that can only be understood by reading its comment needs a better name.
- Is the code consistent with the rest of the codebase? Consistent code is easier to read, review and refactor with tools.
- Prefer simple over clever. A shorter version built on bitwise tricks or cryptic names is not an improvement.

## 6. Tests

- Does a behavior change come with updated tests for the new behavior?
- Does a bug fix add a test that would have caught the bug?
- Does new code (greenfield) have tests for every public entry point, and do they fail when the code's assumptions change?
- Does an optimization come with benchmark numbers?
- Do the tests assert real behavior rather than implementation details or trivial facts? Tests written only to raise coverage don't count.
- Does a significant new use case lack a test?
- Depth (doubles, brittleness, flakiness, naming, coverage, case design): **testing** `checklists/before-merging-tests.md`.

## 7. Simplification

- Could each function or module be shorter or clearer without losing behavior?
- Could hand-rolled logic be replaced by one well-named function, a library already in the codebase, or a built-in language feature? (A 50-line change that becomes 5 lines with an existing library is worth raising.)
- Is there unnecessary indirection, such as a wrapper that only calls one function, an interface with a single implementation and no planned second, or a config option nobody sets? (See the Speculative Generality, Middle Man and Lazy Class smells below.)

## 8. Concurrency

Re-check anything touching shared state against the concurrency guidance in the code-quality skill: races, check-then-act, missing synchronization, lock ordering, and non-atomic updates to shared collections.

## 9. Style, rules and readability

- **Tell rules apart from guidance.**
  - A rule is a "must" from the team's style guide or working agreement. Breaking one is `align:` and blocks, with a link to the rule.
  - Guidance is a "should". A deviation from it is a non-blocking suggestion, unless it causes a concrete problem.
- **Cite the rule, don't assert taste.** Link the exact style-guide entry so the author learns the reason behind it. If you can't find a rule or a concrete cost, it's a preference: `nitpick:` at most, or drop it.
- **Consistency goes local first.** The file's norms come first, then the team's, then the project's, then the codebase's. Don't ask for a change that breaks consistency with the surrounding file in order to match a distant convention.
- **Don't make a PR fix old code.** Existing code that predates a newer rule isn't this PR's problem. Suggest a separate cleanup (`levelup:`) if it matters. Perfect consistency across an old codebase costs more than it's worth.
- **Legitimate exceptions to a style rule:**
  - a measured performance need
  - interoperability (for example, mimicking a standard-library API's naming)
  - generated code
  - short-lived experimental code that can't reach production

  Exceptions for preference ("the name is too long", "our project does it differently") aren't legitimate.
- **Formatting belongs to tools.** Formatting and lint findings in a review mean the tooling is missing.
  - Say so once, and suggest the formatter or lint rule. Don't comment on each instance.
  - If the same mechanical comment comes up more than three times, propose a lint rule.
  - *Exception:* hand-formatted data, such as a matrix, can beat the formatter.
- **Readability review is mentoring, not gatekeeping.** When reviewing for idioms (language idioms, structure, API design, library use, docs, tests), teach. Explain the idiom and link it. Don't win the argument.

## 10. Smells (spot it in a diff)

Use smell names to make findings precise: "Feature Envy: `Invoice.total()` reads five fields of `Order`". The fix names a refactoring.
- There are no numeric thresholds: "no set of metrics rivals informed human intuition". Report a smell only when you can name its cost in this change.
- *Owner:* the full catalog lives in the refactoring skill, `references/smells-catalog.md` (see `_shared/rule-owners.md`). This is the reviewer's short form.

| Smell | Sign in the diff | Suggest | Don't flag when |
|---|---|---|---|
| Duplicated Code | Same structure added in a second place, or a block copied with small edits | Extract a function, pull it up, or replace with the clearer algorithm | The similarity is coincidental (the copies will change for different reasons) |
| Long Method | You want a comment to explain a block; nested conditionals or loops | Extract a function named after the intent; decompose the conditional | Length isn't the test: "semantic distance between what the method does and how it does it" is |
| Large Class | New fields keep being added to an already big class | Extract a class from the fields that belong together | — |
| Long Parameter List | A signature grows by another parameter | Pass the whole object, or introduce a parameter object | The callee must not depend on the bigger object. Then unpacking is right, but watch how often the list changes |
| Divergent Change | One class edited for unrelated reasons (DB change *and* pricing change) | Split by reason for change | — |
| Shotgun Surgery | One logical change touches many classes with small edits | Move the pieces into one place | — |
| Feature Envy | Method mostly reads another object's data | Move the method, or the envious part, to the data | Strategy/Visitor deliberately keep behavior apart. The rule is "put things together that change together" |
| Data Clumps | Same 3–4 values passed together in several signatures | Introduce a type for them | — |
| Primitive Obsession | Money as `float`, ranges as two ints, phone or ZIP as raw `string`, type codes | Introduce a small value type | — |
| Switch Statements | A switch on a type code, repeated in several places | Replace the conditional with polymorphism | Only a few cases, in one method, not expected to change: polymorphism is overkill |
| Parallel Inheritance | A new subclass here forces a new subclass there | Make one hierarchy refer to the other | — |
| Lazy Class / Speculative Generality | A class or hook "for later"; only tests use it; unused parameters | Inline it or delete it (with its test) | A second use is planned in an agreed design |
| Temporary Field | A field that is set only in some code paths | Extract a class or method object; use a null object | — |
| Message Chains | `a.getB().getC().getD()` in the new code | Move the using code down the chain, or hide the delegate | Hiding every link creates middle men |
| Middle Man | Half of a class's methods only delegate | Remove the middle man and call the real object | Delegation for encapsulation is normal; flag only the excess |
| Inappropriate Intimacy | Reaches into another class's internals; subclass depends on parent internals | Move members; replace inheritance with delegation | — |
| Data Class | Only fields and getters/setters, with the logic elsewhere | Move the behavior onto the data; drop setters that shouldn't exist | DTOs at a boundary are meant to be dumb |
| Refused Bequest | Subclass ignores or overrides inherited behavior | Push the behavior down; use delegation | "Nine times out of ten... too faint": flag only when the subclass refuses the parent's *interface* |
| Comments as deodorant | A comment explains *what* a block does | Extract or rename so the comment becomes unnecessary | The comment explains *why*, or marks real uncertainty |

The "DTOs at a boundary" exception in the Data Class row is reviewer judgment, not sourced.

## Focus by change type

| Type | Extra focus |
|---|---|
| **New code (greenfield)** | Is it needed at all? Does it match the agreed design? Are all public entry points tested? Ownership, docs, CI set up |
| **Behavior change or optimization** | Is it necessary? Does it improve the codebase? Updated tests; benchmarks for optimizations |
| **Bug fix** | Does it fix the reported bug, and only that? Is there a regression test? Edge cases near the bug? Before/after evidence |
| **Refactor** | No behavior change; kept separate from feature work; tests still pass unchanged |
| **Generated or large-scale change** | Comment only on problems specific to this code, not on the tool. Don't expand the scope. A one-line change repeated across hundreds of files can be easy to review |
| **Rollback** | Small and atomic; check nothing has started depending on the change being reverted |
| **Built in a pair or mob** | Still needs review. Look with fresh eyes at the key decisions, at fit with the rest of the codebase, and at team standards, all of which pairs and mobs tend to miss. Check that the "why" is written down |

## Obvious / expected / tough issues

Sort what you find, because each kind is handled differently:

| Kind | Examples | Handling |
|---|---|---|
| **Obvious** | Abandoned TODOs, typos, unused variables, commented-out or debug code (`console.log`), stale comments, lint and style violations | Tooling should catch these before review. Mention them once and suggest the precheck. Don't let them crowd out real findings |
| **Expected** | Readability, complexity, security, smells, naming, approach consistency, performance at scale, edge cases, logging, hacks, outdated practice, reinvented utilities, coverage, known pitfalls | The normal content of a review: sections 2–10 |
| **Tough** | PR too large to review, wrong high-level approach, new pattern or library without agreement, requirements not met or misunderstood, subtle bugs that need deep history | Lead the report with these as `needs rework:`. Offer a direct conversation. The choice is between rework (a later date) and knowingly accepted tech debt (record it with a ticket); state that trade-off, don't decide it silently |
