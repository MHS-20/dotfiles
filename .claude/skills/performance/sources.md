# Sources

Every rule carries a short tag (book + chapter). Exact locations (page, verbatim phrase) live in `TechBooks/_extracts/<book>.md`. **Read by** says who read the text: the main session, or an agent (one per book, run one at a time after the main session's books; each extract verified by the main session for full triage, end summary and sampled quotes against the PDF).

| Tag | Book | Role | Read by | Source | Chapters used | Skipped (owner) | Extract |
|---|---|---|---|---|---|---|---|
| Lat | Latency: Reduce delay in software systems (Enberg, Manning 2026) | primary | main | PDF (no printed page numbers; PDF pages cited) | 1–11 + front matter, all in full | appendix reading list, index; replication/partitioning/isolation/clock/CRDT mechanics → distributed-systems; lock ordering, memory-ordering correctness → code-quality; tracing/alerting/autoscaling → devops-sre | `latency.md` |
| EG | Efficient Go (Płotka, O'Reilly 2022) | secondary | agent | PDF (printed + 20) | 1, 3, 6–11, app. A in full | 2, 4, 5 note-only (Go language, CPU/scheduler, memory/GC mechanics; general principles kept); Prometheus/PromQL, SLO/alert mechanics → devops-sre; goroutine correctness → code-quality | `efficient-go.md` |
| OC | Optimized C++ (Guntheroth, O'Reilly 2016) | secondary | agent | PDF (printed + 20) | 1–13 in full | C++ mechanics (std::string internals, smart pointers, move semantics, copy elision, container/allocator APIs, iostream, Windows timer history) note-only; races/memory model/deadlock → code-quality; message-passing architecture → distributed-systems; library interface stability → design-decisions | `optimized-cpp.md` |
| DDIA | Designing Data-Intensive Applications (Kleppmann) | secondary | main | Notion digest only (quotes marked *(digest)*) | ch. 1 Describing Load / Performance / Coping with Load **re-read for this build**; ch. 3, 5–6, 8–9 latency entries reused from the existing extract | storage-engine internals (hash/SSTable/B-tree, column storage) → out of scope; all correctness mechanics → distributed-systems | `ddia.md` (Performance pass section) |
| RSE | Responsible Software Engineering | secondary | main | PDF (printed + 16) | ch. 6 in full | ch. 6 "Getting involved" and AI cooling case study (not code performance); ch. 1–3, 7 out of scope; ch. 4–5 → security-audit | `responsible-software-engineering.md` |

## Owned-by material

| Tag | Book | Chapters | Read for this build? | Extract |
|---|---|---|---|---|
| CCo | Code Complete 2nd ed. | ch. 25–26 | **yes, read in full from the PDF** (was an owned-by stub) | `code-complete.md` |
| ACC | The Art of Clean Code | ch. 5 | **yes, read in full** (was skim-only) | `art-of-clean-code.md` |
| CCC | Clean Code Cookbook | ch. 16 (16.0–16.7) | **yes, 16.2–16.6 read** (16.1, 16.7 reused) | `clean-code-cookbook.md` |
| SGS | Seriously Good Software | ch. 3–4 (skimmed: intros, comparisons, trade-offs, real-world, summaries; Java walk-throughs skipped), ch. 7–8 lines reused | **yes, ch. 3–4** | `seriously-good-software.md` |
| PoSD | A Philosophy of Software Design | ch. 20 | reused | `philosophy-of-software-design.md` |
| SMT | Software Mistakes and Tradeoffs | ch. 1, 5, 8, 13 | reused | `software-mistakes-and-tradeoffs.md` |
| Fowler | Refactoring | ch. 2 (performance and refactoring) | reused | `refactoring-fowler.md` |
| RaS | Refactoring at Scale | ch. 1 | reused | `refactoring-at-scale.md` |
| DWA | The Design of Web APIs | ch. 10 | reused | `design-of-web-apis.md` |
| SDI2 | System Design Interview vol. 2 | ch. 1, 4, 13 | reused | `system-design-interview-vol2.md` |
| DDS | Designing Distributed Systems | ch. 7, 16 | reused | `designing-distributed-systems.md` |
| FoSA | Fundamentals of Software Architecture | ch. 6, 9 | reused | `fundamentals-of-software-architecture.md` |
| BM | Building Microservices | ch. 4 | reused | `building-microservices.md` |
| CC2 | Clean Code 2nd ed. | ch. 12 (switch vs dispatch) | reused | `clean-code-2e.md` |

Not used: GCBC premature-optimization box (covered by CCo/ACC), ESE scaling techniques (decision-level, kept in design-decisions), SDI1 client caching (note only).

## Known source issues (not used as rules)

- **Latency:** Amdahl example says serial steps "1 and 2" (are 1 and 3, p. 53); L1 size 200 vs 100 KiB (pp. 60/104); "average latency is the inverse of throughput" (pp. 53, 208; true only at concurrency 1); vertical-partitioning sentence inverted (p. 164); leaderless writes called local (p. 130); quorum < 3 nodes "impossible" (p. 137); hash table "linear" average (p. 233); LOCK prefix "locks the memory bus" (p. 279); SPSC benchmark times mostly empty pops (pp. 304–307; used as a benchmark-bug example); Little's law 20 ms × 1,000/s given as 50 (p. 312); sleeps called "parallelizing", 120 vs measured 129.8 ms (p. 340); 2PL said to prevent deadlocks and MVCC called optimistic (pp. 336–338); HLC described as tolerance comparison (p. 389).
- **EG:** 60% of time × 20% faster stated as 18% system gain (p. 277; is 12%).
- **OC:** timer example captions mismatch code (pp. 53, 60–61); fixed-block allocator speedups inconsistent between ch. 4 and ch. 13; merge sort listed with constant extra space (p. 106); strlen timing unit (p. 149); Table 9-1 vs text numbers (pp. 221, 225–226); `lower_bound` and `insert().second` described wrongly (pp. 246, 254); sgetn vs read summary (p. 278); default atomic order said to be acq_rel (p. 291); debug-build profiles "just as relevant" (p. 38) contradicted by the debug-heap story (pp. 244–245) — the skill follows the latter. OC reports averages only and rejects statistics for small changes; recorded as a disagreement.
- **CCC 16.2 / 16.5 dogma:** "choose the more readable one, even if the benchmark says it performs badly"; avoid "Go, Rust, C++" — recorded as rejected in `when-not-to-optimize.md` §7.

## Quote policy

All quoted phrases were checked by script against the full PDF texts (Lat, EG, OC, RSE, CCo, ACC, CCC, SGS, PoSD, SMT, Fowler, RaS, DWA, SDI2, DDS, FoSA, BM) and the DDIA Notion digest; the few that match only after removing line-break hyphenation were confirmed by hand. CC2 quotes are checked against the CC2 extract (Notion digest). Own illustrative phrases are in italics; rules marked "reviewer judgment" aren't from a book.
