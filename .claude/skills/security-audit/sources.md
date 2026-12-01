# Sources

Extracts live in `~/Documents/TechBooks/_extracts/`. Quotes in the skill are verbatim from the source text: the PDF via `pdftotext`, or a Notion digest of the book's own sentences, marked *(digest)*. They were checked by script against those texts on 2026-12-02. Locations are printed pages, or digest section headings for digest-read books.

| Tag | Book | Role | Read by | Source and offset | Chapters used | Extract |
|---|---|---|---|---|---|---|
| DSS | Kohnfelder, *Designing Secure Software* (No Starch 2021) | primary | main session | Notion digest `3466da3fac85806b98ecdabf0d0ab86f` | 0–14 (0, 14 skimmed) | `designing-secure-software.md` |
| SbD | Johnsson, Deogun, Sawano, *Secure by Design* (Manning 2019) | primary | main session | PDF, printed + 31 | 1–14 (3 skimmed for DDD) | `secure-by-design.md` |
| TM | Tarandach & Coles, *Threat Modeling: A Practical Guide* (O'Reilly 2021) | primary | main session | PDF, printed + 44 | intro, 1–6, app. A (skim) | `threat-modeling-practical-guide.md` |
| ASiA | Madden, *API Security in Action* (Manning 2020) | secondary | main session | Notion digest `3e66da3fac85806d952ae96c903124b2` | 1–11; 12–13 (IoT) skimmed | `api-security-in-action.md` |
| SDO | Vehent, *Securing DevOps* (Manning 2018) | secondary | main session | Notion digest `3e46da3fac85809392c6ce994ae1f2e8` | 1–6, 11–12; 7–10, 13 skimmed | `securing-devops.md` |
| RSE | Wakabayashi, *Responsible Software Engineering* | secondary | main session | PDF, printed + 16 | ch. 4–5 | `responsible-software-engineering.md` |
| D0 | Lim, *From Day Zero to Zero Day* (No Starch) | secondary | agent, verified by main | Notion digest `3466da3fac8580848d0efeaff9400917` | 0–10 (4–6 skimmed; RE tradecraft out of scope) | `from-day-zero-to-zero-day.md` |
| MSiA | Siriwardena & Dias, *Microservices Security in Action* (Manning 2020) | secondary | agent, verified by main | PDF, printed + 27 | 1–13 in full; app. F, H; A–C, G, K skimmed | `microservices-security-in-action.md` |
| SSCS | Crossley, *Software Supply Chain Security* (O'Reilly 2024) | secondary | agent, verified by main | PDF, printed + 23 | preface, 1–11, appendix | `software-supply-chain-security.md` |
| CSF | Rice, *Container Security* / *Container Security Fundamentals* (O'Reilly 2020) | secondary | agent, verified by main | PDF, printed + 18 | 1–14, app. A | `container-security-fundamentals.md` |
| HK | Martin & Hausenblas, *Hacking Kubernetes* (O'Reilly 2021) | secondary | agent, verified by main | PDF, printed + 16 | 1–10, app. A–B | `hacking-kubernetes.md` |

**Owned-by material from other skills' books** (collected in `_extracts/_security-audit-owned.md`):
- **Read for this build:**
  - BM ch. 11 Security (Notion digest)
  - MP ch. 11 §Developing secure services (Notion digest)
  - DDIA ch. 12 "Doing the Right Thing" (Notion digest)
  - SDI2 ch. 11 payment security (PDF pp. 418–438)
- **From existing extracts:**
  - CCC ch. 22, 25
  - SEG ch. 8, 21, 22
  - ADP ch. 7, 30
  - DWA ch. 8–9
  - BEDM ch. 14
  - SDI1 ch. 10, 14
  - SDI2 ch. 1, 10
  - ASDI ch. 3, 13, 14
  - DDIA ch. 4, 11
  - FoSA ch. 9
  - DDS (separate edge/internal certificates)
  - SMT ch. 9
  - PP Tip 73
  - HtOS pp. 249–250
  - MP ch. 6
  - AoCC U13

**Who read what.** The main session read the three primaries, ASiA, SDO, RSE ch. 4–5, the four gap chapters above and all owned-by extracts. Agents read D0, MSiA, SSCS, CSF and HK, one at a time. Each agent extract was checked by the main session: triage covers every chapter, an end summary is present, and every quote was re-checked by script against the source text, with only quote-pairing or hyphenation artifacts left. MSiA's first pass used keyword filtering; it was sent back and ch. 1–13 were re-read in full. Its appendices remain filter-read except OPA and SPIFFE.

## Not used, with owners

- **CEH Study Guide**: dropped by the user (offensive certification material, out of scope).
- **Offensive tradecraft** in D0 (RE walkthroughs, PoC construction, emulation, symbolic execution, Frida) and HK attack walkthroughs: out of scope; only defender rules kept.
- **IoT/DTLS/OSCORE mechanics** (ASiA ch. 12–13): only the general crypto, replay and offline-authorization rules kept.
- **Logging pipelines, IDS operations, incident-response process** (SDO ch. 7–10, BM respond/recover): → devops-sre.
- **CI/CD mechanics, deploy strategies, cluster operations** (SDO ch. 2, 4; CSF, HK, MSiA setup appendices): → devops-sre.
- **Fuzz harness and test code** (D0 ch. 7–9; SbD ch. 8 unit tests): → testing (strategy kept here).
- **Vulnerability disclosure, CVE requests, bounty operations as maintainer** (D0 ch. 10; DSS ch. 14; SSCS ch. 8): → open-source.
- **DDD method, aggregates, object construction** (SbD ch. 3, 6): → object-design / design-decisions.
- **Race and concurrency mechanics, exception style** (SbD ch. 7, 9): → code-quality.
- **Circuit breakers, bulkheads, timeouts, idempotency mechanics**: → distributed-systems.
- **Supply chain GRC frameworks, manufacturing/HBOM, training programs** (SSCS ch. 2, 10, 11): noted only.
- **Leadership persuasion for threat modeling** (TM ch. 6): → tech-lead-coach.

## Known source issues

- **SDO:**
  - ch. 3: CSP `child-src` recommended against clickjacking (it should be `frame-ancestors`); X-XSS-Protection treated as required (deprecated); defunct tools (nsp, Greenkeeper, zap2docker).
  - ch. 4: inline Duo secret; deprecated sshd options.
  - ch. 5: HPKP recommended (removed from browsers); TLS 1.2-only "modern".
  - ch. 6: DCT/Notary v1, OAuth `repo` scope (now GitHub Apps/OIDC).
- **SbD:** Listing 6.14 doesn't compile; §12.4.2 `&&` should be `||`. Principles used, code not.
- **DSS:** the ch. 9 payroll fix is reconstructed in the digest; CAS is legacy and used only as an illustration.
- **TM:** the CTM checklist row is interleaved by PDF layout (split correctly in the extract); the methodology grades are "unscientific" per the authors.
- **MSiA:**
  - the claim that etcd Secrets are encrypted by default since 1.7 is wrong.
  - Samples to flag:
    - `cluster-admin` bindings
    - hostname verification off
    - `allow.everyone.if.no.acl.found=true`
    - wildcard `aud`
    - client secret in SPA code, with PKCE disabled and the issuer check skipped
    - keys pulled from Git
    - TLS 1.0/1.1 enabled
  - *Istio ≥1.5 mTLS by default* is misleading; the book itself corrects it on p. 321.
  - Outdated: Zuul and Spring Security OAuth (EOL), Istio 1.4–1.5 APIs.
- **SSCS:** says the CA generates the signer's private key (wrong); Log4Shell given as CVE-2021-45046 (it's 44228); VEX defined only as "not affected"; SCA expanded inconsistently; no cosign/pinning/fork-PR mechanics (gap).
- **CSF:** default capabilities said to include `CAP_SYS_ADMIN` (contradicted by its own output); cgroup v2, user namespaces, rootless and seccomp described as unsupported or alpha (outdated); PSP; OWASP 2017 mapping.
- **HK:** says little on the RBAC verbs `escalate`/`bind`/`impersonate`, `nodes/proxy`, `pods/exec`, Secrets `list`; IMDS guidance only by pointer. The skill states these as reviewer judgment from Kubernetes RBAC good practice.
- **ASiA:** 2019–2020 versions (OWASP API Top 10 2019, Natter/Spark code); the principles hold.
- **D0:** digest-only, no PDF page numbers; Electron defaults described are old.
- **Reviewer judgment** (not from the books, labelled in the text): GitHub Actions specifics, hash-pinning mechanics, dependency-confusion fixes, cosign/Notation usage, Kubernetes RBAC dangerous-verb list, severity label definitions in `security-review-method.md` §4.
