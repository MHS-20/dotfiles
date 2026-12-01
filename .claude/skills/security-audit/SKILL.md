---
name: security-audit
description: "Defensive security review and secure design for code, APIs, services and deployments you own: threat modeling (STRIDE, trust boundaries, risk ranking), input validation, injection and bug classes (SQLi, XSS, path traversal, SSRF, XXE, deserialization, ReDoS, overflows, TOCTOU), authentication (password hashing, MFA, sessions, JWT, OAuth2/OIDC), authorization (IDOR, deny-by-default, RBAC/ABAC, confused deputy), secrets and crypto, API security (rate limits, CORS, CSRF, headers, replay), service-to-service (mTLS, token exchange, mesh), supply chain (dependencies, CVE triage, SBOM, signing, CI hardening), containers and Kubernetes, privacy and security logging, and rating and writing findings. Use when reviewing a diff, design, API, Dockerfile, manifest, CI config or dependency for security, designing auth or data handling, triaging CVEs or scanner output, or threat-modeling. Not for retries/idempotency, API versioning, code style, test design, CI/deploy mechanics, or OSS disclosure."
---

# Security audit

The standard in one sentence: **model the threats before choosing controls, validate and authorize at every trust boundary on the server, use proven mechanisms (frameworks, parameterized APIs, standard crypto and protocols) instead of homegrown ones, give every component and credential the least privilege for the least time, treat the supply chain and the pipeline as attack surface, keep secrets and personal data out of code, images and logs, and report findings with exploitability, impact and a fix, without theater and without dogma.** [TM intro; DSS ch. 2–4; SbD ch. 1; ASiA ch. 1; SSCS ch. 5]

Bar: a strict senior security reviewer at a top company. Every finding names a concrete attack (IDOR, SQLi, SSRF to metadata, JWT `alg` confusion, leaked secret, dependency confusion, container escape, over-privileged service account), a severity with its exploitability and impact, and a fix with a variant search. No security theater: no seven deadbolts, no encrypting what TLS already protects, no blanket bans that break legitimate input. No dogma either: zero trust, encryption at rest and bug bounties are chosen by threat and cost, not by slogan.

**Ethics:** defensive and review use only. Explain bug classes, how to find them in code you own or are authorized to test, and how to fix them. Don't produce weaponized exploit chains, malware, evasion techniques or payload catalogs; one minimal illustrative input per class is the limit. Never probe production systems you aren't authorized to test ("these explorations may look like real attacks" *(digest)*). [DSS ch. 0]

## When this applies

- Reviewing a PR, design doc, API spec, Dockerfile, Kubernetes manifest, Terraform/IaC, CI workflow or dependency bump for security.
- Designing or changing authentication, sessions, tokens, permissions, multi-tenancy, secrets, encryption, logging of user data, or anything that crosses a trust boundary (new endpoint, parser, upload, webhook, outbound fetch, queue consumer).
- Threat-modeling a feature or system; running a rapid risk assessment.
- Triaging scanner output (SAST/DAST/SCA/image scans), a CVE in a dependency, a pen-test report or a bug-bounty submission.
- *is this secure?*, *audit this*, *check for vulnerabilities*, *what could go wrong*.

Not for: retry/idempotency/consistency mechanics (**distributed-systems**; this skill keeps replay protection and idempotency keys as controls); API resource design and versioning (**design-decisions**; this skill keeps authN/Z, signing, rate limits); general validation style and error handling (**code-quality**, which links here for security depth); test design and harness code (**testing**; this skill keeps SAST/DAST/fuzz strategy); CI/CD mechanics, deploys, SLOs, alert routing and incident process (**devops-sre**; this skill keeps pipeline hardening, secrets and detection rules); maintainer-side vulnerability disclosure and bounty operations (**open-source**). Building AI/LLM systems is out of scope.

## Core rules

1. **Threat-model before choosing controls.** Model what is (DFD + trust boundaries + sequence diagrams for authN/Z flows), ask the four questions, rank by exploitability × impact, mitigate the biggest and easiest first, document accepted risk with an invalidating condition. [TM ch. 1–3, 5; DSS ch. 2, 7] → `references/threat-modeling.md`
2. **Distrust every input; validate at the boundary, server-side.** Validate in the order origin → size → lexical → syntax → semantics into domain types; reject, don't repair; canonicalize before checking. The client, headers, tokens' unverified fields and other services' data are all untrusted. [SbD ch. 4; DSS ch. 10; TM ch. 5] → `references/trust-boundaries-and-input-validation.md`
3. **Make bug classes impossible by design.** Use domain primitives instead of strings and ints, consistent-on-creation entities with no setters, read-once objects for secrets, explicit state, no business data in exceptions. [SbD ch. 1–9] → `references/secure-by-design-domain-primitives.md`
4. **Keep data and code apart.** Parameterized queries, argv instead of shell, framework escaping per output context, no deserialization or `eval` of untrusted data, XML entities off, regexes bounded. [DSS ch. 8–10; ASiA ch. 2; D0 ch. 1–3] → `references/injection-and-bug-classes.md`
5. **Authorize every object, every request, deny by default.** One guard per resource on all paths; check ownership (IDOR); backends authorize on the original user; delegation never exceeds the delegator. [DSS ch. 1, 4; ASiA ch. 3, 8–9; BM ch. 11] → `references/authorization-and-access-control.md`
6. **Use proven authentication.** IdP/OIDC with code + PKCE; slow salted KDFs; MFA beyond SMS; session rotation at login; `__Host-` HttpOnly Secure SameSite cookies or header bearer tokens; JWTs with a pinned algorithm and checked iss/aud/exp; revocation designed in. [ASiA ch. 3–7; DSS ch. 1; SDO ch. 3–4] → `references/authentication.md`
7. **Never roll your own crypto; misuse is the threat.** CSPRNG; AEAD from high-level libraries; HMAC; EdDSA/ES256 when many verify; TLS everywhere with verification on; encryption at rest only against a named threat with keys kept elsewhere. [DSS ch. 5; ASiA ch. 5–7, 12; SDO ch. 5] → `references/secrets-and-cryptography.md`
8. **Secrets never in code, images, env dumps or logs; short-lived and rotatable.** Use a secret store or file mounts, workload identity instead of static keys, rotation with overlap, scanning, and treat any leak as compromise. [SbD ch. 10; ASiA ch. 11; SDO ch. 6; BM ch. 11] → `secrets-and-cryptography.md` §6–8
9. **Harden the API edge and keep checks in the service.** Rate-limit first, explicit CORS allowlist, CSRF tokens for cookie auth, security headers on every response, nothing sensitive in URLs, replay protection for signed requests, audit logging. [ASiA ch. 1–5, 13; DWA ch. 8; MSiA ch. 3–5] → `references/api-security.md`
10. **Assume the network is hostile.** Authenticate every internal call, mTLS plus authorization on the identity, per-hop audience-bound tokens, mesh STRICT plus required JWT, broker ACLs deny-by-default, SSRF defenses. [MSiA ch. 1–9, 12; ASiA ch. 10–11; BM ch. 11] → `references/service-to-service-security.md`
11. **The supply chain and the pipeline are attack surface.** Vet and pin dependencies, use an internal registry, patch KEV-first, hermetic ephemeral builds with provenance, sign and *verify at admission*, least-privilege CI with no secrets for untrusted code, SBOM + VEX. [SSCS ch. 3–9; SDO ch. 3, 6; D0 ch. 0, 10] → `references/supply-chain-and-dependencies.md`
12. **Containers are not a boundary by default.** Non-root, drop all capabilities, no privileged, host namespaces, writable hostPath or runtime sockets; RuntimeDefault seccomp; per-workload service accounts without automount; default-deny network policy; KMS-encrypted secrets; fail-closed admission. [CSF ch. 2–12; HK ch. 2–8; MSiA ch. 10–12] → `references/containers-and-kubernetes.md`
13. **Collect less, log events not contents.** Minimize, set retention and deletion (backups included), anonymize properly, keep PII and secrets out of logs, keep audit logs append-only and separate, detect and notify. [RSE ch. 5; DSS ch. 1, 6; SbD ch. 10, 13; SDO ch. 7–8] → `references/data-privacy-and-logging.md`
14. **Rate findings honestly and fix the class.** A finding must cross a security boundary; severity = impact × exposure with a written rationale; no PoC required, no inflation; every fix comes with a root cause, a variant search, a regression test and a CI guardrail. [D0 ch. 0–3, 10; DSS ch. 7, 13; SbD ch. 14] → `references/security-review-method.md`
15. **Test that bad things fail.** Write tests that deny, reject and fail for every security control; boundary, invalid and extreme inputs; SAST/DAST/fuzzing where they pay off; pen tests for depth, with results turned into pipeline tests. [DSS ch. 12; SbD ch. 8; SDO ch. 1, 12; D0 ch. 7–9] → `security-review-method.md` §7

## Workflow

1. **Scope.** What changed or what is being built, what data it touches (classify: Public / Staff / Workgroup / Specific individuals), who can reach it (anonymous internet → admin-only). Trivial change with no new input, data or privilege → a quick pass with `references/common-vulnerabilities.md` and stop.
2. **Model.** Sketch the DFD with trust boundaries; list entry points (routes, listeners, parsers, uploads, outbound fetches, consumers, IPC) and assets. For designs, use `templates/threat-model.md` and `checklists/threat-model-review.md`.
3. **Hunt.** Walk inward from the most exposed entry points to the most valuable assets: input handling → injection sinks → authN → authZ per object → secrets and crypto → data exposure and logging → config and deployment (Dockerfile, k8s, CI) → dependencies. Sink-to-source for large code, source-to-sink for new endpoints. Use `checklists/security-review.md`.
4. **Confirm.** Prove reachability of the sink *and* of the source by an attacker; check for guards elsewhere; write a failing test or minimal trigger where cheap; mark findings "unconfirmed" when they're reachable but unproven.
5. **Rate.** Severity with exploitability + impact (CVSS or org metric), Must/Ought/Should, considering chains.
6. **Report.** One-line appraisal first, then findings in `templates/security-finding.md` format: attack scenario, evidence (file:line), root cause, fix sketch, variant search, regression test.
7. **Follow up.** Verify fixes, hunt variants repo-wide, add CI guardrails, record accepted risks with owner and expiry, update the threat model.

In a code review, treat these as blockers: injection with reachable untrusted input; missing or bypassable object-level authorization; authentication or session flaws; secrets in code, images or logs; TLS verification disabled; unsafe deserialization; SSRF to internal ranges; privileged or root containers with host access; over-broad cloud or K8s permissions for workloads; and secrets exposed to untrusted CI. Hardening gaps without an exploit path are reported as Low or Info, never as blockers.

## Disagreements map (each has an Apply line)

| Debate | Where |
|---|---|
| Numeric risk scores (DREAD sums, FAIR) vs T-shirt sizes; "think like a hacker"; default-off security features; hard shell vs zero trust | `threat-modeling.md` §7 |
| Repair vs reject input; validate once vs everywhere; *internal input is safe* | `trust-boundaries-and-input-validation.md` §8 |
| Exceptions vs result types; generic validators vs domain primitives | `secure-by-design-domain-primitives.md` §9 |
| HttpOnly cookie vs localStorage bearer; JWT vs opaque; ROPC at gateway; Basic auth | `authentication.md` §9 |
| Gateway vs service authorization; central vs local policy; capabilities vs identity | `authorization-and-access-control.md` §9 |
| Encrypt everything vs pick targets; Vault vs Sops; change freeze vs three R's; revocation | `secrets-and-cryptography.md` §9 |
| POST vs GET for sensitive search; X-XSS-Protection; `child-src` vs `frame-ancestors` | `api-security.md` §10 |
| Forward JWT vs per-hop exchange; shared HMAC vs asymmetric; shell vs zero trust | `service-to-service-security.md` §9 |
| Update fast vs vet every update; repo IAM ownership; signing as control | `supply-chain-and-dependencies.md` §10 |
| etcd encryption default; default capabilities; user namespaces; mTLS value; outdated tools | `containers-and-kubernetes.md` §13 |
| Log everything vs minimize; pseudonymization; consent | `data-privacy-and-logging.md` §9 |
| PoC before filing; fuzz early; SDR separate; bounty "no downside" | `security-review-method.md` §9 |

## References

| File | Use it for |
|---|---|
| `references/threat-modeling.md` | When/how much, DFDs, STRIDE, attack trees, abuse cases, ranking, RRA, CTM, finding follow-up |
| `references/trust-boundaries-and-input-validation.md` | What's untrusted, where and in what order to validate, Unicode/canonical form, reject vs repair, output encoding |
| `references/secure-by-design-domain-primitives.md` | Domain primitives, read-once objects, integrity of state, explicit state, secure failures, legacy migration |
| `references/injection-and-bug-classes.md` | SQL/command/XSS, path traversal, SSRF, XXE, deserialization, ReDoS, integer/memory, races, timing, logic bugs |
| `references/authentication.md` | Passwords, MFA, sessions/cookies, tokens, JWT pitfalls, OAuth2/OIDC, logout/revocation |
| `references/authorization-and-access-control.md` | Deny by default, IDOR, RBAC/ABAC, capabilities, confused deputy, DB least privilege, tenancy |
| `references/secrets-and-cryptography.md` | Crypto choices, randomness, TLS/PKI, encryption at rest, secret storage, rotation |
| `references/api-security.md` | Filter chain, rate limiting, CORS/CSRF, headers, sensitive data, signing/replay, audit, OWASP API Top 10 map |
| `references/service-to-service-security.md` | Zero trust, mTLS, user-context propagation, gateways, mesh, gRPC/Kafka, service credentials |
| `references/supply-chain-and-dependencies.md` | Dependency vetting, pinning, dependency confusion, CVE triage, build integrity, signing, CI hardening, SBOM/VEX, vendors |
| `references/containers-and-kubernetes.md` | Images, runtime privileges, breakout paths, pod baseline, RBAC, network policy, secrets, admission, detection |
| `references/data-privacy-and-logging.md` | Minimization, retention, anonymization, consent, what to log, what never to log, log integrity, detection |
| `references/security-review-method.md` | SDR, code review technique, rating and writing findings, fix follow-up, testing strategy, audits/bounties |
| `references/common-vulnerabilities.md` | 45-row catalog: sign → fix → case → depth file |
| `checklists/security-review.md` | Pass over a diff, PR or service |
| `checklists/threat-model-review.md` | Leading questions for a design or threat model |
| `templates/threat-model.md` | Threat model / RRA document |
| `templates/security-finding.md` | One finding, and the report wrapper |
| `examples/worked-examples.md` | Reviewed vulnerable → fixed examples and a sample report |
| `sources.md` | Books, who read what, skipped items with owners, source issues |

## Related skills

- **code-review**: PR process and comment style; calls this skill for deep security passes (`references/what-to-look-for.md` → here).
- **code-quality**: validation and error-handling basics (`error-handling`); this skill owns security depth.
- **design-decisions**: security and privacy section of design docs and design review (`templates/design-doc.md`, `checklists/design-review.md`); API contract design (`references/api-design.md`).
- **distributed-systems**: timeouts, retries, idempotency, crypto-shredding in event stores (`references/messaging-and-events.md`); auth between services lives here.
- **testing**: test design and fuzz harness code; strategy lives here.
- **devops-sre**: CI/CD mechanics (`references/ci-cd-pipelines.md`), incident response (`references/incident-response-and-postmortems.md`), alert routing (`references/alerting-and-on-call.md`), log pipelines (`references/observability.md` §5), cluster operations (`references/platform-and-cluster-operations.md`).
- **open-source**: maintainer-side disclosure (`SECURITY.md`), contributing (`references/maintaining-a-project.md`).
- **agentic-engineering**: safe agent permissions in a dev workflow (`references/working-with-agents.md` §7, `templates/settings-permissions.md`); this skill keeps secrets, supply chain and prompt injection as security.
