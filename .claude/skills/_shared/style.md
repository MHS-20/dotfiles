# Shared prose style (tech-brief, lesson-learned)

The reader is the user, coming back to a page after forgetting the details. Use plain language and short paragraphs, and tables for comparisons. Every sentence teaches something. Cut any sentence that can be deleted without losing information. State sourced claims flatly. When you hedge, give the reason.

Banned patterns:
1. **Metadiscourse**: sentences that announce that the next one matters ("X is worth stating plainly", "the key insight", "it's worth noting"). Deleting them loses no information.
2. **Drumbeat antithesis**: the two-beat epigram that closes a paragraph ("not X. It is Y", "A does not disappear; it moves"). One per page at most.
3. **Self-narration**: prose about the page instead of the subject ("this section covers", "we first look at"), including counterfactual self-reference ("this page would be short if…").
4. **Enumerated essence**: a count plus an evaluative noun presented as a taxonomy ("two habits separate…", "three pillars"). A count of real things ("the handshake has two round trips") is fine.
5. **Connoisseur diction**: words that rate instead of describe (elegant, crucial, robust, repays attention, the interesting one).
6. **Gnomic maxims**: subject-less, timeless, present-tense laws with no source or example attached ("A checker never observed to fail…").
7. **Consensus appeals**: "everyone agrees", "uncontroversially", "nobody disputes".
8. **Unearned superlatives and verdict tails**: "the single largest reason…", or a closing sentence that grades what was just explained.
9. **Narrating a conversation**: "the user asked…", "I explained…". Write the explanation directly.

## Sources
No citations in the text, in figure captions or in the opening. Sources (and figure credits) are listed only in a **Sources** section at the end of the page.

## Publishing
Everything ends up in Notion. Nothing is kept locally. Working files (notes, figures, the draft markdown) live only in `<scratchpad>/<slug>/`. After the push has been verified, delete that folder. Publish with
`python3 ~/.claude/skills/tech-brief/scripts/push.py <parent-id> "<Title>" <draft.md>`,
which uploads every local `![caption](path.png)` image to Notion. The default parent is the **Lessons** page (`3ff6da3fac85805484b5eef216fc0bb5`), under the subject child page that fits (e.g. CyberSecurity, System Programming). If none fits, ask.

## Diagrams (TikZ)
Draw a figure when a concept has structure or motion: a layout, a key chain, a message exchange, a state machine, a before/after. Skip it when the idea is purely verbal.
- One idea per figure, with short labels and numbered steps when order matters. Label boxes with the general concept, not project names.
- Write `<scratchpad>/<slug>/fig/<name>.tex` (`\documentclass[tikz,border=6pt]{standalone}`), then run `tectonic <name>.tex && pdftoppm -png -r 200 -singlefile <name>.pdf <name>`. View the PNG with Read and fix overlaps or clipping before using it.
- To add a figure to a page that's already pushed: `python3 ~/.claude/skills/tech-brief/scripts/insert_image.py <page-id> "<text of block to insert after>" <png> "<caption>"`.
