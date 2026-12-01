# Writing rules for documentation

A copy of the `human-writing` rules, condensed and adapted to documentation, so
that this skill works alone. `human-writing/SKILL.md` is the source: a change to a
shared rule is made there first and then here.

When rules conflict: correctness, then clarity, then register, then style.

## 1. Register

- Formal, precise and impersonal. No "I", "we", "our", "us", "let's", and no
  contractions, jokes, exclamation marks or marketing language.
- **Steps use the imperative:** "Run `make test`". Descriptions use the component
  as subject: "The scheduler retries a failed job three times".
- Avoid "you". "You can set the port with `PORT`" becomes "`PORT` sets the port".
  If the project's docs consistently use "you", match them.
- Present tense: "the command returns 1", not "will return 1".
- "Must" is a requirement, "should" a recommendation, "may" a permission.
- Never write "simply", "just", "easily" or "obviously".

## 2. Precision

- Name the thing. Replace *functionality, system, data, performance, various
  options, some cases* with the component, field, number or case: "the index cuts
  the lookup from 40 ms to 3 ms", not "improves performance".
- Give the unit, default, range and version wherever they apply.
- Use plain verbs: "use", not "leverage"; "validates the token", not "performs
  validation of the token".
- State supported facts flatly. Hedge only what is uncertain, and name the reason.
- Never invent a number, flag, output or reference.

## 3. Clarity

1. **Open with what and why:** what the page covers and what problem it solves,
   in concrete terms.
2. **Define a term before relying on it**, in one or two sentences or through a
   link to the glossary.
3. **One term per concept**, the one the code uses. Never vary it for style.
4. **One idea per sentence, one point per paragraph.** Split sentences that join
   two justifications.
5. **Mechanism, then consequence.** Say what the system does before the property
   that follows from it.
6. **Say what goes wrong, concretely:** "`write` fails with `ENOSPC`", not "this
   causes issues".
7. **A small worked example** for a non-obvious mechanism, with real-looking
   values and the outcome, verified against the code.
8. **Resolvable referents.** Check each "this", "it" and "the above". A reader may
   arrive from a search and see only one section.
9. **Headings match their content.** Name the task ("Rotate the signing key") or
   the subject ("Retry policy").
10. **The form fits the content:** numbered list for ordered steps, bullets for
    parallel items, table for items with the same attributes, prose for reasoning.
    Never chain three or more rules through semicolons.
11. **Links point where the thing is explained**, with text that names the target,
    not "here".
12. **State limitations as limitations:** the case that fails and its consequence.
13. **Warnings precede the step they concern**, and name the damage: "This deletes
    all rows in `jobs`".

## 4. Traps

Most fixes are deletions. If a sentence can go without losing information, it
goes.

| Trap | Example | Fix |
| --- | --- | --- |
| Significance announcing | "It is important to note that the cache is per node." | "The cache is per node." |
| Aphoristic antithesis | "This is not a cache. It is a contract." | State the positive claim |
| Text self-narration | "This section will discuss how retries work." | "A failed job is retried three times." |
| Enumerated essence | "Three principles make this robust." | Name the mechanisms |
| Connoisseur diction | "elegant", "powerful", "the interesting case" | Describe the behaviour |
| Gnomic generalisation | "A queue that never drains is a database." | State the fact about this queue |
| Consensus appeal | "As everyone knows", "of course" | Give the evidence or delete |
| Verdict tail | "..., which makes the system far more reliable." | Cut at the comma |
| Inflated wording | "Ownership has to be a key." | "Ownership is a key." |
| Unearned confidence | "the best way", "always", "seamless" | Give the measurement or condition |
| Counterfactual self-reference | "This guide would be short if..." | Delete |
| Stock transitions | "Furthermore", "Moreover", "Additionally" | Delete |
| Stock phrases | "not only... but also", "plays a crucial role" | State the fact |

## 5. Present design, not history

- Describe the system as it is. Drop "used to", "originally", "previously", "no
  longer", "until it was fixed", "now supports", and dates of changes.
- Keep the reason and the rejected alternative, in the present tense: "an
  unconditional delete succeeds on a missing key, so the range would be freed
  twice".
- Rewrite "X broke, so it was changed to Y" as "Y, because X would fail in this
  way".
- Exempt: changelogs, migration guides, decision records, postmortems.

## 6. Sources

- Read the code before describing it. Take defaults and limits from where they are
  defined, not from a comment or another doc.
- An existing sentence is not evidence. Re-check the claims that are carried over
  when rewording.
- If a fact cannot be verified, ask or mark the gap to the user. Do not blur the
  sentence to hide it.

## 7. Figures

- Draw a diagram for a structure, flow, state machine or sequence that prose makes
  the reader rebuild. Prefer a text format stored with the docs, such as Mermaid,
  if the platform renders it.
- One idea per figure, short labels, names identical to the code. The explanation
  goes in the text, which refers to the figure.

## 8. Rhythm

Vary sentence and paragraph length in explanatory prose, never at the expense of
clarity. In steps, reference entries and tables, uniform phrasing is correct.

## Self-check

1. Search for `\b(I|we|our|us|you|your)\b`, "let's", "simply", "just", "easily".
2. Search for `used to|originally|previously|no longer|now|was fixed`.
3. Check the first and last sentence of each paragraph for an announcing opener or
   a verdict tail.
4. Confirm that each term is defined or linked at first use and has one name.
5. Confirm that each heading matches what is under it.
6. Confirm that each claim was checked against the code or real output.
