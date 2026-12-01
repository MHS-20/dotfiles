# Comments and interface documentation

**Guiding principle:** comments describe what isn't obvious from the code. They add information at a different level of detail than the code: more precise (units, ranges, invariants, null semantics) or more abstract (intent, the big idea). [PoSD ch. 13]

## Write

- **Interface comments** on modules and exported functions, not on every private function, field and type (two things to update per change); every non-trivial public function/class gets one: what it does, arguments and return (with units, ranges, nullability), side effects, errors, preconditions. A user should never have to read the body to use it; if they must, there is no abstraction. [PoSD ch. 12, 13; PP Tip 13] Document the exceptions a caller can trigger by breaking a precondition (`@throws IllegalArgumentException if the matrix is not square`), not assertion failures, which signal the class's own bugs. Be generous with interface docs and stingy with implementation comments: bodies change often, and once readers learn some comments are stale they ignore all of them. [SGS ch. 7]
- **Prefer the unmistakable parts of the contract.** Names, types, checked errors and constructors that can't build invalid objects are read by every caller; comments and docs are small print that many callers skip or misread, and they go stale. Move as much of the contract as possible into types and names, then document what remains. [GCBC ch. 3]
- **Why, not what:** the reason for a non-obvious choice, the rejected alternative, the bug or constraint that forced it: a product or business decision, a fix for a weird bug, a quirk of a dependency. [CC2 ch. 5 (explanation of intent); PoSD ch. 13; GCBC ch. 5]
- **High-level summaries** of a class or module (what it is for, important caveats such as "may be out of sync with the database") help readers decide whether it's relevant without reading it. [GCBC ch. 5]
- **Intent/summary comments for paragraphs of code.** One or two sentences before a block, saying what it achieves in problem terms ("find the terminator of the command word", not "loop until `$`"), let a reader scan the comments like headings to find the part to change. A good test: the comment reads like the name you'd give the block if you extracted it, and often you should extract it. Put the comment before the code it describes. [CCo ch. 32]
- **Document surprises and workarounds:** a deliberate non-obvious technique (state the obvious alternative and the measured gain), a library bug you work around (`writeData` fails when `blockSize == 500`), an intentional break from the house style, so nobody "fixes" it back. [CCo ch. 32]
- **Data declarations:** units (or units in the name: `altitudeFeet` vs `distanceMeters` makes the bug visible), allowed range, meaning of coded values, bit layout of flags, why something is global. Data documentation pays off more than process documentation. [CCo ch. 32]
- **Routine headers in proportion:** one or two sentences of purpose (if you can't write them, the design is unclear), parameter meaning where they are declared or in the doc-tool format (Javadoc, docstrings), assumptions, limitations (accuracy, sizes, undefined cases), global effects, the source of a non-trivial algorithm. No mandatory kitchen-sink prologs: they rot, and their cost discourages creating small functions. [CCo ch. 32]
- **What-comments for genuinely dense code** (bit manipulation, a deliberate optimization trick) are fine when the code can't be made readable; first try named constants and helpers. [GCBC ch. 5]
- **Warnings of consequences:** "not thread-safe", "slow: hits the network", "order matters because …". [CC2 ch. 5]
- **Data structure members:** what a field means, units, invariants, what an empty/null value means. [PoSD ch. 13]
- **Cross-module dependencies:** when a change here requires a change elsewhere, say so in both places. [PoSD ch. 13]
- **Write interface comments first** when designing; if the comment is long and hard to write, the design is probably wrong. [PoSD ch. 15 — Red flag: Hard to Describe]

## Don't write

- **Comments that repeat the code** (`i++ // increment i`). [PoSD ch. 13 — Red flag: Comment Repeats Code; CC2 ch. 5]
- **Implementation detail in interface comments.** Callers don't need the algorithm; put it inside the function. [PoSD ch. 13 — Red flag: Implementation Documentation Contaminates Interface]
- **Comments that compensate for bad code.** If a better name or an extracted function would remove the need, do that instead. [CC2 ch. 5] "Tricky code" is bad code: don't comment it, rewrite it; heavily commented areas tend to be the most defect-prone. Exception: maintenance where a rewrite isn't in scope; then commenting the trap is the right call. [CCo ch. 32]
- **Endline comments on code lines** (they mostly repeat the line, and are hard to keep aligned); fine on declarations and parameters. No self-indulgent or cryptic comments (a lone "RIP LVB" explaining hex `723`). [CCo ch. 32]
- **Decorations that make comments expensive to edit** (boxed asterisks, leader dots): hard-to-maintain comments aren't maintained. [CCo ch. 32]
- **Commented-out code.** Delete it; version control keeps it. [CC2 ch. 5]
- **TODOs checked in.** Do it, remove the reason for it, or put it in the backlog. [CC2 ch. 5]
- **Journal, byline, position-marker and noise comments.** [CC2 ch. 5] Change history and authorship belong in version control ("explain why the code works now, not why it didn't work once"). *Code Complete* still suggests an owner/contact line in file headers on large projects; use a CODEOWNERS file instead where available. [CCo ch. 32]
- **References to plans, phases, the task or the conversation that produced the code.** Comments describe the code as it is. A bug or issue link that gives lasting context for a workaround ("legacy users get name-based IDs, see issue #4218") is fine. [GCBC ch. 5 for the issue-link case]
- **Nonlocal information:** a comment must describe the code next to it, not a default set somewhere else. [CC2 ch. 5]

## Keeping comments true

- A comment that disagrees with the code usually means both are wrong: check the code, don't trust either. [CCo ch. 32]
- Lying comments are worse than none: when you change code, update the comment next to it in the same change. Keep comments close to the code they describe so they're seen when it changes. [CC2 ch. 5; PoSD ch. 16]
- A comment that clarifies hard-to-verify code is also hard to verify; check it against the code (e.g. `b.compareTo(a) == 1` commented `b < a` is wrong). [CC2 ch. 5]

### Disagreements: how many comments?

- *Clean Code*: comments are a failure to express intent in code; prefer long names and extracted functions; required on public APIs. [CC2 ch. 5, App. "Debate"]
- *Good Code, Bad Code*: in between: no line-by-line what-comments, but class summaries, parameter/return docs and why-comments are worth their upkeep; don't rely on callers reading them. [GCBC ch. 3, 5]
- *Code Complete*: comments are worth it at the level of intent and summary; repetitive and explanatory ones are not. Clarity in IBM's data peaked around one comment per ten statements, but counting comments is the wrong target; if writing the comment is hard, the code or your understanding of it is the problem. [CCo ch. 32]
- *Art of Clean Code*: no inline comments (pick names instead), no obvious or commented-out code; docstrings on single-responsibility functions often suffice; block-summary and warning comments help. [ACC ch. 4]
- *Philosophy of SW Design*: much important information (contracts, rationale, units, the overall idea) cannot be expressed in code; missing comments cost more than stale ones. [PoSD ch. 12–13, App. "Debate"]
- **Apply:** first make the code say as much as it can (names, structure, types). Then document everything it still can't: interface contracts, rationale, invariants and units. Never write comments that only restate the code. Match the existing comment density of the project.
