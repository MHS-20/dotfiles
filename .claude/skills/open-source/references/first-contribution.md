# First contribution

Contents: 1 Beginner actions, not beginner issues · 2 Build context first · 3 Pick a change likely to merge · 4 Find opportunities (COIL) · 5 Claiming an issue and asking first (disagreement) · 6 Working in an unfamiliar codebase · 7 Docs as a first contribution · 8 Fear and rejection

## 1. Beginner actions, not beginner issues

- **Choose an action you can do today, not an issue someone pre-sorted for you.** A ladder, cheapest rung first:
  1. Read one issue a day, and comment once something useful comes to you ("floss one tooth").
  2. Reproduce a reported bug and post the exact steps.
  3. Check whether an old bug still exists on main, then report back or ask to close it.
  4. Fix a doc that contradicts the code, or add a missing example.
  5. Make a small, provably correct code fix (a regression, a typo, a deprecation warning).
  6. Build a feature (proposal first; see §5).

  *Why:* waiting for a gift-wrapped "beginner issue" is a passive mindset that never starts. Finding the opportunity is half the work, and maintainers can't judge what's easy for you.
- **Be an active bystander.** Act as if nobody else will. A "someone should report this" thought means you report it.
- **Break "contribute to open source" into closed tasks.** It's an open game with no finish line; "comment on issue #123 today" is a task you can complete.
- **Contributions don't have to be code:** docs fixes, tests, issue moderation, PR reviews, translation, reproductions.

## 2. Build context first

- **Read the written rules before touching code:** README, CONTRIBUTING, CODE_OF_CONDUCT, GOVERNANCE, the issue/PR templates, and other ALL-CAPS files. *Why:* the classic waste is "an hour fixing a bug and making a patch only to find that they do not accept pull requests without an associated issue open for discussion first."
- **Look in particular for:** whether a CHANGELOG entry and tests are required; the support policy (no patches to end-of-life versions); manual style rules; where discussion happens (chat, mailing list, external tracker, RFC process); explicit calls for help ("help reproduce on Windows").
- **Learn the unwritten rules from precedent.** The docs are "the written law", reviewers are the judges. Read 5–10 recently merged PRs (why merged? linked to an issue?) and 5–10 closed-unmerged ones (what blocked them?). *Why:* rules like "no features in the monkeypatch library except ones Rails itself uses" exist only as a pattern of decisions.
- **Pre-empt repeated review comments.** When a maintainer keeps leaving the same comment (the ✂ for double blank lines), apply it to your own PRs and point it out on others'.
- **Pick a maintainer to learn from, and don't copy a sharp, overworked one.** "Part of the value you bring to the table is being able to show up as a whole contributor."
- **"Follow every single point in their guidelines... Don't try to skip steps because you think you know better."**

## 3. Pick a change likely to merge

A change has better than average odds if you can answer yes to at least one of these, and it doesn't mix concerns.

| Question | Example | Note |
|---|---|---|
| Small? | the 3-line Thor `exit_on_failure?` deprecation fix, with links | Dozens of files and hundreds of lines in a first PR is "a tough road ahead" |
| Provably correct? | docs say returns 2, code returns 3; a regression; a spelling fix | spelling is provable, grammar is contested ("the Oxford comma") |
| Housekeeping? | red suite, flaky test, missing new runtime in CI, deprecation warnings, untested main paths, linter warnings | "The more likely your change is to reduce the work a maintainer would otherwise need to do, the more likely it is that it will be accepted" |
| Precedent? | link a similar merged PR | "People change their minds all the time"; precedent helps, it doesn't guarantee |
| Public support? | upvoted Stack Overflow question, blog post, several duplicate issues | answers the maintainer's real question, "is this a problem worth my time to solve" |
| No unrelated changes? | bug fix only, no reformat, no "new pattern you just learned" | "If you've got to start somewhere, start somewhere else" than formatting/refactor PRs |

- **Remember that code is a puppy, not a gift.** "Code is always a liability. Always." Every line you add is one the maintainer feeds for years. Sell the outcome: "Why will the maintainer who merges your code have a better day?"
- **Split behavior changes from refactors into separate PRs.** *Why:* if the refactor is rejected, the fix can still merge. (Refactoring mechanics → **refactoring**.)
- **Prefer fixes proportional to the pain.** A pothole needs a phone call, not a new road.

## 4. Find opportunities (COIL)

**C**ontext (observe problems) → **O**pportunity (brainstorm fixes; "pick the most likely option to be merged") → **I**mplementation (the code, the issue, the doc) → **L**oop (zoom in on code or out on the problem when stuck).

- **Keep a pain log at work.** "Successful contributors take notes while they work. When they hit something painful, they jot it down." Then turn entries into issues or PRs (the Euler's-number docs fix).
- **Report potholes even when you can't fix them.** "Sometimes showing up and making a bug report on the issue tracker is enough."
- **Go beyond your own pain.** Ask co-workers and support what hurts, then judge impact and urgency. "Maintainers will prioritize changes that help the most common cases or prevent the most catastrophic ones" (the Rails guard against dropping a production database).
- **Separate generating ideas from choosing one,** and reframe: "is there a way to avoid having this problem in the first place?"
- **Anticipate objections before proposing** (e.g. don't expose route info in production).

## 5. Claiming an issue and asking first (disagreement)

| Position |
|---|
| Ghosting after "I'll take this" is so common that the author ignores claims and works anyway; worst case is two PRs and a good discussion |
| Some projects reject PRs without a prior issue; read CONTRIBUTING |
| No guidelines → "directly contact the author and ask for permission to create a pull request... the bare minimum etiquette" |
| Read past issues first, then include everything maintainers ask for |
| A large first PR to an unfamiliar repo is "a tough road ahead"; the author built a library first and upstreamed later |

**Apply** (thresholds are reviewer judgment):
- *Small, provably correct fix* (typo, doc/code mismatch, regression with a test, under ~50 lines): open the PR directly unless CONTRIBUTING demands an issue first.
- *Anything else* (new behavior, a public API change, > ~100 lines, touching core design): **open or comment on an issue with your proposed approach first, and wait for a maintainer's signal.** Don't post a bare "can I take this?". Post a plan they can say yes or no to.
- *Issue already claimed*: if the claimant was active in the last ~2 weeks, ask them, not the maintainer ("@x are you still working on this? happy to help or pick it up"). If it has been stale longer, say you're starting and link your draft PR early.
- *No guidelines at all*: follow SSSE. Only send a fix you already have, and ask first.

Scripts: `examples/scripts-and-scenarios.md` §1.

## 6. Working in an unfamiliar codebase

- **Start slow, gather context, iterate**, and timebox exploration ("a few timeboxed hours").
- **Get the test suite running first,** using the project's own instructions. If those instructions are wrong, fixing them is your first contribution. The best time to write or fix a setup tutorial is "when you first join".
- **Find how the code is called before changing it:** class-level docs → tests (raise an exception in the method and run the suite; the failures are your usage examples) → reflection (`caller`, `method(:x).source_location`, or your language's equivalent) → specific searches (`Pathname.new`, not `Pathname`) → exercise it from your own app pointed at a local checkout of the library. Timebox 15–30 min.
- **Find a test to copy for your fix:** tests in the commit that broke it; raise near the change and see what fails; blame history of the file.
- **Understand before you judge.** Engineers reach for "this is bad!" too fast in unfamiliar code (Chesterton's fence).

## 7. Docs as a first contribution

Docs are usually easier than code to start with, and "Documentation can be an easy source of contribution opportunities".

| Doc change | Odds |
|---|---|
| Fix a typo or a broken link | high, quick win |
| Add an example where there is none | "usually a safe bet that maintainers will accept" |
| Make an example runnable/copy-pasteable | little resistance; may need to explain why |
| Add a second example | needs a reason (e.g. documents another argument) |
| Rewrite an example as a "real task" or for "best practice" | subjective, bikeshed risk; argue from the project's own precedent ("Other examples are showing error handling, we should add it here, too") |
| Fix docs that contradict the code | guaranteed opportunity, but first confirm you're on the latest release and the docs target that release |

- **Put the answer where you first looked.** If you searched the reference docs and found the answer on Stack Overflow, add it to the reference docs. Euler PR: "I was using CMD+f to search for 'Euler' and did not find it. If we add the full name for this constant, it will be easier to search for and find."
- **Write a doc rewrite's PR as a bug report:** what failed for the reader, and what you changed. Get a peer to read it first. Before sending, check yours is "meaningfully different and better than the original".
- **Don't add your own company's niche use case to general docs.** It's too specific.
- Doc-writing rules for code comments (why not how, document errors and side effects) → **code-quality** `references/comments-and-docs.md`.

## 8. Fear and rejection

- **Expect most attempts not to merge.** "The majority of pull requests do not get merged or accepted." Even the best "bat 300". Treat each rejection as context gained for the next one.
- **The usual first-timer problem is getting attention, not being yelled at.** Handling silence: `issues-and-prs.md` §8.
- **Ignore gatekeepers.** "If you can write a line of code and make it work, you're a developer." Impostor feelings come from working in public. Set your own goals and don't compare.
- **Have someone check the tone of your first comment** if you're nervous.
