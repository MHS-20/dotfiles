# Changelog

## 2026-12-26: after evals round 2
- Evals round 2: rule added to open only the needed files and sections; proposed edits applied (TechBooks/_evals/performance/REPORT-R2.md).

## 2026-12-26: evals round 1
- Edits proposed in evals round 1 applied (list and reasons in TechBooks/_evals/performance/REPORT.md).

## 2026-12-02 — v1: build + coverage pass (steps 3 + 3b)

- Built from the primary (Latency, all 11 chapters, read by the main session), the secondaries Efficient Go and Optimized C++ (read by agents one at a time, verified), DDIA ch. 1 (digest, re-read) and Responsible SE ch. 6 (PDF), plus owned-by chapters read for this build (Code Complete ch. 25–26, ACC ch. 5, CCC ch. 16, SGS ch. 3–4) and reused extracts (PoSD, SMT, Fowler, RaS, DWA, SDI2, DDS, FoSA, BM, CC2).
- Files: SKILL.md (15 core rules, workflow, disagreements map), 13 references, `checklists/performance-change.md`, templates `performance-investigation.md` and `benchmark-report.md`, `examples/worked-examples.md`, sources.md.
- Structure changes vs the plan draft: `colocation` became `colocation-and-data-placement` (adds the latency angle of replication and partitioning); new `resource-efficiency-and-cost` (capacity, cost per request, energy/carbon, hardware vs engineering time).
- Quote audit: every quoted phrase matched by script against the PDF texts / DDIA digest; own phrases converted to italics.
- Evals not run (per user).
