# Page templates

Skeletons for new pages. If the project already has pages of the same kind, copy
their structure instead. Delete sections that have no content.

## README (root)

```markdown
# <name>

<One or two sentences: what it does, for whom, what problem it solves.>

## Quick start
<Shortest verified path from clone to a visible result.>

## Usage
<The most common case, with its output.>

## Documentation
<Link to docs/README.md, or the list of pages.>

## License
```

## Index (`docs/README.md`)

```markdown
# Documentation

## Getting started
- [Setup](setup.md): install, configure and run from zero

## Guides
- [Rotate the signing key](guides/rotate-signing-key.md): replace the key without downtime

## Reference
## Design
```

## How-to guide

```markdown
# <Verb + object: "Rotate the signing key">

<What the procedure achieves and when it is needed.>

## Prerequisites
## Steps
1. <One action. Command, then expected result.>

## Verify
<Command and output that show success.>

## Troubleshooting
<Symptom, cause, fix.>
```

## Reference entry

```markdown
## `<name>`

<One sentence: what it does.>

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |

**Returns:** <value and type>
**Errors:** <error, and the condition that raises it>

<Minimal example.>
```

## Architecture

```markdown
# Architecture

<What the system does, and the constraints that shape it.>

## Overview
<Diagram, and one paragraph that walks through it.>

## Components
<For each: responsibility, where it lives, what it depends on.>

## Data flow
<One main operation, step by step.>

## Invariants
<Each property that must hold, where it is enforced, what fails without it.>

## Limitations
<Case, and consequence.>
```

## Decision record (`decisions/NNNN-<title>.md`)

Short form, for a choice that fits on one page. For a costly or hard-to-reverse
decision, use `templates/adr.md` of the `design-decisions` skill. Within one
project, follow the form its existing records use.

```markdown
# NNNN. <Decision, as a statement: "Store leases in etcd">

- Status: Proposed | Accepted | Superseded by NNNN
- Date: YYYY-MM-DD

## Context
<The problem and the constraints.>

## Options
<For each: how it works, and its concrete cost or failure.>

## Decision
<The choice and the reason.>

## Consequences
<What becomes easier, what becomes harder, what must be watched.>
```

## Runbook

```markdown
# <Symptom, as the operator sees it>

## Impact
## Diagnose
<Command, and how to read its output.>

## Mitigate
<Steps that restore service. Warnings before destructive ones.>

## Resolve
## Escalate
```

## Changelog

Newest first, one line per change, written for the user of the software.

```markdown
## <version> - YYYY-MM-DD

### Added
### Changed
### Fixed
- `export` writes the header row when the result is empty.
### Removed
```
