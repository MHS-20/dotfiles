# Author checklist: before requesting review

- [ ] I took a break, then reread the whole diff as a reviewer would.
- [ ] Linters, formatters, static analysis and tests pass locally and in CI.
- [ ] Acceptance criteria are met.
- [ ] Only files the change needs are included: no debug code, unrelated fixes or stray formatting.
- [ ] No abandoned TODOs, commented-out code, stale comments, secrets or sensitive data.
- [ ] Any new library, pattern or tool was agreed before this PR.
- [ ] One logical change; refactors are in a separate PR; under ~200 lines where possible.
- [ ] Title has a type prefix, is under 80 characters, and makes sense on its own.
- [ ] Description gives context and justification, plus what this change type needs (see `templates/pr-description.md`).
- [ ] Steps to test are written down.
- [ ] Tests are added or updated (a bug fix has a regression test).
- [ ] Docs are updated.
- [ ] Commits are atomic and clearly named.
- [ ] Ticket is linked and labels are set.
- [ ] Questions I had while rereading are answered in the PR or the code.
- [ ] If it isn't finished, it's marked Draft.
- [ ] Reviewers: as few as needed, each with a reason.
