# Tidyings (Beck, *Tidy First?*)

Tidyings are "the cute, fuzzy little refactorings that nobody could possibly hate on": small enough to do without tools, ship alone, and revert cheaply. [TF Part I] Each: **prompt → move → caveat**.

| Tidying | Prompt | Move | Caveat |
|---|---|---|---|
| Guard Clauses | `if (cond) …all the rest…`, nested ifs | Early return per precondition | Only when the prompt matches exactly; seven or eight guards need deeper restructuring [TF ch. 1] |
| Dead Code | Code never executed | Delete; under reflection, log usage in production first and wait | Delete "a little" per diff (cognitive size, not LOC) so it's easy to revert [TF ch. 2] |
| Normalize Symmetries | Same thing done several ways (5 lazy-init styles) | Pick one form, convert one variant at a time; separate identical from different parts | "difference means difference" to readers [TF ch. 3] |
| New Interface, Old Implementation | Awkward routine to call | Write the interface you wish existed, implement it by calling the old one; migrate callers; inline later | — [TF ch. 4] |
| Reading Order | Key detail at the end of the file | Reorder for the reader | Don't mix with other tidyings; order-sensitive languages: reorder only what's safe [TF ch. 5] |
| Cohesion Order | Change touches widely separated spots | Put coupled elements together (routines, files, repos) | Decouple instead only if `cost(decouple)+cost(change) < cost(coupling)+cost(change)` [TF ch. 6] |
| Move Declaration and Initialization Together | Declaration far from assignment | Join them, respecting data dependencies | Hand-analyzing dependencies → mistakes; back up and take smaller steps [TF ch. 7] |
| Explaining Variable | Big sub-expression you just understood | Name it (`x`, `y`, or `width`/`height`) | Separate commit from the behavior change [TF ch. 8] |
| Explaining Constant | Literal you decoded (`404`) | `PAGE_NOT_FOUND = 404` | Same literal may mean different things; no `ONE = 1` [TF ch. 9] |
| Explicit Parameters | Inputs read from maps or env vars deep inside | Split: top part extracts, bottom takes explicit params; push up the chain | Maps invite "modifying the parameters for (implicit) use later" [TF ch. 10] |
| Chunk Statements | "This part does this, that part does that" | Blank line between | Don't get lost in "the vortex of design" [TF ch. 11] |
| Extract Helper | Block with clear purpose, few interactions | Extract, name by purpose; use a tool | To change a few lines in a big routine: extract them, change the helper, optionally inline back; temporal coupling `a(); b()` → `ab()` [TF ch. 12] |
| One Pile | Many tiny pieces that obscure (long repeated arg lists, repeated conditionals, poor helper names, shared mutable data) | Inline into one pile, then re-split | Feels backwards; it's how you see the real shape [TF ch. 13] |
| Explaining Comment | "Oh, that's what's going on" | Write what isn't obvious, to a specific reader; note couplings you found (`// change ../foo if you add a case`) | — [TF ch. 14] |
| Delete Redundant Comment | Comment restates code (often after another tidying) | Delete | Only if completely redundant [TF ch. 15, 17] |

## Managing tidyings

- **Chaining:** guard → explaining helper; dead code → reading order; normalize → reading order; explaining variable → helper → delete comment; explicit params → parameter object (that's refactoring, beyond tidying). "Be wary of changing too much, too fast. A failed tidying is expensive relative to the cost of a series of successful tidyings." [TF ch. 17]
- **Batch size:** only what the next behavior change needs; collisions, interactions and speculation all grow with batch size. [TF ch. 18]
- **Rhythm:** minutes to an hour, then change behavior. Tidyings cluster where changes cluster. [TF ch. 19]
- **Coupling is relative to a change:** "If two elements are coupled with respect to a change that never happens, then they aren't coupled in a way that should concern us." Find it with co-changed files in history. Don't squeeze out every last bit — decoupling one class of changes couples another. [TF ch. 29, 31]
- **Cohesion:** put coupled elements together; move uncoupled ones out, one element at a time. [TF ch. 32]
- **Reversibility:** structure changes are cheap to undo, so don't over-invest in avoiding mistakes; make irreversible decisions (extract a service) reversible first (prototype behind a flag, tidy so the flag is checked in few places). [TF ch. 28]
