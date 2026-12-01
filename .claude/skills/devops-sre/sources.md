# Sources

Every rule carries a short tag (book + chapter). Exact locations (page, verbatim phrase) live in `TechBooks/_extracts/<book>.md`. **Read by** says who read the text: the main session, or an agent (one per book, run one at a time after the main session's books, from the shared brief `_extracts/_devops-sre-brief.md`; each extract checked by the main session for a triage row per chapter, an end summary and every quote re-matched by script against the PDF text). Page numbers are printed pages unless the row says PDF pages.

## Primaries and added books

| Tag | Book | Role | Read by | Source / offset | Chapters used | Skipped (owner) | Extract |
|---|---|---|---|---|---|---|---|
| SRE | Site Reliability Engineering (Beyer et al., O'Reilly 2016) | primary | main | PDF, printed + 26 | 1–34, App. A–F, all read page by page | Google infrastructure internals (Borg, Chubby, GFE), Paxos message flows, Auxon solver, contributor lists; retries/backoff/load-shedding mechanics → distributed-systems; percentile theory → performance | `site-reliability-engineering.md` |
| Acc | Accelerate (Forsgren, Humble, Kim; IT Revolution 2018) | primary | main | PDF, page numbers = PDF index | front matter, 1–16, App. A–C | acknowledgments, bibliography, index; leadership/transformational-leadership depth, ING case → tech-lead-coach; survey method → source caveats only | `accelerate.md` |
| SRW | The Site Reliability Workbook (Beyer et al., O'Reilly 2018) | primary | agent | PDF, printed + 32 | front matter, 1–21, App. A–C, all in full | GCLB/Maglev/anycast internals, retries/deadlines, consensus math → distributed-systems; design method, API structure → design-decisions; PII, config sandboxing → security-audit; test pyramid → testing; team formation, hiring ratios → tech-lead-coach; personal overload → work-coach | `site-reliability-workbook.md` |
| DOH | The DevOps Handbook, 2nd ed. (Kim, Humble, Debois, Willis, Forsgren; IT Revolution 2021) | primary | agent (re-run on the 2nd edition) | PDF pages (no folios; printed ≈ PDF − 61) | front matter, Parts I–VI ch. 1–23, Afterword, Appendices | bibliography, notes, index; leadership/culture conclusion → tech-lead-coach; security tooling detail → security-audit; product experimentation depth → out of scope | `devops-handbook.md` |
| FDSD | Fundamentals of DevOps and Software Delivery (Brikman, O'Reilly 2025) | primary | agent | PDF pages (calibre reflow, no printed numbers) | Preface, 1–11 in full | test design → testing; commit/PR style → code-review; service boundaries, API versioning → design-decisions; zero trust, VPN/SSH, crypto, secrets, TLS (ch. 7–8) → security-audit; caching, queues, CAP (ch. 9) → distributed-systems; CDN performance → performance | `fundamentals-of-devops.md` |
| CDep | Continuous Deployment (Servile, O'Reilly 2024) | added (Drive) | agent | PDF, printed + 20 | 1–12 + all case studies (AutoScout24, OTTO, N26, ClimatePartner, Motability, REA, Maze, TravelPerk) | preface/conclusion (no rules), index; test design depth (pyramid, CDC mechanics) → testing; supply chain, PII, bot permissions → security-audit; resilience patterns → distributed-systems; performance → performance; boundaries → design-decisions | `continuous-deployment.md` |
| LiA | Logging in Action (Wilkins, Manning 2022) | secondary | agent | PDF, printed + 28 | 1–11, App. A–E | Ruby plugin internals (ch. 9) and install guides (App. A) → tool walkthroughs; reference tables (App. B–C) kept as rules only; PII masking depth → security-audit | `logging-in-action.md` |
| GOK | GitOps and Kubernetes (Yuen et al., Manning 2021) | added (local) | agent | PDF, printed + 22 | 1–11, App. A–C | tool setup appendices; RBAC design, signed commits/images, registry policy, secret stores → security-audit; unit-test/coverage advice → testing | `gitops-and-kubernetes.md` |
| KBP | Kubernetes Best Practices, 2nd ed. (Burns et al., O'Reilly 2024) | added (local) | agent | PDF, printed + 22 | 1–21 | RBAC, PSA levels, RuntimeClass, network-policy design, secrets encryption, supply chain → security-audit; ML training specifics → out of scope; operator coding → code-quality; mesh retries/breakers → distributed-systems; latency tuning → performance | `kubernetes-best-practices.md` |

## Secondaries and owned-by chapters

Read by one agent (agent-owned) from the PDFs; routed "→ devops-sre" chapters in books other skills already own. Extract `_devops-sre-owned.md`.

| Tag | Book | Chapters read | Offset | Skipped (owner) |
|---|---|---|---|---|
| SDO | Securing DevOps (Vehent, Manning 2018) | 7–10, 13 (ops side) from the PDF; 2, 4 reused from `securing-devops.md` (Notion digest) | printed + 24 | detection rules, WAF/IDS signatures, pipeline hardening → security-audit |
| HK | Hacking Kubernetes (Martin & Hausenblas, O'Reilly 2021) | 9–10 cluster-ops and fire-drill parts only (rest in `hacking-kubernetes.md`) | printed + 16 | credentials, CA in KMS, Falco rules, honeypots, audit-log detection → security-audit |
| CAAP | Cloud Application Architecture Patterns (Brown, Woolf, Yoder; O'Reilly 2025) | 3 (External Configuration), 9 (migration, pave the road) | printed + 44 | 6 Rs, Refactor the Monolith → design-decisions; team definitions → tech-lead-coach; vaults, SAST/DAST → security-audit |
| BM | Building Microservices, 2nd ed. (Newman) | 7, 8, 9 (testing-in-production parts), 10, 12 (ops parts) | printed + 26 | timeouts, retries, bulkheads, CAP → distributed-systems; container isolation → security-audit; ownership models → tech-lead-coach |
| MP | Microservices Patterns (Richardson) | 11 §11.2–11.4, 12 | printed + 30 | security §11.1, secrets → security-audit; discovery, breakers → distributed-systems |
| SEG | Software Engineering at Google | 14 (production-testing parts), 23, 24, 25 | printed + 28 | test design → testing; retries, replication → distributed-systems |
| BEDM | Building Event-Driven Microservices (Bellemare) | 2 (CMS sections), 14, 16 | printed + 18 | schema evolution, messaging → distributed-systems |
| ASDI | Acing the System Design Interview (Tan) | 1 §1.4.5, 2 §2.5, 12 (client release) | printed + 32 | App. E–F absent from the local PDF (noted) |
| SDI2 | System Design Interview vol. 2 (Xu & Lam) | 5 (metrics monitoring) | PDF pages | storage internals → distributed-systems |
| DDS | Designing Distributed Systems, 2nd ed. (Burns) | 14 | printed + 18 | — |
| SWEG | The Software Engineer's Guidebook (Orosz) | 24 | PDF pages | career and leadership → work-coach / tech-lead-coach |
| MSiA | Microservices Security in Action | App. D | printed + 27 | security → security-audit |
| TT | Team Topologies (Skelton & Pais) | 5 (platform-team parts) | EPUB (sections) | team design depth → tech-lead-coach / design-decisions |
| LTDD | Learning Test-Driven Development | 13 | printed + 32 | TDD → testing |
| EG | Efficient Go (Płotka) | 6 (observability parts) | printed + 20 | efficiency analysis → performance; ch. 6 has no SLO/alert mechanics (noted) |

Notion root `3466da3fac8580fcb451c097e3aa71a0` was checked for digests of these books; digests were used only to locate passages, never as the source of record (except SDO ch. 2, 4 as noted).

## Known source issues (not used as rules)

- **SRW:** availability query in Table 2-2 is missing a closing parenthesis; App. A example SLO numbers differ from ch. 2's; says unit testing for Prometheus rules isn't broadly adopted — `promtool test rules` now exists; several tools dated (Stackdriver names, Borgmon-era terms).
- **DOH (2nd ed.):** a Part IV/III cross-reference is wrong; Sprouter removal dated "early 2001" (should be 2011); Westrum table prints "Failure causes injury" (should be inquiry); Amazon deploy counts vary between passages; a separation-of-duties sentence reads as if SoD should be implemented as a control when the surrounding text argues for pairing and review instead. Many ligatures (fi, fl, ff, Th) drop out of the PDF text; quotes were matched after normalization.
- **FDSD:** some tables truncated in the reflowed PDF; SLA and SLO wording mixed in places; GitHub Actions examples use old action versions.
- **CDep:** says "30 minutes" in one place and "20 minutes" in another for TravelPerk's scheduled deploy; Table 3 is garbled in the PDF.
- **LiA:** Fluentd buffer defaults stated as of the book's version; demo configs are insecure (HTTP UI, default admin/changeme) — not to copy; minor typos; no mention of Log4Shell.
- **GOK / KBP:** Flux v1, Helm v2, deprecated API versions (`extensions/v1beta1`) and Drone examples with `latest` and cluster-admin are dated; KBP ch. 18 says changes "are automatically reflected in the cluster state in Git" (direction garbled); internal contradictions on traffic replay (KBP ch. 7 vs ch. 20); Cluster Autoscaler custom-metric limits stated as of 1.15.
- **Owned books:** ASDI recommends Pushgateway beyond its intended use; EG swaps push/pull in one passage; SWEG labels a tripped circuit breaker "closed"; MP listings use `:latest` with `imagePullPolicy: Always`, contradicting its own versioned-tag advice, and states 30 s vs 60 s for the same setting; MP's Istio examples use removed Mixer and API versions; SDI2 says "per day" where per-second rates are meant; LTDD orders CI → continuous deployment → continuous delivery (reversed).

## Quote policy

All quoted phrases were checked by script (`qcheck.py`: normalizes ligatures, curly quotes and line-break hyphens; splits on ellipses) against the full PDF text dumps of every book above, plus the extracts; the few that match only after removing hyphenation were confirmed by hand. Own illustrative phrases are in italics and unquoted; numbers marked "derived" in `examples/worked-examples.md` are arithmetic on book figures.
