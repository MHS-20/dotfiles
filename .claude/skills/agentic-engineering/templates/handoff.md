# Handoff file (between sessions)

Use before a long session fills up, before stopping for the day, or when handing work to another person or agent. Prefer this to repeated compaction. Read and edit the file yourself before the next session uses it. Sources: AINSE ch. 3, 6, 9.

**Prompt to write it:**
> Write HANDOFF.md capturing the full state of our work so a new session with no memory of this one can continue. Sections: Goal (what and why); Decisions (key choices, each with its reason); Done (finished and verified, with how it was verified); Next (remaining steps in order); Open questions (unresolved, risky or unclear); Key files and commands (what matters and how to run and test). Keep it short and factual.

**Prompt to resume (fresh session):**
> Read HANDOFF.md and continue the work from where it left off. Begin with the "Next" section. If anything in the file is unclear or looks wrong, ask me before you make changes.

```markdown
# HANDOFF: <task>   <date>

## Goal
## Decisions (with reasons)
- 
## Done (and how verified)
- 
## Next (in order)
1. 
## Open questions / risks
- 
## Constraints to keep (reinject)
- 
## Key files and commands
- `make check`
```
