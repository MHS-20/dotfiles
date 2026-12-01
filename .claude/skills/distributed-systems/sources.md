# Sources

Every rule carries a short tag (book + chapter). Exact locations (page, section, verbatim phrase) live in `TechBooks/_extracts/<book>.md`. **Read by** says who read the text and from what: the main session or an agent (one agent per book, run one at a time; each extract verified by the main session for full triage, end summary and sampled quotes against the PDF).

| Tag | Book | Role | Read by | Source | Chapters used | Skipped (owner) | Extract |
|---|---|---|---|---|---|---|---|
| DDIA | Designing Data-Intensive Applications (Kleppmann, 1st ed.) | primary | main | **Notion digest only** (no local PDF; no chapter marked core/light) | 1–12 (2, 3, 10 skimmed for decision rules) | storage/query internals (2–3) → out of scope/performance; percentiles depth (1) → performance; ch. 12 "Doing the Right Thing" (ethics) → out of scope, privacy → security-audit | `ddia.md` |
| TDS | Think Distributed Systems (Tornow, 2025) | primary | main | PDF (printed + 20) | 1–12 (1 skimmed) | mental-model essays, analogies; SLO mechanics → devops-sre | `think-distributed-systems.md` |
| BM | Building Microservices, 2nd ed. (Newman) | primary | main | Notion digest; PDF for quote checks | 3–6, 12–13 full; 1, 2, 8, 9, 10, 14 skimmed | 7 Build → devops-sre; 11 Security → security-audit; 15 Org → design-decisions/tech-lead-coach; 16 Evolutionary architect → design-decisions; deployment/K8s/observability tooling → devops-sre | `building-microservices.md` |
| MP | Microservices Patterns (Richardson) | primary | main | Notion digest; PDF for quote checks | 3, 4, 6, 7, 13 full; 1, 2, 5, 8, 10 (contract part), 11 skimmed | 9 testing → testing; 12 deploying → devops-sre; 11 security/config → security-audit/devops-sre; Java/Eventuate code | `microservices-patterns.md` |
| DDS | Designing Distributed Systems, 2nd ed. (Burns) | secondary | agent | Notion digest (ch. 3–16) + PDF (ch. 1–2, not in digest; printed + 18) | 1–16 (1, 3, 5, 14, 15 skimmed) | container/K8s mechanics, monitoring mechanics → devops-sre; building AI systems (ch. 15) → out of scope | `designing-distributed-systems.md` |
| BEDM | Building Event-Driven Microservices (Bellemare) | secondary | agent | PDF (printed + 18) | 1–8, 13, 14, 16 (deploy patterns) full; 9–12, 15 skimmed | 17 recap; containers → devops-sre; ACL/PII → security-audit; microfrontends → design-decisions; framework walkthroughs; general testing → testing | `building-event-driven-microservices.md` |
| CAAP | Cloud Application Architecture Patterns (Brown, Woolf, Yoder, 2025) | secondary | agent | PDF (printed + 44) | 3, 4, 6, 7, 10 full; 1, 2, 5, 9 skimmed | 8 client apps, 5 DDD → design-decisions; ch. 9 ops, external config → devops-sre. Known issues: CAP "CA" framing (corrected in skill); claims every replica gets its own event copy (wrong with consumer groups, not used); CQRS dual write (flagged in skill) | `cloud-application-architecture-patterns.md` |
| SDI1 | System Design Interview vol. 1 (Xu, 2020) | secondary | agent | Notion digest ch. 1–15; PDF for tables/figures (ch. 2, 6, 8) and quote checks (no printed page numbers; PDF pages cited) | 1–15 | 16 reading list; interview coaching (ch. 3) → note only; logging/CI → devops-sre; appKey, pre-signed URLs, DRM → security-audit; client caching → performance; codecs → skipped | `system-design-interview-vol1.md` |
| SDI2 | System Design Interview vol. 2 (Xu, Lam) | secondary | agent | PDF (no printed page numbers; PDF pages cited) | 1–13 | interview coaching → note only; security/compliance → security-audit; alerting, chaos, rollout → devops-sre; CPU pinning, mmap, GC tuning → performance; build vs buy → design-decisions; email protocols, FIX, map projections skimmed. Known issue: "choose two" CAP framing (corrected in skill); exactly-once figures (ch. 4, 6) not extracted | `system-design-interview-vol2.md` |
| ASDI | Acing the System Design Interview (Tan) | secondary | agent | Notion digest ch. 1–17 + app. A, D; PDF (printed + 32) for Table 3.1 and three ch. 12 passages, and quote checks | 3–17, app. D (1–2 skimmed) | app. B OAuth → security-audit; app. C C4, app. A decision, ch. 6 API styles/versioning → design-decisions; app. E–F experiments/rollout → devops-sre; ch. 2 coaching → note only. Known errors not used as rules: Kafka exactly-once absorbs user retries (used as a mistake), coordinator crash "causes inconsistency" in 2PC, vector clocks called gossip, CQRS defined too broadly, Airbnb check-then-insert allows write skew | `acing-the-system-design-interview.md` |

## Owned-by material reused (not re-read; from existing extracts)

| Tag | Book | Chapters | Extract |
|---|---|---|---|
| HP | Software Architecture: The Hard Parts | ch. 2, 6, 9–12, 14 (data ownership, distributed data access, workflows, sagas, analytical data) | `software-architecture-the-hard-parts.md` |
| SMT | Software Mistakes and Tradeoffs | ch. 2, 8, 10, 11 (dedup races, Kafka acks/commits, delivery semantics, partitioning) | `software-mistakes-and-tradeoffs.md` |
| FoSA | Fundamentals of Software Architecture | ch. 14, 15, 17 mechanics | `fundamentals-of-software-architecture.md` |
| ADP | API Design Patterns | ch. 29 request retrial | `api-design-patterns.md` |
| DWA | The Design of Web APIs | ch. 11 (async, webhooks, streaming) | `design-of-web-apis.md` |
| CA | Clean Architecture | ch. 27 Services: Great and Small — **read from the PDF for this build** (printed + 28; was only noted before) | `clean-architecture.md` |

## Not used

- **Foundations of Scalable Systems**: left out (user decision 2026-12-02; Notion digest only, no PDF).

## Quote policy

All quoted phrases were checked by script against the PDF texts (TDS, BM, MP, DDS, BEDM, CAAP, SDI1, SDI2, ASDI, HP, SMT, FoSA, ADP, CA). DDIA quotes are checked against the Notion digest only and are marked *(digest)* where they appear. Illustrative phrases of my own are in italics, not quotes. Rules marked "reviewer judgment" aren't from a book.
