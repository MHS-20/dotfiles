# PR description (contributing to someone else's project)

Use the project's PR template if it has one, and fill every section (or write "N/A: <reason>"). This is the content to put in it. General PR description guidance → code-review `templates/pr-description.md`. Sources: [HtOS What makes a good pull request?; HtOS Prioritizing contribution opportunities; HtOS Automated PR checks].

```markdown
**Title:** <Imperative verb> <specific subject> (≈50 chars)
  e.g. "Fix exit status on CLI failure (Thor deprecation)"

Fixes #<issue>   <!-- or "Refs #" if it doesn't fully close it -->

### Before
<The world without this PR: the bug, the warning, the missing capability.
Restate the issue in your own words; paste the error/warning output.>

### After
<The world with it merged. What users see now.>

### Approach and alternatives
<What you changed and why this way.
Alternatives considered and why not, e.g. "Catching the error at the call site
would only cover :id; this handles any missing key.">
<Compatibility: no behavior change for existing users / behavior change: <what>.>

### Evidence
- Precedent: <link to similar merged PR>
- Upstream/related: <dependency CHANGELOG, linked issues, Stack Overflow>

### Testing
- Added `<test name>`: fails on main, passes here
- Ran locally: `<exact CI commands>`, all passing
- <Manual check, if any>

### Checklist
- [x] CHANGELOG entry (<format>)
- [x] Docs/examples updated (or N/A: <reason>)
- [x] Read CONTRIBUTING

Thanks for maintaining <project>. <Specific: what it does for you.>
```

## Worked example (reconstructed from the Thor deprecation PR praised in HtOS; the original was shorter)

```markdown
Fix Thor's deprecation error

Thor 1.0.0 (CHANGELOG <link>) deprecated relying on the default
`exit_on_failure?`, so CLIs must define it. Without it, every failing
command prints:

    Deprecation warning: Thor exit with status 0 on errors. To keep this
    behavior, you must define `exit_on_failure?` in `DerailedBenchmarkCLI`.

This defines `exit_on_failure?` returning true, so failures exit non-zero
and the warning disappears. See Thor #621, #625.
```

The diff is 3 lines; the description gives the context the maintainer lacks. That's why it was "a very easy PR to review". [HtOS Prioritizing contribution opportunities]
