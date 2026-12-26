# Changelog

## 2026-12-26: after evals round 2
- Evals round 2: rule added to open only the needed files and sections; proposed edits applied (TechBooks/_evals/object-design/REPORT-R2.md).

## 2026-12-26: evals round 1
- Edits proposed in evals round 1 applied (list and reasons in TechBooks/_evals/object-design/REPORT.md).

## 2026-11-30 — initial build (step 3 + 3b coverage in one pass)
- Built from ODSG (full extract), GoF (all 23 patterns incl. Implementation/Related, ch. 1–2, 29), Clean Architecture (ch. 5, 7–11, 20–24, 26, 32), Clean Code 2e (ch. 12, 13, 19, 26), Refactoring Guru (OO smells + generalization techniques), SGS ch. 9, Clean Code Cookbook (ch. 2, 3, 10.3, 14, 15, 19, 24.1), Code Complete ch. 6.
- 8 reference files, checklist, 8 good/bad pairs. Disagreements recorded with Apply lines: DIP strictness (CA vs ODSG/GoF/CC2), bijection vs role-specific models (CCC vs CA/ODSG), ORM no-arg constructors (CCC vs CA), empty hooks (CCC vs GoF), nulls (CCC vs GCBC/ODSG), CA vs ODSG layer ceremony.
- No evals yet (step 5) and no senior review (step 6).

## 2026-11-30 — fix-up pass (audit against SKILLS_PLAN)
- Every rule rewritten as Rule → *Why* (the concrete failure it prevents) → source; patterns catalog gets a *Why it exists* per pattern from the GoF Motivation sections.
- Read what had been missed: the Motivation sections of all 23 GoF patterns, Clean Code Cookbook 2.0–2.7, the rest of Clean Architecture ch. 26 (Main as a plugin per environment → new rule). Extracts updated.
- Traced quoted phrases against the extracts and PDFs: fixed 10 non-verbatim quotes (paraphrases now unquoted or replaced with the exact text).
- code-review links to object-design (SKILL.md related skills, what-to-look-for SOLID line); code-review's own `solid.md` duplicate logged in rule-owners for step 4.
- No `evals/` folder and no `_shared/sources-index.md`, matching code-review and code-quality (user decision).
