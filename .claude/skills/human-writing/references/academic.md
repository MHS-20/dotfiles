# Academic and LaTeX writing

Additions to `SKILL.md` for papers, theses and any `.tex` file. The general rules
still apply; where this file is stricter, it wins.

## Register

- The passive voice is correct here. Do not rewrite impersonal constructions into
  the first person for directness.

| Instead of | Write |
| --- | --- |
| we show / we demonstrate | it is shown that / the results show that |
| we propose a method | a method is proposed |
| our experiments indicate | the experiments indicate |
| in this paper we describe | this paper describes |
| we can see from Fig. 2 | Fig. 2 shows |

- Exception: if the venue's style guide or the existing text consistently uses
  the first-person plural, match it silently and do not mix the two.
- "It has been observed that" is correct but still a phrase. Do not open three
  consecutive sentences with it; alternate passive, impersonal subject and
  artefact as agent.
- Name the dataset, the layer, the baseline, the metric and the unit: "beam
  search raises recall@10 by 4.2 points on the Farsi split".
- Use the field's actual idiom, even when a generic phrase is smoother.

## Rhythm, measurably

- In a paragraph of four sentences or more, include at least one sentence under
  12 words and at least one over 30. The long one carries a single line of
  reasoning; if it joins two arguments, split it instead.
- At least one paragraph per section is markedly shorter or longer than its
  neighbours.
- Subject-first openings stay at roughly half of a section's sentences or fewer.
  The alternatives are phrase first, subordinate clause first, and citation first
  (`\citet{smith2021} showed that ...`).

Formal academic prose has low variance, which is what automated detectors score
against. A detector score is not the target; a reviewer's judgement is. Never
trade correctness, precision or register for a lower score.

## Sections

**Abstract.** No scene-setting sentence about the importance of the field. Open
with the problem or the contribution. Include at least one concrete number.

**Related work.** Do not write a per-paper list ("X et al. proposed A. Y et al.
proposed B."). Group by idea or shared limitation, put several citations behind
one claim where they support it, and take a stance: what the prior work did not
settle, where it disagrees with another line, why it does not transfer.

**Methods.** State versions, hyperparameters, hardware and seeds, not "standard
settings".

**Discussion and limitations.** Name real limitations with their mechanism.
Future work follows from something in the paper, not from adjacent topics.

**Background.** Every concept a later chapter relies on is defined here or at
first use. Later chapters add only what is specific to the system. Before relying
on a concept, search the earlier chapters; if it is missing, add a short
subsection or a one-sentence definition, and point to it.

## Self-narration in long documents

Chapters invite this trap (`SKILL.md` §8.3). Cut sentences such as "Chapter 4
ended on an asymmetry", "Figure 5.1 is the figure the rest of the thesis refers
back to", "the design question this chapter answers", and closing paragraphs that
preview the next chapter. A pointer attached to content stays:
`\cref{ch:evaluation} shows the measurements`.

## Sources and citations

- Look first in `refs/`, `papers/`, `docs/` and the `.bib` file. If the source is
  missing, retrieve it (publisher, arXiv, RFC, man page, source repository) and
  save it in the project's references directory.
- Every non-obvious technical assertion cites a work that was opened in this
  session or is verifiably in the project's references. Cite the section, figure
  or page, not only the work.
- A `\cite{}` key must exist in the `.bib`. Do not invent entries, DOIs, page
  numbers or quotations.
- When the code relies on an external contract (a library header, a POSIX page,
  an RFC), read and cite the contract, not the comment that paraphrases it.
- Where a source is ambiguous or silent, say so and attribute the uncertainty to
  it.
- Never blend the project's own measurement and a cited result into one
  unattributed sentence.
- Place citations and equations where a domain author would. Do not restate an
  equation in words unless the field's convention calls for it.
- Before writing `\cref{...}`, open the target and confirm that it covers the
  claim.

## Figures in LaTeX

Use the `thesis-diagrams` skill:

- Author the figure as a TikZ source under `figures/`, compile it with `figc`,
  and view the rendered PNG.
- Include the compiled PDF with
  `\includegraphics[width=\linewidth]{figures/out/<name>}`, in a `figure`
  environment with a `\caption` and a `\label`.
- Reference every figure from the prose (`Fig.~\ref{fig:x} shows ...`).
- Captions are impersonal and at most three sentences: what is shown, how to read
  it (line styles, numbering), what to notice. Longer reasoning goes in a
  paragraph that follows the figure's step numbers.
- Every element matches the code or the cited document, including transitions and
  the lane an action sits on. Keep palette and node styles consistent.

## Additional self-checks

1. Sentence-length spread and paragraph lengths meet the rhythm rules.
2. Subject-first openings are at most about half of each section.
3. Every `\cite{}` key resolves, and every cited work was opened.
4. Every `\cref` target covers the claim.
5. Every figure is compiled, viewed, captioned, labelled and referenced.
