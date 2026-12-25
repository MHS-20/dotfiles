# PR description templates

Pick the one that matches the title's type prefix. Delete sections that don't apply, except Operations & rollout: write N/A with a reason there (`checklists/definition-of-done.md`).

## feat

```markdown
## Why
<problem or need, link to ticket; why this approach over the obvious alternative>

## What changed
- <bullet per logical change>

## Use cases
- <scenario the feature enables>

## How to test
1. <step>
2. <expected result>

## Screenshots / preview
<if UI or visible output>

## Docs & tests
- <docs updated / tests added>

## Operations & rollout
- Metrics / alarms: <added or changed; runbook link; or why existing ones cover it>
- Compatibility: <old and new versions run side by side safely: yes / how>
- Rollback: <revert is safe, or what to do instead>
- Gate: <feature flag / one-box / canary; how to turn it off>
- Blast radius: <who is affected if wrong, how we would notice>
```

## fix

```markdown
## What's happening
<observed wrong behavior; link to issue>

## Reproduction steps
1. <step>

## Root cause
<why it happened>

## Fix
<what the change does, and only that>

## How to test
1. <step> → <expected result>
Before: <behavior>  After: <behavior>

## Regression risk
<what else could be affected; regression test added: yes/no>

## Operations & rollout
- Metrics / alarms: <added or changed; runbook link; or why existing ones cover it>
- Compatibility: <old and new versions run side by side safely: yes / how>
- Rollback: <revert is safe, or what to do instead>
- Gate: <feature flag / one-box / canary; how to turn it off>
- Blast radius: <who is affected if wrong, how we would notice>
```

## refactor / chore

```markdown
## Why
<motivation: what this makes easier next>

## What changed
- <bullet>

## Behavior change
None. <how verified: tests unchanged and passing, …>
```

## breaking

```markdown
## Why
<justification>

## What breaks
<removed/changed APIs, behavior>

## Affected projects / consumers
- <list>

## Migration steps
1. <step>

## Important dates
<deprecation window, removal date>
```
