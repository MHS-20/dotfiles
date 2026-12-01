# Changelog

## 2026-12-02: initial build (steps 3 + 3b of SKILLS_PLAN)

- Built from 11 security books plus owned-by material from 17 other books (see `sources.md`). CEH Study Guide dropped.
- SKILL.md with 15 core rules, workflow, blockers, disagreements map, references table and related skills.
- 14 references: threat-modeling, trust-boundaries-and-input-validation, secure-by-design-domain-primitives, injection-and-bug-classes, authentication, authorization-and-access-control, secrets-and-cryptography, api-security, service-to-service-security, supply-chain-and-dependencies, containers-and-kubernetes, data-privacy-and-logging, security-review-method, common-vulnerabilities (45-row catalog).
- Checklists: security-review, threat-model-review. Templates: threat-model, security-finding (+ report wrapper). Examples: worked-examples (IDOR, SSRF, JWT, Dockerfile/pod, CI workflow, report header).
- Split matches the planned draft. Two additions: `common-vulnerabilities.md` became a catalog that points to depth files rather than repeating them, and `security-review-method.md` holds the SAST/DAST/fuzzing/pen-test strategy.
- No evals run (per user instruction).
