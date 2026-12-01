# Reviewer checklist

**Before reading the code**
- [ ] I know the intent (description, ticket or goal) and the change type.
- [ ] The size is reviewable (~≤400 lines, ≤20 files); if not, I've asked for a split or a guide.
- [ ] CI, linters and tests have run (or I've run them locally).
- [ ] I'm reviewing in a session of at most ~45–60 minutes.

**While reading**
- [ ] The change is focused on one logical piece of behavior.
- [ ] It does what it claims; I traced one realistic input and one edge case.
- [ ] No missed edge cases, error paths, resource leaks or concurrency problems; risky paths are logged.
- [ ] No secrets or sensitive data; no data-driven reflection or dynamic access.
- [ ] Any tough issue (wrong approach, unagreed new library or pattern, unmet requirements) is raised first.
- [ ] It fits the system's existing patterns and the agreed design.
- [ ] I can understand it without asking the author; the places I reread are flagged.
- [ ] Tests cover the new behavior, or the bug, and assert real behavior.
- [ ] No unnecessary code, indirection or duplication of an existing utility.
- [ ] SOLID violations and smells, if any, are named and come with a concrete cost.
- [ ] Style comments cite a rule (`align:` + link), or are dropped.
- [ ] Docs and comments are updated where the behavior changed.

**Before sending**
- [ ] Every comment passed the 5P check (Pass / Propose / Postpone).
- [ ] Every comment has a signal and says Request → Rationale → Result.
- [ ] Comments are about the code, use "we", and ask rather than command.
- [ ] All feedback is in one pass.
- [ ] Anything needing a long explanation goes to a direct conversation, and the PR says so.
- [ ] Praise for anything genuinely good.
- [ ] Open questions list exactly what I couldn't verify.
