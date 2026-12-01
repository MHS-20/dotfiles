# Sources

Tags give book and chapter only. Verbatim phrases, sections and page numbers live in the extracts: `~/Documents/TechBooks/_extracts/` (`looks-good-to-me.md`, `se-at-google.md`, `refactoring-fowler.md`, `code-complete.md`).

| Book | Chapters used | Feeds | Source text |
|---|---|---|---|
| *Looks Good to Me: Constructive Code Reviews* (Adrienne Braganza) | **All 13 chapters.** 1 (CI vs. human review, coverage/participation, introducing a process); 2 (review systems, PR elements, participants' contracts, session length, team tempo); 3 (goals, workflow, review focus, blocking vs. non-blocking, approvals, refinement); 4 (team working agreement: response times, PR size, obvious/expected/tough issues, self-approval, nitpicks, consequences); 5 (automation, gate checks, secrets, PR templates, metrics caveat); 6 (comments: 5P, signals, Conventional Comments, MoSCoW caveat, Triple-R, tone, praise); 7 (how reviews go wrong); 8 (delays); 9 (loopholes, metrics); 10 (Emergency Playbook); 11 (pair programming); 12 (mob programming); 13 (AI) | SKILL.md, all references, checklists, examples, templates (pr-description, team-working-agreement) | Notion digest (Soft Skills → Looks Good to Me); 1, 3, 4, 11, 12 read fully in the coverage pass; 2, 5–10, 13 read in the pilot and re-checked for caveats |
| *Software Engineering at Google* (Winters, Manshreck, Wright) | 3 (Readability section only); 8 (Style Guides and Rules); 9 (Code Review) | SKILL.md, what-to-look-for (§5, §9), writing-comments, receiving-feedback, team-process (approvals at scale, style guides), pr-authoring | PDF `Software Engineering/Practices/Software Engineering at Google.pdf` |
| *Refactoring* (Martin Fowler, 1st ed.) | 3 (Bad Smells in Code: all 22 smells) | what-to-look-for §10 (smells table), SKILL.md rule 8 and "What not to do" | Notion digest (SWE → Refactoring) |
| *Code Complete*, 2nd ed. (Steve McConnell) | 21 Collaborative Construction (read in full, code-quality coverage pass 2026-11-30): reviews vs testing, checklists from defect data, review rate/session length, inspections vs walk-throughs vs code reading, appraisals/management, author's decision, pairing keys | team-process (setting up, metrics, pairing), receiving-feedback | PDF `Software Engineering/Practices/Code Complete - A Practical Handbook of Software Construction.pdf`; extract `_extracts/code-complete.md` |
| Original skill (pre-2026-11-30) | — | correctness and simplification lists, SOLID, concurrency spot-check, report format | `~/.claude/skills/code-review` before the pilot |

Skipped, with reasons:
- *SE@Google* ch. 3 apart from Readability (asking questions, teaching, documentation, communities): owned by work-coach. Ch. 8 tool names and the BUILD-file retrofit numbers: tool detail. Other chapters: owned by testing, design-decisions, work-coach and tech-lead-coach (see SKILLS_PLAN.md).
- *Refactoring* ch. 1–2, 4–15: owned by the refactoring skill (process and catalog) and the testing skill (ch. 4).
- *Code Complete*: all chapters except 21 are owned by code-quality, testing (22), work-coach (23), refactoring (24), performance (25–26) or skipped; see `~/.claude/skills/code-quality/sources.md`. Ch. 21 skipped parts: inspection-meeting mechanics (bell, scribe forms), the dog-and-pony show, CMM aside, study citations kept only as rough numbers.
- *LGTM*: tool comparison table (ch. 3, dated vendor detail), anecdotes and study statistics (motivation only), the further-reading lists.

Ownership: the smells catalog belongs to the **refactoring** skill (`~/.claude/skills/_shared/rule-owners.md`). `what-to-look-for.md` §10 is the reviewer's short form and will link there once refactoring is built.

Rules without a book tag (walk-through-by-hand, report-don't-fix, report format, concurrency spot-check) come from the original skill. The "DTOs at a boundary" exception in the smells table is reviewer judgment and says so where it appears.

Tags in the files: `[CCo ch. N]` = *Code Complete*, 2nd ed.; `[LGTM ch. N]` = *Looks Good to Me*; `[SE@Google ch. N]` = *Software Engineering at Google*; `[Refactoring ch. 3]` = *Refactoring*, 1st ed.
