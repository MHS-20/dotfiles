# Threat model review: leading questions

For a design doc, RFC or an existing threat model. Ask these as questions (Socratic nudging, not "you forgot this"). Answering them all doesn't make the design secure; unanswered ones are findings or open questions.

## Model quality
- [ ] Does the diagram cover the whole system, including deployment, backups, admin paths, CI/CD and third parties?
- [ ] Are trust boundaries, protocols, flow directions and initiators marked? Data classification per store and flow (most restrictive wins)?
- [ ] Is each authentication step and each authorization step shown (sequence diagram for login/token/authZ flows)?
- [ ] Are crown jewels and the most critical functions identified? Assets sized (S/M/L/XL), including customers' data at least as high as the company's own?
- [ ] Does it model what *is*, not what should be? Question marks instead of guesses?
- [ ] Are dev-only or test endpoints, debug features and staging-only interfaces accounted for?
- [ ] Are assumptions explicit (scale, target value, legacy constraints, data sensitivity, future changes)?

## What can go wrong (subject list)
- **AuthN/AuthZ**: mutual authentication of clients and servers? Least privilege down to tables or columns? Decisions current at access time? All objects covered?
- **Trust boundaries**: what happens to data crossing each boundary, including semantic boundaries between bounded contexts?
- **Abuse of features**: can legitimate operations be combined or repeated for harm (negative amounts, cancellation abuse, refund loops)? Abuser and survivor tests: can one user harm another, and can a victim stop it?
- **Auditing**: are security-relevant operations logged centrally without PII or secrets, tamper-evident?
- **Crypto**: vetted algorithms, no in-house crypto, key lengths, crypto agility?
- **Secrets**: inventory, storage, no hardcoded or env-var secrets in build/deploy, rotatable, scrubbed from memory?
- **Injection**: all external input inspected, including data files and embedded interpreters?
- **Encryption** in transit and at rest against external *and internal* attackers?
- **Data**: retention, minimization, anonymization, deletion including backups?
- **Resilience**: SPOFs, isolating breached nodes, multitenant resource starvation?
- **Hardening**: egress closed, privileges dropped, hardened images, absolute library paths, sandboxing?
- **Cloud**: roles, MFA, key rotation, root account, per-service permissions, private back-channels?
- **Environments**: production data masked in staging, review per commit, security features covered by tests?
- **APIs**: CORS, auth mode, impersonation, injection, rate limits?
- **Third parties**: patched direct and transitive dependencies, verified sources, signing, installers checked? Threat model of each embedded component?
- **Supply chain and pipeline**: who can change code, builds and deployments; is provenance verified?
- **SSRF / internal reachability**: can any component be made to call internal services or metadata?
- **Privacy (LINDDUN)**: linkability, identifiability, detectability, disclosure, unawareness, non-compliance?
- **Safety and availability side effects of controls** (break-glass for critical flows)?

## Decisions
- [ ] Is each threat mitigated, removed, transferred or accepted, with an owner?
- [ ] Is each accepted risk written down with its reasoning and invalidating condition, signed by the owner?
- [ ] Are findings in the org format (ID, attack scenario, severity, mitigation) and tracked as work items with SLOs?
- [ ] Are mitigations called out in the design so implementers see them, with tests planned?
- [ ] Is a re-review trigger set (architecture change, new data type, yearly)?
- [ ] Is the model itself stored as sensitive?
