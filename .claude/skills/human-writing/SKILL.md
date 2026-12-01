---
name: human-writing
description: "Use when writing, rewriting, clarifying, de-AI-ing or proofreading formal or technical prose in any format: documentation, reports, design docs, articles, papers, theses, LaTeX. Formal, precise, impersonal, clear, sourced, without the patterns of generated text."
license: MIT
compatibility: opencode
metadata:
  audience: technical-writers
  domain: general-writing
---

# Human writing

Write or revise formal prose so that it is precise, impersonal, easy to follow,
and free of the patterns that mark text as generated.

**What makes prose read as human is specificity, not polish.** Generated prose
is abstract, evenly weighted and uniformly hedged; no single banned word is the
cause. The rules below serve three goals: name concrete things, explain them in
an order the reader can follow, and let the emphasis be uneven.

When rules conflict, this order decides: correctness (§10), clarity (§7),
register (§1), then rhythm and style.

## Which rules apply

Sections 1–12 apply to every text. The kind of text adds the following:

| Text | Additional rules |
| --- | --- |
| Project documentation, README, API reference, runbook, ADR | The `documentation-corpus` skill decides what to write and where it goes |
| Paper, thesis, any `.tex` file | Read [references/academic.md](references/academic.md) before writing |
| Report, design doc, article, guide | Nothing further; state the conclusion or the purpose first |
| Edit of an existing text | Match its format, terminology and spelling variant; see "Editing existing text" |

## 1. Register

The default is impersonal. Do not use "I", "we", "our", "us" or "let us".
Recast with an impersonal subject, the passive, or the thing itself as agent.

| Instead of | Write |
| --- | --- |
| we observe that X | X is observed / the logs show X |
| we chose a queue because | a queue is used because |
| our tests indicate | the tests indicate |
| in this document we describe | this document describes |
| you can configure the port | the port is configurable / set `PORT` to change the port |
| we can see from the table | the table shows |

- **Instructions use the imperative**: "Run `make test`", not "you should run"
  and not "`make test` is to be run". The imperative names no person and is the
  clearest form for a step.
- Prefer a concrete agent to a passive with no agent: "the scheduler retries the
  job", not "the job is retried", whenever it matters who acts.
- Impersonal does not mean vague: "the classifier misranks short queries", not
  "it can be observed that misranking occurs".
- Hold one voice for the whole document. If the surrounding text or a required
  style guide consistently uses another voice, match it and do not mix the two.
- No contractions, slang, jokes, exclamation marks or addresses to the reader.

## 2. Name the thing

Abstract placeholder nouns are the strongest sign of generated text. Replace
them wherever a concrete referent exists: *performance, approach, method,
framework, system, solution, functionality, data, results, aspects, factors,
challenges, insights, capabilities, characteristics*.

- Not "the change improves performance", but "the index cuts the lookup from
  40 ms to 3 ms".
- Not "several factors affect startup", but "the cache size and the number of
  open segments both affect startup time".
- Quantify where a number exists. Name the file, function, flag, dataset,
  version and unit.

Never invent a number or a name to satisfy this rule. If none is available, find
it (§10) or state the claim without it.

## 3. Verbs and plain words

- Prefer verbs to noun stacks: "the service validates the token", not "token
  validation is performed by the service".
- Where a plain word says the same thing, use it: "use", not "leverage" or
  "utilize"; "shows the measurements", not "measures what it costs".
- Drop intensifiers that add no information: *exactly, precisely, genuinely,
  entirely, simply, very, at all*. Keep "exactly" where it is a technical claim
  ("exactly once", "exactly 16 bytes").
- "Must", "should" and "may" state a requirement, a recommendation and a
  permission. Do not use "must" for emphasis.

## 4. Rhythm

- Vary sentence length with the content: a short sentence for a plain fact, a
  longer one for a single connected line of reasoning. A paragraph of uniformly
  18–25 word sentences reads as generated.
- Never lengthen a sentence to create variety. Clarity (§7) wins.
- Vary paragraph length across a section. Two sentences can be a paragraph.
- Vary sentence openings: subject first, a phrase first, a subordinate clause
  first.

Steps, reference entries and table cells are exempt: there, uniform phrasing
helps the reader scan.

## 5. Structure and transitions

- Do not open with "Furthermore", "Moreover", "Additionally", "It is worth
  noting that" or "This highlights". Most paragraphs need no transition.
- Do not announce what a section will say and then say it. Say it.
- No rhetorical questions, no staccato built on em dashes, no groups of three
  for effect ("robust, scalable, and efficient").
- Use the form that fits the content: prose for reasoning, a numbered list for
  ordered steps, bullets for parallel items, a table for items compared on the
  same attributes. Do not break an argument into bullets; the links between the
  points are lost.
- Use bold for terms and case names, not for emphasis inside sentences.

## 6. Filler and hedging

- Avoid stock phrases: "not only... but also", "plays a crucial role", "serves
  as a testament to", "underscores the importance of", "in the realm of", "it is
  important to note", "seamless", "delve into", "comprehensive".
- Hedge asymmetrically. State a supported claim flatly ("accuracy drops by 6
  points"). Hedge an uncertain one clearly and name the reason ("with only 40
  samples per class, this gap may not be stable"). Uniform mild hedging carries
  no information.
- Weight claims unevenly. Three sentences on one point and half a clause on
  another is normal when their importance differs.

## 7. Clarity: explain before arguing

1. **Open with what and why.** A document or section starts with what it covers
   and why the reader needs it, in concrete terms: "an application sees the
   filesystem only through `stat`, `read` and `rename`; this design decides what
   they return", not "this section discusses semantics".
2. **Define a term before relying on it.** Give one or two sentences at first
   use, or link to the definition. A later definition does not excuse an earlier
   use.
3. **One term per concept.** Repeat the precise term instead of varying it. "The
   model", "the architecture" and "the system" for one referent confuse the
   reader. Use the name that the code or the specification uses.
4. **One idea per sentence, one point per paragraph.** Split a sentence that
   joins two justifications, and split nested clauses and stacked participles.
5. **Mechanism, then consequence.** Say what happens ("free space is the
   unclaimed arenas plus this node's own slack") before the property that
   follows ("so the figure is never too high").
6. **Say what goes wrong, concretely.** Name the observable failure: data reads
   back as zeroes, `write` fails with `ENOSPC`. "Inconsistent", "breaks" and
   "causes issues" are not enough.
7. **Use a small worked example for a non-obvious mechanism**, such as ordering,
   rounding, splitting or a race. Give real-looking values and the outcome:
   extent A covers bytes 0–100 with sequence 5, write B covers 40–60 with
   sequence 7. One example per mechanism that needs it.
8. **Make every referent resolvable.** "A stamp" becomes "the generation and
   writer fields of an extent". Check each "this", "it" and "the former".
9. **Headings match their content.** A heading says what its section covers, not
   how interesting it is. Move material that does not belong under it.
10. **Several rules or cases go in a list**, or in one paragraph each with a
    short bold lead. Never chain three or more through semicolons.
11. **Cross-references point where the thing is explained.** Open the target and
    confirm that it covers the claim.
12. **State limitations as limitations.** Name the case that fails and the
    consequence. Do not soften it.

## 8. Traps to avoid

Each trap has a test. Most fixes are deletions.

1. **Significance announcing.** A sentence that says the next one matters: "X is
   worth stating plainly", "The decisive point is that...", "Two rows deserve
   comment", "One detail is easy to get wrong". *Test:* delete it; if no
   information is lost, it goes. "The decisive point is that X needs etcd"
   becomes "X needs etcd".
2. **Aphoristic antithesis.** The two-beat epigram, usually closing a paragraph:
   "It is not X. It is Y", "The cost does not disappear; it moves". State the
   positive claim alone.
3. **Text self-narration.** Prose about the document instead of the subject:
   "Section 5 argues why the boundary is where it is", an introduction listing
   what the subsections will do, a closing paragraph previewing the next
   section. A bare pointer attached to content is fine ("the measurements are in
   `benchmarks.md`").
4. **Enumerated essence.** A count plus an evaluative noun: "Two habits separate
   a good check from an ornament". A count of countable things is fine ("the
   protocol has two steps").
5. **Connoisseur diction.** Words that rate instead of describe: *elegant, the
   interesting one, the awkward case, repays attention, worth holding onto*.
6. **Gnomic generalisation.** A timeless maxim with a universal subject and no
   evidence: "A checker never observed to fail proves nothing". Replace it with
   the claim about the case at hand.
7. **Consensus appeal.** "Nobody disputes", "everyone agrees", "obviously",
   "of course". Give the evidence or drop the phrase.
8. **Verdict tail.** A clause after a complete claim that grades it: "...and it
   is load-bearing rather than incidental", "...which is a significant
   improvement". *Test:* cut at the last comma or full stop; if the claim is
   intact, leave it cut.
9. **Inflated wording.** Dramatised verbs and inflated necessity: "ownership has
   to be a key" becomes "ownership is a key"; "writes feel all of it" becomes
   "every write waits for a commit".
10. **Unearned confidence.** Superlatives and totalising claims with nothing
    behind them: "the single largest reason", "the best way", "always".
11. **Counterfactual self-reference.** The document imagining another version of
    itself: "this guide would be short if...". Delete it and state the fact that
    it was introducing.

## 9. Describe the present, not the history

Describe the subject as it is. The reasons for a design stay; its timeline goes.

- **Keep** the rejected alternative and its concrete failure, in the present
  tense: "interleaving the fields would shift every later offset".
- **Drop** "used to", "originally", "initially", "previously", "no longer",
  "until it was fixed", "since the change", and remarks that an older version of
  the code or the text was wrong.
- **Rewrite** "X broke, so it was changed to Y" as "Y, because X would fail in
  this way". If removing the history leaves a choice without a reason, restore
  the reason.
- **Keep measurements** of a rejected alternative; they are evidence.

Texts whose subject is history are exempt: changelogs, migration guides,
postmortems, and accounts of past events.

## 10. Sourcing: never write technical content from memory

A plausible wrong claim survives review longer than any stylistic fault, so this
section outranks every rule above it.

1. **Open the source before writing the claim**: the code, the specification,
   the man page, the official documentation, the measurement. Look in the
   project first, then retrieve it.
2. **An existing sentence is not evidence.** When rewording, check the claims
   that are carried over; the draft may predate the code.
3. **For a project's own behaviour, the code is the primary source.** Read the
   implementation, not only its comment. Take defaults and limits from where they
   are defined. Where code and docs disagree, write what the code does and report
   the discrepancy.
4. **Prefer primary sources** to summaries and blog posts. State the version when
   behaviour differs between versions.
5. **If a source cannot be found, stop and ask**, naming the document and the
   claim. Do not fill the gap from memory and do not blur the sentence to hide
   it.
6. Never invent references, quotations, numbers, flags or output.
7. Keep measured results, cited results and inferences distinguishable.

A worked example (§7.7) follows the same rule: every value and outcome in it is
something the real behaviour produces.

## 11. Figures

Use a figure for a structure, a flow, a state machine or a timeline that the
reader would otherwise have to rebuild from a paragraph. Cut one that restates a
sentence.

- Use a format that the document's target renders: Mermaid where it is supported,
  an image elsewhere. For LaTeX or a high-quality vector figure, use the
  `thesis-diagrams` skill.
- One idea per figure and one short label per element. Explanations go in the
  text.
- Draw it from the source (§10), render it, and check it for overlaps.
- Refer to it from the text. A caption says what is shown and how to read it, in
  at most three sentences.
- When editing existing text, offer a figure instead of inserting one unasked.

## 12. No artificial "humanizing"

Never degrade the text to look human or to lower a detector score: no deliberate
errors, no injected filler, no synonym swapping, no random punctuation, no
invisible characters. The legitimate means are specificity and clarity.

## Editing existing text

- Change the framing, not the facts. Keep every technical claim, number, citation
  and link target that carries content.
- Delete first. Reword only when a deletion leaves a fragment.
- Stay within the requested scope. Report a wrong claim outside it instead of
  silently rewriting it.

## Self-check before returning text

1. **Register:** search for `\b(I|we|our|us|you|your)\b` and "let us". Recast
   each hit, or justify it by the matching exception in §1.
2. **Generic nouns (§2):** for each, confirm that no concrete name or number was
   available.
3. **Deletion test:** cut every sentence that can go without losing content.
4. **Framing sweep (§8):** check the first and last sentence of each paragraph
   for an announcing opener or a verdict tail.
5. **Clarity (§7):** terms are defined before use, each concept has one name, no
   sentence carries two arguments, each rejected alternative has a concrete
   failure, and headings match their content.
6. **History (§9):** search for `used to|originally|initially|previously|no
   longer|was fixed|earlier version|now`.
7. **Sources (§10):** for each technical claim, name the file or document it was
   checked against in this session.
8. **Links and figures:** every target exists and covers the claim.

For papers and theses, also run the checks in `references/academic.md`.

## When not to use

- Commit messages: `commit-messages`. Code comments: `code-quality`.
- Text that needs a personal voice: cover letters, resumes, interview stories,
  personal messages. Those skills have their own rules.
- Chat replies, unless the user asks for this register.
