# Testing legacy and third-party code

The safety-net procedure (legacy change algorithm, seams, where to test via effect sketches and pinch points, the minimum characterization-test recipe, sprout/wrap, dependency-breaking techniques) is owned by **refactoring** `references/legacy-code-seams.md`; use it for the *how to get it under test*. This file covers the test-design depth on top. Contents: 1. Characterization tests in depth · 2. Sensing with fakes · 3. New code in an untestable class · 4. Golden/snapshot tests · 5. Third-party code: learning and boundary tests · 6. Bugs found while testing old code · 7. Disagreements

## 1. Characterization tests in depth

- **Characterize what the code does, not what it should do.** *Why:* in a deployed legacy system, behavior someone depends on matters more than the spec; making "find all the bugs" the goal means never finishing. [WELC ch. 13]
- **Write them for the area you'll change, then for the specific things you'll change, then (for extract/move) for the existence and wiring of each behavior you move, exercising every type conversion on the path.** *Why:* a double → int truncation passes tests that only use whole numbers; the most valuable characterization tests exercise one path and each conversion on it. [WELC ch. 13]
- **To characterize a class:** start with the simplest thing it does and follow curiosity; use a sensing variable (temporary field) to confirm a test reaches a tangled branch; list what could go wrong and test it; try extreme inputs; look for invariants and test them. [WELC ch. 13, 22]
- **Ask whether a test could pass without executing the branch you're relying on; if so, sense it or tighten the inputs.** [WELC ch. 13]
- **Order characterization tests as documentation: main intent first, then idiosyncrasies.** *Why:* they become the reader's guide to the code's real behavior. [WELC ch. 13]
- **Stop when the tests would catch mistakes in your planned change; if you can't get that confidence, change the code a different way.** [WELC ch. 13]
- **Use the legacy implementation as the oracle for expected values when rewriting or refactoring an algorithm.** Hardcode the values it produces. [UT ch. 11; CCo ch. 22]
- **Before using an untested legacy method, write tests for it (method use rule).** [WELC ch. 13]
- **Check coverage is adequate, not just present, before a big refactor:** reliable (no flakes), resilient (not coupled to implementation), several levels (unit, integration, E2E). *Why:* two tests gave 100% line coverage of `primeFactors` and still missed negatives and 2. [RaS ch. 3]

## 2. Sensing with fakes

- **Break a dependency for one of two reasons: sensing (you can't see what the code computes) or separation (you can't run it in a harness).** Fakes are the main sensing tool. [WELC ch. 3]
- **Extract the outside-world call behind an interface, pass a fake that records what it was asked (`FakeDisplay.getLastLine()`), and hold the fake by its concrete type in the test.** *Why:* the code under test sees only the interface; the test needs the recording query. [WELC ch. 3]
- **A fake-based test is a real test of one thing.** *Why:* it tells you how `Sale` drives the display — not the pixels — and if the bug isn't in `Sale`, that localization saves hours. [WELC ch. 3]
- **Simple fakes suffice in most cases; reach for mocks when you'd write many fakes.** Depth on choosing doubles: `mocks-and-test-doubles.md`. [WELC ch. 3]
- **In procedural code with no seams, start with a large pinch-point test (link seams if needed), then narrow.** [WELC ch. 19]

## 3. New code in an untestable class

- **Put new behavior in a new, unit-tested class (or method) and call it from the legacy code; don't add more untested logic to the untestable class.** *Why:* the new behavior gets full tests immediately; the legacy part stays as untested as before, no worse. Mechanics and the sprout/wrap trade-offs: refactoring `legacy-code-seams.md`. [EST ch. 11; WELC ch. 6]
- **Separate pure logic from the dependency call when you add to procedural code** (build the command, then send it). [WELC ch. 19]

## 4. Golden / snapshot tests

- **Use golden (snapshot) tests to pin legacy output during a refactor, then replace them with focused tests.** *Why:* they catch any change, but when they fail it's hard to tell why, and they can be fragile or flaky (timestamps, ordering). [GCBC ch. 11; WELC ch. 13]
- **Scrub nondeterministic parts (timestamps, IDs, ordering) before comparing, and keep snapshots small enough to review.** (Reviewer judgment, from the fragility caveat in GCBC ch. 11.)
- **Comparing old and new outputs on real traffic (A/B diff tests) is the larger-scale version;** a human must approve each diff, and noise must be removed (A-A runs). [SEG ch. 14]

## 5. Third-party code: learning and boundary tests

- **Learn a new library with learning tests: call it the way your code will, as controlled experiments, before wiring it into production code.** *Why:* learning and integrating at the same time means long debugging sessions not knowing whether the bug is yours or theirs. [CC2 ch. 26]
- **Keep them as boundary tests and run them on every upgrade.** *Why:* they flagged packaging changes in a Python 2 → 3 migration while confirming behavior was preserved; without them teams stay on old versions too long. [CC2 ch. 26]
- **Wrap the library in your own adapter and integration-test the adapter against the real library; mock the adapter elsewhere.** [UT ch. 9; EST ch. 6; SEG ch. 13]

## 6. Bugs found while testing old code

- **Never-deployed code: fix the bug. Deployed code: someone may depend on it; keep the characterization test, mark it suspicious, and escalate before changing behavior.** *Why:* "fixing" depended-upon behavior during a refactor is a breaking change nobody reviewed. [WELC ch. 13]
- **Keep behavior fixes out of the refactoring change** (one hat at a time — **refactoring** `safe-process.md`). [GCBC ch. 10; WELC ch. 13]
- **Every bug fix ships with the test that would have caught it.** [PP Tip 94; Fowler ch. 4; SEG ch. 12]
- **New code replacing old code must produce the old results on old data (except where the old was wrong).** [CCo ch. 22]

## 7. Disagreements

**Testing private methods in legacy code.**
- Positions: never test private methods; extract instead [UT ch. 11; CCC ch. 20; GCBC ch. 11]; in legacy code, if you must test a private method it probably belongs on another class; making it protected and testing through a testing subclass is a fair trade, but don't keep reflection-based tests [WELC ch. 10].
- **Apply:** in new code, extract. In legacy code you can't restructure yet, a protected/package-private seam with a test is acceptable as a temporary scar with a ticket to extract the class; never reflection into privates.
