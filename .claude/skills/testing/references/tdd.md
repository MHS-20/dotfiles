# Test-driven development and other testing disciplines

**Contents:** 1. The cycle · 2. Moving through the cycle · 3. Disciplines that work as well · 4. When to use TDD (and when not) · 5. Schools: inside-out vs outside-in · 6. TDD doesn't replace systematic testing · 7. Pitfalls · 8. Disagreements

## 1. The cycle

- **Red → green → refactor, in that order, every time.** Red: a failing test (a compile failure counts). Green: just enough production code. Refactor: remove duplication (especially between test and code), hardcoded values, unidiomatic code, in production *and* test code; if a test breaks while refactoring, get back to green before going on.
- **Two guardrails:** write production code only to fix a failing test; refactor only when green. *Why:* code written "in case we need it" never gets a test and adds arbitrary complexity; refactoring on red mixes two failure causes.
- **Keep a feature/test list; work one item at a time, add new cases and cleanups to the list as you discover them, cross them off when done.** *Why:* it keeps focus on the next small step without forgetting corner cases, follow-up refactors or shortcuts you took ("rate is hardcoded").
- **See the new test fail for the expected reason before making it pass.** Run all tests; the only failure should be the one you just wrote.
- **Commit on green, often.** *Why:* a green commit is a safe point to revert to; with every change minutes away from green, debugging becomes "revert and redo".

## 2. Moving through the cycle

- **Choose the step size: fake it (return the expected constant), then triangulate or remove the duplication between test and code; take the obvious implementation directly when you're confident; slow down to tiny steps when you're not.** *Why:* the goal is a pace you control: "speeding up when we can, slowing down when we should."
- **Write the test the way you wish the API looked, even if nothing exists yet; let each failure message drive the next small change.** A test may introduce several not-yet-existing concepts when you're confident.
- **Design between cycles: after green, ask what the domain is telling you (a missing `Portfolio`, a `Bank` that should own exchange rates).** *Why:* TDD gives a natural pause for design; tests alone don't produce good high-level design.
- **Write a better failing test before going green when the failure is unreadable.** *Why:* "Money@0x10f3c != Money@0x10f3c" tells you nothing; a readable `toString` does.
- **Split a feature that's too big for one test into a simpler one first** (same-currency addition before mixed currencies).
- **Don't move the goalposts: when the code's result differs from the test's expectation, fix the code, unless the requirement truly was wrong.**
- **Test-drive even small changes and the error paths (write an error "wish list" first: explicit error, all problems reported, no partial result returned).**
- **For a bug fix, the failing test that reproduces the bug comes first.**
- **In legacy code: get the class under test, write a failing test, make it pass without changing existing code if possible, remove duplication, repeat.** Mechanics of getting there: **refactoring** `legacy-code-seams.md`.

## 3. Disciplines that work as well

| Discipline | Rule | Cycle |
|---|---|---|
| TDD (three laws) | No production code without a failing test; no more test than fails; no more code than passes | Seconds |
| TCR (test && commit \|\| revert) | Green auto-commits, red auto-reverts; tests needn't come first | Seconds | CC2 ch. 14 |
| Small bundles | Write a small bundle of code and tests in any order; finish with high coverage and all tests green | Minutes |
| Test-first / test-during | Tests before code by default; write code, then its tests, as a fallback; never "later" | Minutes |

- **Any of these yields: little debugging, trustworthy low-level documentation, a suite you can deploy on, and decoupled design — if honored (small steps, every branch tested).** *Why:* with test-after, the module that was hard to test gets skipped, the suite has holes, and a green run means nothing.

## 4. When to use TDD (and when not)

- **Use TDD when the design or implementation is unclear, the problem is complex or unfamiliar, or for bug fixes.** *Why:* small tests let you learn the requirement as you go, and you get the design feedback early, when changes are cheap.
- **When there's nothing to learn, coding first is fine, but write the tests promptly, in the same session.** "Never leave it until the end of the day or the end of the sprint." "Test Later" really means "Test Never."
- **Expect TDD's evidence to be mixed:** fewer defects in some industrial studies (Microsoft: 40–90% lower pre-release defect density), inconclusive in others; benefits may come mostly from small steady steps and from writing tests at all.
- **Disciplines aren't to be followed blindly;** some code is impractical to test-drive (pixels on screen, subjective output like "does this font look right"). Keep it thin.

## 5. Schools: inside-out vs outside-in

- **Classicist / Detroit (inside-out):** start with entities and business rules, add layers on top, use real collaborators. **London / mockist (outside-in):** start at the UI or controller, use mocks to discover collaborators and their interfaces, implement inward.
- **"In the Detroit school, if an object is hard to test, then it's hard to use; in the London school, if a dependency is hard to mock, then it's hard to use for the object that'll be using it."**
- **Know the cost of outside-in mocks: they couple tests to the collaborations they were used to design.** *Why:* over-specification is the main objection to London-style suites.

## 6. TDD doesn't replace systematic testing

- **After the TDD loop, switch to testing mode: specification-based, boundary, structural and property-based testing on the same code.** *Why:* TDD focuses on the happy path and the business rules to guide development; its suites are not as strong as systematically designed ones. Reuse the TDD tests as the starting point, in short interleaved cycles.
- **Tests from TDD still need cleaning:** generalize near-duplicates into parameterized tests, delete redundant ones (a test that only references a class name).

## 7. Pitfalls

- **Don't become a slave to TDD:** chasing 100% coverage, redundant tests, bottom-up designs.
- **Stop regularly and look at the big picture; don't polish easy pieces under the glow of green bars.** *Why:* a TDD Sudoku solver refined its board model through five blog posts and was abandoned; a design-first constraint-propagation solution got there directly. "Unless you have a destination in mind, you can end up going in circles."
- **Build end-to-end slices, not layers.** *Why:* neither top-down nor bottom-up works when you don't know the problem yet; small end-to-end pieces let you learn and get feedback.
- **TDD verifies low-level design; it doesn't produce architecture.** "I have seen some pretty bad designs implemented with TDD." Think strategically first ("hammock time"), then go tactical.

## 8. Disagreements

**How strict?**
- Positions: the three laws, seconds-long cycles, as the core discipline (though TCR and small bundles are "as effective, or nearly"); always write the production code to fix a failing test; a pragmatic "no" to 100% TDD; test first is best in most circumstances, test during as fallback; few engineers do it in practice, pick and choose; test-first is "one of the most beneficial software practices" but no panacea.
- **Apply:** tests ship in the same change as the code they cover, always. Test-first for bug fixes, unclear requirements and tricky logic; small bundles (code + tests in minutes, all branches covered) is an acceptable default elsewhere. Never defer tests to a later task.

**Tests as design tool vs bug finder.**
- Positions: TDD is primarily a design technique; the tests are a bonus; "testing is not about finding bugs," the benefit is thinking about tests; "software testing is all about finding bugs"; tests' main goal is sustainable change.
- **Apply:** use the TDD loop for design feedback while building, then test deliberately to find bugs (`designing-test-cases.md`); the resulting suite's job is to make change safe.
