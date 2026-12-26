---
name: code-quality
description: "Use before writing or changing source code in any language, in a file or in a chat reply, however small: a one-line fix, a new parameter, a rename, a script, a race condition in a pasted snippet. The default engineering bar: simple solutions, deep modules, clear names, honest comments, sound error handling, no code smells, race safety."
---

# Code Quality

The standard in one sentence: **write the simplest correct code, and make it easy for the next reader (human or agent) to understand and change safely.** Complexity is anything that makes a system hard to understand or modify; it shows up as change amplification, cognitive load and unknown unknowns, and it accumulates one small shortcut at a time.

## When this applies

Every time you write, edit, refactor or generate code: features, fixes, one-line changes, scripts, config-as-code. It is the standing bar, not something to wait to be asked about. Special case: a genuinely run-once, throwaway script gets a lighter bar on structure and docs, never on correctness, data safety or secrets; the mid-term speed-up from quality applies to anything that will be kept.

Not for: a dedicated review report (use **code-review**), a planned refactoring of existing code (**refactoring**), or test design (**testing**).

## Core rules

1. **Match the codebase first.** Read enough of the surrounding module to follow its naming, error handling and structure. Don't change an existing convention inside an unrelated change; if the convention is the problem, say so.
2. **Working code isn't enough.** After it works, make it right: re-read, delete what isn't needed, and leave the code as if it had been designed with this change in mind. Don't leave broken windows.
3. **Prefer deep modules.** A module (function, class, service) should hide a lot of behavior behind a simple interface. A simple interface matters more than a simple implementation: pull complexity down instead of pushing it onto callers.
4. **Hide design decisions.** Each decision (a format, a protocol, a data layout) should live in one module. If changing it means editing several places, that is information leakage.
5. **Names must be precise and searchable.** If a good name is hard to find, the design is probably unclear. Rename when understanding changes.
6. **A function does one thing, at one level of abstraction, and does it completely.** Split when you can extract a piece whose name is more abstract than its body; don't split into pieces that can only be understood together.
7. **Comments say what the code can't:** why, invariants, units, contracts, non-obvious consequences. Never restate the code, never leave commented-out code, TODOs or references to plans/tickets/phases. Public interfaces get a contract comment.
8. **Reduce the places that must handle errors.** Define errors out of existence where the semantics allow, handle them at one level, fail fast and loud on what can't be recovered from, and never swallow an error.
9. **Avoid surprises.** No magic return values, no hidden side effects, no mutating inputs, no misleading names; keep commands and queries separate.
10. **Make misuse hard.** Misuse should fail to compile, or at least fail fast; not depend on callers reading the docs. Prefer immutability, objects that can't be built invalid, specific types over strings/ints, and a single source of truth for data and logic.
11. **Decouple.** Inject dependencies, depend on interfaces, prefer composition over inheritance, avoid global state, don't chain through other objects' internals (tell, don't ask).
12. **Don't build for an imagined future.** No unused hooks, flags or abstractions; make the interface somewhat general-purpose but the implementation fit today's needs.
13. **Shared mutable state is guilty until proven safe.** Identify every piece of state touched by more than one thread, process or request, and make it unshared, immutable, or protected by the platform's primitives.
14. **Use a design pattern only to solve a problem you can name.** If the pattern adds more code than it removes and there is one real case, don't.
15. **Keep the diff scoped.** A bug fix fixes the bug; flag unrelated cleanup instead of folding it in silently. Small clean-ups in the lines you touch (a rename, an extracted helper) follow the Boy Scout rule, but go in a separate commit or are called out in the PR; never refactor and change behaviour in the same step.

Where the guidance conflicts (function size, comment volume), see the "Disagreements" notes in `references/functions.md` and `references/comments-and-docs.md`.

## Workflow

1. **Before writing:** read the neighbouring code and its conventions; for anything non-trivial, consider two designs and pick the simpler interface ("design it twice").
2. **While writing:** apply the core rules; open a reference file only when the topic comes up (table below).
3. **Before reporting done:** run `checklists/before-finishing-a-change.md`. Fix what fails, or name it as a known trade-off.
4. **Report** in at most 150 words: what changed and why, in two or three sentences; what you couldn't verify; and only the open points the user has to act on. Don't describe the tests, the helper functions or behavior that was already there; the diff shows them. If the right answer is to change nothing, say so and why; don't offer an optional rewrite.

## References (load on demand)

Open only what the task needs: usually one or two files, none when this file is enough. When a pointer names a section (§), find its heading with Grep and read only that part. Do the same in any other long file; read a short one whole.

| Topic | File |
|---|---|
| Names | `references/naming.md` |
| Functions: size, arguments, side effects, one thing | `references/functions.md` |
| Comments and interface docs | `references/comments-and-docs.md` |
| Errors and exceptions | `references/error-handling.md` |
| Objects vs data structures, immutability, types | `references/objects-and-data.md` |
| Complexity, deep modules, information hiding, red flags and smells | `references/complexity-and-deep-modules.md` |
| Coupling, dependencies, inheritance, global state | `references/dependencies-and-coupling.md` |
| DRY, orthogonality, contracts, programming by coincidence | `references/pragmatic-principles.md` |
| Variables, statement order, conditionals, loops, nesting, tables | `references/variables-and-control-flow.md` |
| Concurrency and race conditions | `references/concurrency.md` |
| Design patterns and when not to use them | `references/design-patterns-when-not.md` |
| Good/bad code pairs | `examples/good-bad.md` |

## Related skills

- **code-review**: the dedicated audit pass; it reviews against this standard.
- **object-design**: depth for object roles, construction, SOLID, inheritance vs composition, the full patterns catalog and layering; this skill keeps the short forms.
- **design-decisions**: architecture-level choices — module/service boundaries, API contracts and versioning, trade-off tables, design docs and ADRs.
- **refactoring**: smells catalog, safe step loop, tidy-first timing, legacy code and migrations.
- **testing**: test design, doubles, coverage, TDD, test smells.
- **performance**: measuring, benchmarking and profiling, caches, allocation and concurrency *costs*; this skill keeps "be naturally efficient" (`pragmatic-principles.md`) and race safety (`concurrency.md`).
- **status-update**: how to report a smell or trade-off you noticed but didn't fix.
- **never-guess**: when you aren't sure whether something is safe or correct.

- **agentic-engineering**: working with coding agents and reviewing agent-written diffs against this bar (`references/reviewing-agent-output.md`).
