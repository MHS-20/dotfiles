# Changelog

## 2026-12-26: after evals round 2
- Evals round 2: rule added to open only the needed files and sections; proposed edits applied (TechBooks/_evals/design-decisions/REPORT-R2.md).

## 2026-12-26: edits after evals round 1 (user decisions)
- Remaining edits proposed in evals round 1 applied (list and reasons in TechBooks/_evals/design-decisions/REPORT.md).
- An explicit request for a design doc on an easily reversible choice gets a short doc, after one line saying a PR note would do.

## 2026-12-02 — initial build (step 3 + 3b coverage in one pass)
- Built from 3 primaries (SMT, FoSA, HP) and secondaries PoSD, CA, CC2, ADP, DWA, LST, SEG, TT, plus owned-by material from CCo, PP, SWEG, ESE, SGS, ACC, SSSE (see `sources.md`).
- Reading split (user decision): the main session read CA, PoSD, SEG, TT, LST and all owned-by material first. Five subagents then ran one at a time, each producing its own `_extracts/` file from a shared brief: SMT, FoSA, HP, ADP, DWA. The ADP agent was resumed after a usage-limit stop. The main session checked each extract (triage covers every chapter, end summary present, quotes spot-checked), read the FoSA rating figures as images, and corrected the five-nines figure.
- 8 reference files (tradeoff-analysis, architecture-characteristics, modularity-and-boundaries, api-design, systems-thinking, reversibility-and-tracer-bullets, team-and-architecture, common-mistakes); templates design-doc and ADR; checklist design-review; examples/worked-examples.
- Rule → *Why* → source format from the start; disagreements recorded with Apply lines (see the SKILL.md map).
- No evals (step 5) and no senior review (step 6) yet, per user.
