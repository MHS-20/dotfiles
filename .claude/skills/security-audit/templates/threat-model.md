# Threat model: <system / feature>

> Classification: **sensitive** (a threat model is "practical blueprints about how to attack the system") [TM ch. 6, p. 173]. Store it access-controlled and versioned.

| | |
|---|---|
| Owner (accountable, accepts risk) | |
| Participants | dev, ops, QA, product, security, (privacy) |
| Date / version | |
| Re-review trigger | architecture change · new data type · new external dependency · yearly |

## 1. What are we working on?
- **Elevator pitch** (2–3 sentences):
- **Scope**: in / out (and why). Backups, admin paths, CI/CD and third parties are in by default. [DSS ch. 6]
- **Assumptions** (scale, target value, legacy constraints, expected security level, future changes): [DSS ch. 6]
- **Diagram**: DFD with trust boundaries, protocols, initiators; sequence diagrams for authN/authZ flows. Link or embed. [TM ch. 1]

### Data dictionary [SDO ch. 11]
| Data | Classification (Public / Staff / Workgroup / Specific individuals) | Where stored | Retention / deletion | Notes (PII, secrets, regulated) |
|---|---|---|---|---|

### Entry points and assets
| Entry point (route, listener, parser, upload, consumer, fetch) | Who can reach it | Auth | Notes |
|---|---|---|---|

| Asset | Size (S/M/L/XL) | Why |
|---|---|---|

## 2. What can go wrong?
Walk STRIDE per element and boundary, the subject list (`checklists/threat-model-review.md`), abuse cases and abuser/survivor tests. Brainstorm first, judge later.

| ID | Attack scenario (fully descriptive) | STRIDE / LINDDUN | Element / boundary | Exploitability | Impact (C/I/A, privacy, safety) | Severity |
|---|---|---|---|---|---|---|
| TM-1 | | | | | | |

## 3. What are we going to do about it?
| ID | Decision (mitigate / remove / transfer / accept) | Mitigation and where it lives | Test that proves it | Owner | Due (per severity SLO) |
|---|---|---|---|---|---|

### Accepted risks
| ID | Risk | Reasoning | Invalidating condition | Accepted by | Expires |
|---|---|---|---|---|---|

## 4. Rapid risk assessment (optional, per service) [SDO ch. 11]
| | Reputation | Productivity | Finances | Likelihood (one per row) | Risk |
|---|---|---|---|---|---|
| Confidentiality | | | | | |
| Integrity | | | | | |
| Availability | | | | | |

Impact levels: LOW / MEDIUM / HIGH / MAXIMUM on company-specific scales.

## 5. Did we do a good job?
- Findings tracked in the issue tracker (link), labelled `security-tm`.
- Pen-test, bounty and incident findings fed back (date of last update):
- What we learned / what to change in the next session:
