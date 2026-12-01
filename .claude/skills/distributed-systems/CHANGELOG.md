# Changelog

## 2026-12-02 — v1: build + coverage pass (steps 3 + 3b)

- Built from all four primaries (DDIA from the Notion digest; TDS from the PDF; BM and MP from the Notion digests with PDF quote checks), the secondaries read by agents one at a time (DDS, BEDM, CAAP, SDI vol. 1–2, Acing SDI), and owned-by entries from the HP, SMT, FoSA, ADP, DWA and CA extracts.
- Files: SKILL.md (15 core rules, workflow, disagreements map), 13 references, templates `system-design-writeup.md` and `failure-mode-analysis.md`, `checklists/distributed-design-review.md`, `examples/worked-examples.md`, sources.md.
- Quote audit: every quoted phrase matched against the source texts by script; my own illustrative phrases converted to italics; DDIA quotes marked *(digest)*.
- Cross-links: design-decisions (SKILL.md, `modularity-and-boundaries.md`, `api-design.md`) and object-design (SKILL.md, `boundaries-and-layers.md`) now point at specific files; `_shared/rule-owners.md` rows added.
- Evals not run (per user).
