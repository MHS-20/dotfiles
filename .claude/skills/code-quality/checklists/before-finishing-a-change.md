# Before finishing a change

Run through this before reporting done. Fix what fails, or name it as a known trade-off.

- [ ] It does what was asked, and I walked through one normal input and one edge case (empty, null, zero, max, concurrent call).
- [ ] The diff contains only this change; unrelated cleanup is flagged, not folded in.
- [ ] It follows the surrounding code's conventions (naming, errors, structure).
- [ ] Every new name is precise; nothing is called `data`, `info`, `manager`, `tmp`, `result` without a noun.
- [ ] Each new function does one thing at one level of abstraction; no flag arguments; ≤ ~3 positional parameters.
- [ ] No hidden side effects, no mutated inputs, no magic return values.
- [ ] Every error path is handled or deliberately propagated; nothing is swallowed; resources are released on every path.
- [ ] Interfaces are simpler than their implementations; no pass-through layers; no design decision duplicated across modules.
- [ ] No speculative hooks, flags, interfaces or patterns without a real second use.
- [ ] Shared mutable state checked for races (read-modify-write, check-then-act, lazy init).
- [ ] Comments explain why/contract/units only; no restated code, commented-out code, TODOs, or plan/ticket references; comments next to changed code still true.
- [ ] Dead code, unused imports and variables removed.
- [ ] Re-read once: is there a simpler version that does the same thing? Would a senior engineer be comfortable reading this line by line?
