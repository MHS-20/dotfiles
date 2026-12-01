# Security review checklist (diff, PR or service)

Use after reading the change and sketching its entry points. These are leading questions, not a pass/fail list: answering them all isn't proof of security [TM ch. 5, pp. 148–149]. Skip sections the change can't touch. Each item links to the reference with the depth.

## 0. Scope
- [ ] What new or changed entry points? (routes, handlers, listeners, parsers, uploads, webhooks, consumers, CLI flags, outbound fetches, IPC) → `threat-modeling.md` §2
- [ ] What data does it read or write, and how is it classified? Who can reach it (anonymous → admin-only)?
- [ ] Does it change authN, authZ, crypto, secrets, logging of user data, dependencies, Dockerfile/k8s/CI? If none of these and no new input → quick pass with `common-vulnerabilities.md`.

## 1. Input and injection
- [ ] Every untrusted input validated server-side at the boundary (size → lexical → syntax → semantics), into typed values? → `trust-boundaries-and-input-validation.md` §2–3
- [ ] Allowlists, not blocklists; canonicalize before checking; same charset end to end?
- [ ] SQL/NoSQL/LDAP parameterized; identifiers from an allowlist? → `injection-and-bug-classes.md` §2
- [ ] No shell strings with input (argv APIs)? No `eval`, `pickle`, `yaml.load`, Java deserialization of untrusted data? → §3, §7
- [ ] Output escaped by the framework for its context; no raw-HTML escape hatches; correct Content-Type on every response including errors? → §4
- [ ] File paths confined (realpath + commonpath); archive extraction confined; uploads size- and type-checked? → §5
- [ ] Outbound URLs: allowlist or private-IP block on *all* resolved addresses, redirects re-validated, no `file://`? → §6
- [ ] XML: DTD/external entities off? Regexes bounded and length-capped first? → §7–8
- [ ] Arithmetic on sizes, counts or money: overflow checks, exact types, caps? Length fields checked against input and destination? → §9
- [ ] Check-then-act on files or balances done atomically? Secrets compared in constant time? → §10–11

## 2. Authentication and sessions
- [ ] Uses the IdP/OIDC (code + PKCE, `state`, exact redirect URIs) rather than custom password handling? → `authentication.md` §7
- [ ] Passwords hashed with Argon2/scrypt/bcrypt/PBKDF2 and a per-user salt; never logged? → §2
- [ ] Session ID rotated at login, invalidated at logout server-side; cookies `Secure; HttpOnly; SameSite`, `__Host-`, no `Domain`? → §4
- [ ] Tokens from a CSPRNG (≥ 128 bits), hashed at rest, in headers not URLs? → §5
- [ ] JWT: algorithm pinned, key by `kid` from our own JWKS, `iss`/`aud`/`exp` checked, revocation story? → §6
- [ ] Brute-force protection and MFA on sensitive/admin paths; no "user exists" leaks by message or timing? → §1, §3

## 3. Authorization
- [ ] Object-level ownership check on every request touching an ID (IDOR/BOLA)? 404 to hide existence? → `authorization-and-access-control.md` §2
- [ ] Deny by default; one enforcement point used by every path (UI, API, batch, export, admin)? → §1
- [ ] Function-level checks per operation; no mass assignment (DTO per operation, no setters for state)? → §2
- [ ] Delegation/sharing can't grant more than the granter has? → §5
- [ ] Backends authorize on the original user (signed context), not just the calling service? → §5, `service-to-service-security.md` §3
- [ ] DB/cloud/K8s identities least-privilege for what this code does? → §6

## 4. Secrets and crypto
- [ ] No secrets in code, config files in VCS, images, env dumps, logs, error messages or client bundles? → `secrets-and-cryptography.md` §6
- [ ] Secrets from a store or file mounts; workload identity instead of static keys; rotation path exists? → §7–8
- [ ] Standard high-level crypto (AEAD, HMAC, EdDSA/ES256), no ECB, unique nonces, no homegrown schemes? → §1–3
- [ ] TLS verification and hostname checks on; no `verify=False` / `-k` / custom trust-all? → §4

## 5. API edge
- [ ] Rate limits / quotas / page and body size caps? → `api-security.md` §3
- [ ] CORS: explicit origin allowlist, no reflect-any with credentials? CSRF token for cookie-authenticated state changes; no state change on GET? → §4
- [ ] Security headers present on errors too; no stack traces or version banners? → §5
- [ ] No sensitive data in URLs; responses expose only needed fields? → §6
- [ ] Signed requests and webhooks verified, with replay protection (nonce/timestamp inside the MAC, ETag/If-Match)? → §7
- [ ] Audit log of who did what, after authN, before authZ? → §8

## 6. Service-to-service
- [ ] Internal calls authenticated (mTLS with identity authorization, or audience-bound short-lived tokens)? → `service-to-service-security.md` §2–3
- [ ] Mesh STRICT, JWT required (RequestAuthentication + AuthorizationPolicy)? Broker ACLs deny by default, no plaintext listener? → §5–6

## 7. Data and logging
- [ ] Collects only what the purpose needs; retention and deletion (including backups) defined? → `data-privacy-and-logging.md` §2
- [ ] Logs carry events and IDs, not passwords, tokens, PII or raw input; CR/LF stripped; explicit fields, not `toString`? → §6
- [ ] Sensitive audit data in a separate, access-controlled, append-only stream? → §7

## 8. Dependencies and pipeline
- [ ] New dependency vetted (maintainers, activity, Scorecard), pinned with a lockfile/hash, from the internal registry? → `supply-chain-and-dependencies.md` §2–3
- [ ] Known CVEs triaged KEV-first; advisory preconditions checked against our usage? → §4
- [ ] CI: least-privilege tokens, no secrets to fork PRs/untrusted code, no unpinned `curl | bash`, no `docker.sock`? → §7
- [ ] Artifacts signed and verified at deploy; SBOM generated? → §6, §8

## 9. Containers and Kubernetes
- [ ] Non-root `USER`, minimal base, no secrets in layers, pinned by digest? → `containers-and-kubernetes.md` §2
- [ ] `allowPrivilegeEscalation: false`, capabilities `drop: [ALL]`, RuntimeDefault seccomp, read-only root FS, resource limits? → §3, §5
- [ ] No `privileged`, host namespaces, writable hostPath, runtime sockets? → §4
- [ ] Own service account, `automountServiceAccountToken: false` unless needed, no wildcard or `cluster-admin` RBAC? → §6
- [ ] NetworkPolicy default-deny with explicit allows; metadata endpoint blocked? → §7

## 10. Tests and follow-up
- [ ] Tests that deny, reject and fail for each control touched (authZ per role, invalid/boundary/extreme input, bad tokens)? → `security-review-method.md` §7
- [ ] For a security fix: root cause, variant search across the repo, regression test, CI guardrail? → §6
- [ ] Findings written with scenario, severity rationale, evidence, fix? → `templates/security-finding.md`

[Adapted from SbD ch. 14 p. 345 review checklist; TM ch. 5 pp. 146–160 subject list and Secure Developer Checklist; CSF ch. 14; HK ch. 2 Table 2-2]
