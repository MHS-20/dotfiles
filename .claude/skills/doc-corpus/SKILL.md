---
name: documentation-corpus
description: "Use whenever a feature or fix is confirmed working, and whenever documentation is written, reorganized or reviewed (README, docs/, guides, API reference, ADRs, runbooks, changelog). Decides what to write and where, keeps docs true and consistent, and includes the writing rules."
---

# Documentation corpus

Documentation that describes old behaviour misleads its reader, which is worse
than a missing page. This skill keeps a project's documentation true, findable
and consistent.

## When this applies

- A feature or fix is finished and verified.
- Documentation is requested, written, reorganized or reviewed.
- Existing docs turn out to be wrong during other work.

**Before writing or editing any page, read
[references/writing-rules.md](references/writing-rules.md).** It holds the style,
clarity and trap rules. For a new page, start from the matching skeleton in
[references/page-templates.md](references/page-templates.md).

## Workflow

1. **Survey.** List the existing docs (README, `docs/`, wiki, doc comments,
   `CLAUDE.md`/`AGENTS.md`) and read the index. The project's own layout and
   conventions win over the ones below. If two places compete and it is unclear
   which is authoritative, ask.
2. **Find what the change affects.** Search all docs for each changed name:
   functions, flags, environment variables, config keys, endpoints, file paths,
   defaults, error messages. Every hit is checked.
3. **Choose the home** of each new fact with the table in "What goes where".
4. **Read the source** of each claim: the code, the config, the command's real
   output.
5. **Write or correct** in place. Remove what became false instead of adding a
   contradicting statement elsewhere.
6. **Connect.** Update the index, the links to and from the page, and the
   changelog.
7. **Check** with the list at the end, and name the updated docs in the summary
   to the user.

## Docs move with verified code

- Update the docs in the same change as the code, not later.
- Never describe behaviour as working before it is verified by tests or by
  running it. Text needed earlier is marked as a draft and finalized afterwards.
- If code and docs disagree, establish which one is intended. Usually the doc is
  stale; sometimes the code has a bug, and then the bug is reported instead of
  being documented as a feature.

## What goes where

Each page serves one reader need. Mixing them, such as design reasoning in the
middle of setup steps, makes a page hard to use for either purpose.

| The reader asks | Kind | Home |
| --- | --- | --- |
| What is this, and how do I try it? | Overview | Root `README.md` |
| Which docs exist? | Index | `docs/README.md` |
| How do I install, configure and run it? | Setup | `docs/setup.md` |
| How do I accomplish task X? | How-to | `docs/guides/<task>.md` |
| What are the exact options, types, defaults, errors? | Reference | `docs/api/` or `docs/reference/` |
| How does it work, and how do the parts fit? | Explanation | `docs/architecture.md` |
| Why this choice and not the alternative? | Decision record | `docs/decisions/NNNN-<title>.md` |
| It is failing in production; what now? | Runbook | `docs/runbooks/<symptom>.md` |
| What does this term mean? | Glossary | `docs/glossary.md`, or a section of `architecture.md` |
| What changed between versions? | Changelog | The existing changelog, else `docs/changelog.md` |
| How do I contribute, test and release? | Contributing | `CONTRIBUTING.md` |
| What must a caller of this function know? | Doc comment | Next to the code |

**Scale the set to the project.** A small tool needs only a README with setup,
usage and configuration. Split a section into its own page when it serves a
different reader or no longer fits on a screen or two. Never create empty or
placeholder pages to complete the layout.

## What to write, by change

| Change | Documentation |
| --- | --- |
| New feature | What it does, when to use it, one runnable example, its options and limits; changelog |
| Bug fix | Correct any doc that described the wrong behaviour; changelog |
| New or changed config, flag, variable | Reference entry: name, type, default, effect, valid values; setup if it is required |
| Changed signature, endpoint or format | Reference, and every example that uses it; migration steps if callers break |
| New component, dependency or data flow | `architecture.md` and its diagram |
| Choice between real alternatives | Decision record: context, options, choice, consequences |
| New failure mode or operational step | Runbook: symptom, check, action |
| Removed feature | Delete its docs, links and examples; changelog |
| Internal refactor, same behaviour | Only the docs that name moved files or components |

**Leave out:** line-by-line restatements of the code, facts the reader can get
from `--help` or generated reference, speculation about future features, secrets
and real credentials, personal paths and machine names, and any reference to a
plan file, todo, phase number or conversation.

## Keep it organized

- **One home per fact.** A default value, limit or procedure is stated in full on
  one page; other pages link to it. Two copies drift apart.
- **Reachable.** Every page is linked from the index with one line saying what it
  answers. A page with no incoming link is linked or deleted.
- **Predictable names.** Lowercase, hyphenated, named after the subject or task:
  `rotate-keys.md`, not `notes2.md`. Decision records are numbered and never
  renumbered.
- **One topic per page, general before specific.** The first paragraph says what
  the page covers and who needs it. Prerequisites come before steps, common cases
  before rare ones.
- **Moves keep links alive.** After a rename or move, search for the old path and
  fix every link.
- **Prefer extending a page to adding one**, unless the new material serves a
  different reader need.
- **Reorganize deliberately.** A large restructuring is proposed to the user
  first, as a list of moves, merges and deletions. Small corrections need no
  approval.

## Keep it consistent

- One name per concept across the whole set, the same one the code uses. If docs
  and code differ, change the docs, or report the naming problem.
- Pages of the same kind share the same section order and heading names.
- Same notation everywhere: code font for commands, paths, flags, keys and
  values; `<angle-brackets>` for placeholders, each explained at first use; units
  on every number; a language tag on every code block.
- Commands state the directory they run from when it matters. Output is shown
  separately from the command, so that the command can be copied.
- Follow the existing spelling variant, heading case and line wrapping.

## Examples

- Every example runs against the current code. Run it when possible; if it was
  not run, tell the user.
- Show the smallest complete example, with realistic values and its real output.
- When a signature, flag or path changes, fix every example that uses it.

## Present design, not history

Docs describe what the system does now and why. Reasons and rejected alternatives
stay, in the present tense; the timeline goes (writing rules, §5). History
belongs only in:

- the **changelog** and **migration guides**;
- **decision records**, which capture the context at the time of the decision. An
  accepted record is not rewritten when the decision changes: a new one is added,
  and the old one is marked `Superseded by NNNN`. `architecture.md` describes
  only the current state;
- **postmortems**.

## Stale docs and audits

A stale doc found during other work is a bug. Fix it in the same task if it is
small and related, and mention it. If it is large or unrelated, report it with
its location.

For a requested audit, go through the set page by page:

1. **True:** commands, paths, flags, defaults and examples match the code.
2. **Findable:** the page is in the index and its links resolve.
3. **Unique:** no fact is stated in full elsewhere.
4. **Placed:** the page serves one reader need and sits in the right place.
5. **Complete:** each public feature, option and required variable has a home.
6. **Readable:** the page passes the writing rules.

Report the findings ordered by harm: wrong, then missing, then duplicated or
misplaced, then style.

## Before finishing

- [ ] Each claim was checked against the code or against real output.
- [ ] A search for old names, values and paths returns no stale hit.
- [ ] Examples were run, or the user was told which were not.
- [ ] Each new fact has one home; other pages link to it.
- [ ] The index, links, anchors and changelog are updated.
- [ ] Terms match the code and the rest of the docs.
- [ ] The text passes the self-check in `references/writing-rules.md`.
- [ ] Nothing refers to a plan, a todo, a conversation or a past version, outside
      the places listed above.

## Related skills

- **human-writing**: the source of the writing rules, for formal prose outside
  documentation.
- **design-decisions**: how to reach and argue the decision that a record states.
- **never-guess**: do not document behaviour that was not verified.
- **status-updates**: mention doc updates in the end-of-task summary.
- **code-review**: a review that changes behaviour triggers a documentation check.
