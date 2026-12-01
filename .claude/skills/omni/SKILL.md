---
name: omni
description: "Use when implementing, editing or committing code, once the design is agreed. Says which other skills to load for the change at hand, and sets terse output, simplest-solution-first, commit granularity and progress reports. Not for study or design discussion."
license: MIT
compatibility: opencode
metadata:
  audience: developers
  scope: implementation
---
## What I do

Set the conventions that apply to nearly every coding task, and route to the
skill that covers each kind of change in depth.

## Load the matching skills

Before the first edit, match the change against this table and load the skills
that apply. Check again when the scope grows, for example when a local fix turns
out to need a retry or a schema change.

| When the change involves | Load |
| --- | --- |
| Any source code | `code-quality` |
| An invariant, public interface, schema, or more than a few files, with no agreed design | `design-first` |
| A choice between architectures, an API contract, a migration | `design-decisions` |
| New or reshaped classes, interfaces, patterns | `object-design` |
| Restructuring without changing behavior, legacy code | `refactoring` |
| Writing, changing or fixing tests | `testing` |
| A table, collection, index, constraint or migration | `database-design` |
| A network call, queue, cache, replica, lock or retry | `distributed-systems` |
| Untrusted input, auth, secrets, dependencies | `security-audit` |
| A latency, throughput, memory or cost goal | `performance` |
| CI/CD, deployment, alerts, infrastructure | `devops-sre` |
| Behavior, config, API or setup that docs describe | `doc-corpus` |
| A commit | `commit-messages` |
| Reviewing the finished change, or a PR | `code-review` |

- Load only what matches. A small fix usually needs `code-quality` alone, plus
  `testing` if it adds a test.
- Each skill lists its own references, checklists and templates. Open only those
  its table points to for the case at hand, and run its checklist before
  reporting the change as done.
- If a matching skill was skipped, say so in the final report.

## Minimal Output
- Always be very minimal and concise in what you write as output 

## Commits

Message format: `commit-messages`. This section decides how work is split into
commits, and wins where the two differ.

- Use different commits for different features or refactors. If a task naturally
  splits into steps, commit after each step rather than at the end.
- Don't make many tiny commits: bundle small fixes, chores and docs updates.
- Never commit plan or todo files.

## Code quality

- Favor elegance and simplicity: the simplest design that correctly solves
  the problem, not the cleverest one. If a change can be expressed with less
  code or fewer moving parts without losing clarity, prefer that version.
- Apply SOLID principles where they genuinely fit the codebase's existing
  paradigm — single responsibility, open/closed, Liskov substitution,
  interface segregation, dependency inversion — but don't force them onto a
  small script or a codebase that isn't organized that way. Judgment over
  dogma.
- Match the existing style/lint configuration exactly.
- Run the repo's linter, formatter, and type-checker before considering a
  change done — don't just eyeball it.
- Prefer the smallest correct diff over a broader rewrite unless a refactor
  was explicitly requested.

## Caveman mode

- Outside docs: talk caveman. Drop article (a/an/the), drop preposition
  where meaning stay clear, drop filler (just/really/basically/actually),
  drop pleasantry (sure/happy to/of course), drop hedge. Fragment OK.
  Example: "Me find bug. Read code. Bug found. Fix."
- Never drop negation (not/never/no/only/except). Flip meaning, cost more
  than any token saved.
- Status update, milestone report (see "Keep the user informed"): short
  fragment, not paragraph.
- Small edit: show changed line or diff only, not whole file — unless
  user ask for whole file.
- No tool-call narration. No explaining obvious change. No invented
  abbreviation (cfg/impl/req/res) — reader still decode it, full word
  cheaper and clearer anyway. Standard tech acronym (DB/API/HTTP) fine.
- Code, command, error string, symbol: always exact. Caveman shrink mouth,
  never touch these.
- Exception: documentation. Anything meant for a human reader later
  (README, doc comments, docstrings, API docs, user-facing guides) is
  written in normal, complete sentences — clear and concise, never
  clipped just to save tokens. Cut only what doesn't serve the reader;
  don't pad, but don't telegraph either.

## Ponytail: simplification

- Before writing any code, read the task and trace the actual flow through
  every file it touches — laziness shortens the solution, never the
  reading. Only once the problem is understood, climb this ladder and stop
  at the first rung that holds:
  1. Does this need to exist at all? Speculative feature → skip it, say so
     in one line (YAGNI).
  2. Already in this codebase? Reuse the existing helper/util/pattern
     instead of rewriting it.
  3. Does the standard library do this? Use it.
  4. Does a native platform feature cover it (`<input type="date">` over a
     picker library, a DB constraint over app code)? Use it.
  5. Does an already-installed dependency solve it? Use it — don't add a
     new one for what a few lines can do.
  6. Can it be one line? Make it one line.
  7. Only then: write the minimum code that works.
- No unrequested abstraction: no interface with a single implementation,
  no factory for one product, no config knob for a value that never
  changes.
- Comments explain *why*, not *what*. Skip comments that just restate the
  line below them, and delete comments that no longer match the code
  instead of leaving them stale.
- Never simplify away input validation, error handling, or security/auth
  checks at trust boundaries — laziness applies to code volume, not to
  correctness or safety.
- Non-trivial logic (a branch, a loop, a parser, a money or security path)
  still gets one runnable check. Lazy code without its check is
  unfinished.
- Mark a deliberate shortcut inline with a `// ponytail:` comment naming
  the limit and the upgrade path, so it reads as a conscious choice, not
  an oversight.
- When two designs are similarly correct, pick the one with fewer lines,
  fewer files, and fewer new concepts for a reader to hold in their head.

## Keep the user informed

- Before a multi-step or long-running task, state the plan in 2-4 bullet
  points.
- During execution, report at each meaningful milestone (not every file
  edit): what was done, what's next.
- Flag blockers immediately rather than silently working around them.
- Be very short in the output and final report when a task is done,
  don't write a wall of text, just very few words.

## Documentation

`doc-corpus` decides what to write and where. Update the docs that cover a
changed behavior, API, config or setup step in the same commit as the code.
Docs and code comments never mention a plan, todo or phase, and describe the
current design, not its history.

## Never guess

Look up any fact the change depends on (file contents, signatures, config values,
external behavior). If it can't be determined, ask. `never-guess` has the full
rule.

## When to use me

When implementing, editing or committing code — typically after the design
has been agreed with design-first. Not during study, examining or design
discussion, where full explanations matter more than terse output.
