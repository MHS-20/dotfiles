# Team adoption review

For a team setting up or auditing how it develops with agents. Based on the AI-Native Team Canvas (AINSE ch. 10) plus AINSE ch. 4, 8; BVC ch. 3, 9; GAISD ch. 8. Rules → `references/team-practices.md`. Answer from what the team already does; empty boxes are the agenda.

## North star and use cases

- [ ] Outcome we optimize for, bottleneck we're removing, and what must not get worse are written down.
- [ ] Task classes agreed: delegate fully / AI drafts only / human-led / fully human for now.

## Roles

- [ ] Who approves specs; who reviews agent code; which decisions are never delegated.
- [ ] Who owns incidents caused by AI-assisted work; the delegating developer owns the PR.

## Shared harness (checked into the repo)

- [ ] Standard agent(s); CLAUDE.md/AGENTS.md with test commands and non-obvious rules; path-scoped rules.
- [ ] Shared skills/scripts and subagent definitions; spec template and folder convention.
- [ ] Approved tools/MCP servers list with scoped credentials; permission settings shared.
- [ ] An owner for the harness; a path for sanctioned experiments.

## Verification and review

- [ ] Blocking CI gates: tests, strict types, lint, secrets scan (then the rest of the menu by risk).
- [ ] Path gate / CODEOWNERS for auth, payments, migrations, infra, CI.
- [ ] Two-pass review for AI-heavy PRs; AI reviewer never replaces the human.
- [ ] Incidents feed specs, rules and regression tests.

## Security and governance

- [ ] What data may go to which tools; no PII or secrets in prompts.
- [ ] Approval before destructive actions; bypass only in disposable environments.
- [ ] Unattended agents: narrow permissions, caps, logs, proposals not merges.
- [ ] License/provenance policy; contributor policies for open source.

## Learning and measurement

- [ ] Metrics: cycle time, escape and revert rates, human minutes per PR, cost — watched together; no LOC or acceptance-rate targets.
- [ ] Post-merge Learn step; shared prompts and rules updated.
- [ ] Pairing on the agent for juniors and newcomers; protected practice time.
- [ ] Each gap labeled skill gap or system gap.
