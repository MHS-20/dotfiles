# Threat model review: leading questions

For a design doc, RFC or an existing threat model. Ask these as questions (Socratic nudging, not "you forgot this") [TM ch. 5, p. 149]. Answering them all doesn't make the design secure; unanswered ones are findings or open questions.

## Model quality
- [ ] Does the diagram cover the whole system, including deployment, backups, admin paths, CI/CD and third parties? [TM ch. 5, p. 144]
- [ ] Are trust boundaries, protocols, flow directions and initiators marked? Data classification per store and flow (most restrictive wins)? [TM ch. 1, ch. 4]
- [ ] Is each authentication step and each authorization step shown (sequence diagram for login/token/authZ flows)? [TM ch. 1, pp. 16–19]
- [ ] Are crown jewels and the most critical functions identified? Assets sized (S/M/L/XL), including customers' data at least as high as the company's own? [DSS ch. 2]
- [ ] Does it model what *is*, not what should be? Question marks instead of guesses? [TM ch. 1, p. 32]
- [ ] Are dev-only or test endpoints, debug features and staging-only interfaces accounted for? [TM ch. 1, p. 6]
- [ ] Are assumptions explicit (scale, target value, legacy constraints, data sensitivity, future changes)? [DSS ch. 6]

## What can go wrong (subject list)
- **AuthN/AuthZ**: mutual authentication of clients and servers? Least privilege down to tables or columns? Decisions current at access time? All objects covered? [TM ch. 5, Table 5-1]
- **Trust boundaries**: what happens to data crossing each boundary, including semantic boundaries between bounded contexts? [SbD ch. 3, 11]
- **Abuse of features**: can legitimate operations be combined or repeated for harm (negative amounts, cancellation abuse, refund loops)? Abuser and survivor tests: can one user harm another, and can a victim stop it? [SbD ch. 2, 8; RSE ch. 4]
- **Auditing**: are security-relevant operations logged centrally without PII or secrets, tamper-evident? [TM ch. 5]
- **Crypto**: vetted algorithms, no in-house crypto, key lengths, crypto agility? [TM ch. 5]
- **Secrets**: inventory, storage, no hardcoded or env-var secrets in build/deploy, rotatable, scrubbed from memory? [TM ch. 5]
- **Injection**: all external input inspected, including data files and embedded interpreters? [TM ch. 5]
- **Encryption** in transit and at rest against external *and internal* attackers? [TM ch. 5]
- **Data**: retention, minimization, anonymization, deletion including backups? [TM ch. 5; DSS ch. 6]
- **Resilience**: SPOFs, isolating breached nodes, multitenant resource starvation? [TM ch. 5]
- **Hardening**: egress closed, privileges dropped, hardened images, absolute library paths, sandboxing? [TM ch. 5]
- **Cloud**: roles, MFA, key rotation, root account, per-service permissions, private back-channels? [TM ch. 5]
- **Environments**: production data masked in staging, review per commit, security features covered by tests? [TM ch. 5]
- **APIs**: CORS, auth mode, impersonation, injection, rate limits? [TM ch. 5]
- **Third parties**: patched direct and transitive dependencies, verified sources, signing, installers checked? Threat model of each embedded component? [TM ch. 5, p. 154]
- **Supply chain and pipeline**: who can change code, builds and deployments; is provenance verified? [SSCS ch. 5]
- **SSRF / internal reachability**: can any component be made to call internal services or metadata? [ASiA ch. 10]
- **Privacy (LINDDUN)**: linkability, identifiability, detectability, disclosure, unawareness, non-compliance? [TM ch. 3]
- **Safety and availability side effects of controls** (break-glass for critical flows)? [RSE ch. 4]

## Decisions
- [ ] Is each threat mitigated, removed, transferred or accepted, with an owner? [DSS ch. 2]
- [ ] Is each accepted risk written down with its reasoning and invalidating condition, signed by the owner? [DSS ch. 7; SDO ch. 11]
- [ ] Are findings in the org format (ID, attack scenario, severity, mitigation) and tracked as work items with SLOs? [TM ch. 5–6]
- [ ] Are mitigations called out in the design so implementers see them, with tests planned? [DSS ch. 6]
- [ ] Is a re-review trigger set (architecture change, new data type, yearly)? [SDO ch. 11]
- [ ] Is the model itself stored as sensitive? [TM ch. 6, p. 173]
