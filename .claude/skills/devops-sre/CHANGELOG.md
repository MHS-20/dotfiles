# Changelog

## 2026-12-26: after evals round 2
- Evals round 2: rule added to open only the needed files and sections; proposed edits applied (TechBooks/_evals/devops-sre/REPORT-R2.md).

## 2026-12-26: evals round 1
- Edits proposed in evals round 1 applied (list and reasons in TechBooks/_evals/devops-sre/REPORT.md).

## 2026-12-03: initial build (steps 3 + 3b of SKILLS_PLAN)

- Built from 5 primaries (SRE, SRW, Accelerate, Fundamentals of DevOps and Software Delivery, DevOps Handbook 2nd ed.), 3 added books (Continuous Deployment, GitOps and Kubernetes, Kubernetes Best Practices), Logging in Action, and devops-sre chapters of 15 other books (see `sources.md`).
- SKILL.md with 15 core rules, workflow, review blockers, disagreements map, references table and related skills; description 1,005 characters.
- 13 references: slos-and-error-budgets, alerting-and-on-call, incident-response-and-postmortems, toil-and-automation, capacity-and-load-testing (includes chaos/DiRT), backups-and-disaster-recovery, ci-cd-pipelines, deployment-strategies-and-release-safety, infrastructure-as-code-and-gitops, observability, delivery-metrics-and-culture, platform-and-cluster-operations, common-mistakes.
- Checklists: production-readiness (with §Data), release-change-review, alert-review, postmortem-review. Templates: slo-document, error-budget-policy, runbook, incident-doc, postmortem, ops-review. Examples: worked-examples (burn-rate math, budget prioritization, canary sizing, staged rollout, zero-downtime column rename, capacity math, pager overload, postmortem, platform choice).
- Changes from the planned structure: added `backups-and-disaster-recovery.md`; chaos engineering lives in `capacity-and-load-testing.md` §7; release safety merged into `deployment-strategies-and-release-safety.md`; GitOps merged into `infrastructure-as-code-and-gitops.md`; on-call merged into `alerting-and-on-call.md`; extra templates (error-budget-policy, incident-doc, ops-review) and checklists (alert-review, postmortem-review).
- Quote audit: every quoted fragment in the skill checked by script against all source PDF dumps and extracts; own phrases moved to italics; two remaining flags are quote-pairing artifacts confirmed by hand.
- No evals run (per user instruction).
