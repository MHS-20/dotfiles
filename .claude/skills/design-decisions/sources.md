# Sources

Citation depth: book + chapter only. Pages, sections and verbatim text are in `TechBooks/_extracts/`. "Read by" = who read the text for this skill (main session vs a subagent following `_extracts/_design-decisions-brief.md`; every subagent extract was checked by the main session for full triage, end summary and spot-checked quotes).

| Tag | Book | Role | Chapters used | Read by | Extract |
|---|---|---|---|---|---|
| `[SMT ch. N]` | *Software Mistakes and Tradeoffs* (Lelek, Skeet, 2022) | primary | 1–6, 8–13 in full; 7 skimmed | subagent | `software-mistakes-and-tradeoffs.md` (PDF = printed + 28) |
| `[FoSA ch. N]` | *Fundamentals of Software Architecture* (Richards, Ford, 2020) | primary | 1–21 in full; 22–24 skimmed; style rating figures 10-6…17-13 read as images by main session | subagent + main | `fundamentals-of-software-architecture.md` (printed + 20) |
| `[HP ch. N]` | *Software Architecture: The Hard Parts* (Ford, Richards, Sadalage, Dehghani, 2021) | primary | 1–4, 7, 8, 13, 15 in full; 5–6 decision level; 9–12, 14 decision rules + summaries | subagent | `software-architecture-the-hard-parts.md` (printed + 18) |
| `[PoSD ch. N]` | *A Philosophy of Software Design* (Ousterhout) | secondary | 3, 6, 10, 11, 19 (design-level pass); 4 cited from the code-quality build | main | `philosophy-of-software-design.md` (printed + 12) |
| `[CA ch. N]` | *Clean Architecture* (Martin, 2017) | secondary | 1–2, 12–19, 25, 30–31, 33–34 in full; 29 skimmed | main | `clean-architecture.md` (printed + 28) |
| `[CC2 ch. N]` | *Clean Code*, 2nd ed. (Martin, 2025) | secondary (owned-by) | 20, 23, 24, 25, 27 (Notion digest) — restate CA; cited where wording differs | main | `clean-code-2e.md` |
| `[ADP ch. N]` | *API Design Patterns* (Geewax, 2021) | secondary (main API depth) | 1–30 | subagent (resumed once after a usage-limit stop) | `api-design-patterns.md` (printed + 36) |
| `[DWA ch. N]` | *The Design of Web APIs* (Lauret, 2019) | secondary | 1–3, 5–7, 9, 11, 13 in full; 4, 8, 10, 12 decision level | subagent | `design-of-web-apis.md` (printed + 24) |
| `[LST ch. N]` | *Learning Systems Thinking* (Montalion, 2024) | secondary | 1–3, 5, 7–10 in full; 4, 6, 11, 12 skimmed with design-relevant passages read | main | `learning-systems-thinking.md` (PDF pages; no printed numbers) |
| `[SEG ch. N]` | *Software Engineering at Google* (Winters et al.) | secondary | 1 in full; 6 "Always Be Deciding"; 10 Design Docs section | main | `se-at-google.md` (printed + 28) |
| `[TT ch. N]` | *Team Topologies* (Skelton, Pais, 2019) — EPUB | secondary | 1 (Conway + cognitive load), 2 in full, 3 (cognitive load, boundary size, team API), 6 in full | main | `team-topologies.md` (sections; EPUB via `split_book.py`) |
| `[CCo ch. N]` | *Code Complete*, 2nd ed. (McConnell) | owned-by | 3 (3.2, 3.5 full), 4 skim, 5 (5.1, 5.4–5.5 full; 5.3 change/binding heuristics) | main | `code-complete.md` (PDF pages) |
| `[PP Topic N]` | *The Pragmatic Programmer*, 20th ed. | owned-by | Topics 8, 11, 12, 13, 27, 45 | main | `pragmatic-programmer.md` (PDF pages) |
| `[SWEG ch. N]` | *The Software Engineer's Guidebook* (Orosz) | owned-by | 13 §3, 15, 25 | main | `software-engineers-guidebook.md` (PDF pages) |
| `[ESE ch. N]` | *The Effective Software Engineer* | owned-by | 3 (scale/debt, PDF 48–52), 5 (analysis paralysis, NIH, gold-plating, PDF 72–75) | main | `effective-software-engineer.md` (printed + 16) |
| `[SGS ch. N]` | *Seriously Good Software* (Faella) | owned-by | 1 §1.1–1.4 | main | `seriously-good-software.md` (printed + 24) |
| `[ACC ch. N]` | *The Art of Clean Code* (Mayer) | owned-by | 3 (MVP) | main | `art-of-clean-code.md` (printed + 24) |
| `[SSSE ch. 7]` | *Skills of a Successful Software Engineer* | owned-by | 7 build vs buy (reused from work-coach extract, pp. 148–149) | earlier pass (main) | `skills-of-a-successful-swe.md` |

Also reused without re-reading (complete for the needed scope): ODSG ch. 8, 10 read/write models and layers (owner object-design; design-decisions links). Not used yet: none.

## Skipped or routed elsewhere (with owner)

- **distributed-systems:** SMT ch. 10–11 mechanics (dedup races, Kafka acks/commits); FoSA ch. 14, 15, 17 mechanics (broker/mediator, caches, sagas, sidecars); HP ch. 9–12, 14 (data ownership mechanics, eventual consistency patterns, data access patterns, orchestration vs choreography, 8 sagas, data mesh); HP ch. 6 DB-split steps and DB-type ratings; ADP ch. 17/21/23 snapshot details, ch. 29 back-off; DWA ch. 11 messaging/streaming infrastructure; CA ch. 27 services. Each extract keeps a short summary for that skill.
- **performance:** SMT ch. 5 and 8 benchmark/tuning depth; DWA ch. 10 protocol tuning; ESE ch. 3 scaling techniques; PoSD ch. 20.
- **security-audit:** ADP ch. 30 signing mechanics; DWA ch. 8 OAuth/token/TLS mechanics; FoSA ch. 9 endpoint security; CCo ch. 3 threat-model depth.
- **devops-sre:** rollout and canary mechanics (SWEG ch. 15, SMT ch. 12), chaos engineering (FoSA ch. 6), platform teams (TT ch. 5), on-call (SWEG ch. 24).
- **tech-lead-coach:** FoSA ch. 21 presenting, 22 team effectiveness, 23 negotiation (beyond the decision rules kept), 24 career; HP saga facilitation; TT ch. 4–5, 7–9; LST ch. 11 leadership; SEG ch. 6 rest; SWEG ch. 21–23.
- **object-design:** CA ch. 3–11, 20–24, 26, 32 (already there); CC2 ch. 27 layer detail; FoSA ch. 3 class-level metrics.
- **code-quality / refactoring / testing:** SMT ch. 3 and 7 code mechanics, ch. 13 DI/FP code; HP ch. 5 namespace refactoring mechanics; DWA ch. 13 implementation testing; FoSA ch. 6 cyclomatic complexity.
- **open-source:** SemVer for published libraries (SMT ch. 12, ADP ch. 24) → `maintaining-a-project.md` §5.
- **work-coach:** LST ch. 4–6 personal practices (reactions, breathing, learning plans).
- **No rules:** CA ch. 3–4, 6 paradigms; CA ch. 29 embedded specifics; CCo ch. 1–2; LST ch. 12 societal examples; FoSA ch. 24.

## Known source issues

- FoSA prints "5 minutes and 35 seconds" a year for five nines; arithmetic gives ≈5 min 15 s. The skill uses the computed value.
- ADP names the total-count field `resultCountEstimate` (ch. 7) and `totalResults` (ch. 21); its ch. 2 cross-references point to the wrong chapter numbers.
- PoSD's 10–20% investment figure is explicitly qualitative ("not aware of any empirical measurements").
