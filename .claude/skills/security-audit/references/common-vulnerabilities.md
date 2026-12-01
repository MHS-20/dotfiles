# Common vulnerabilities: catalog

One line per failure: the sign to look for, the fix, a real case, and where the depth lives. Use it as a fast pass over a diff or design; open the linked file before writing a finding.

| # | Vulnerability | Sign in code / design | Fix | Case / source | Depth |
|---|---|---|---|---|---|
| 1 | IDOR / BOLA | `GET /orders/{id}` checks login, not ownership | Object-level policy check in the owning service; 404 to hide existence | Order IDs guessed via a web shop [BM ch. 11]; "change the user ID" [DWA ch. 8] | `authorization-and-access-control.md` §2 |
| 2 | Broken function-level authZ | Admin route hidden in UI only | Authorize per operation; deny by default | "security by obscurity" [MSiA ch. 13] | authorization §1–2 |
| 3 | Mass assignment | Request body bound to entity; `setPaid(bool)` | Per-operation DTOs; domain operations | [SbD ch. 6, 13; MSiA ch. 13] | `secure-by-design-domain-primitives.md` §2 |
| 4 | Privilege escalation via delegation | Granter chooses grantee's permissions | Granted ⊆ granter's | `addMember` → `rwd` [ASiA ch. 3] | authorization §5 |
| 5 | Confused deputy | Backend acts with service rights for user requests; ambient cookies | Propagate signed user context; authorize on original user | K8s 2018 API-server CVE [ASiA ch. 11] | authorization §5, `service-to-service-security.md` §3 |
| 6 | SQL / NoSQL / LDAP injection | String-built queries | Parameterized queries; least-privilege DB user | `'); DROP TABLE` [ASiA ch. 2] | `injection-and-bug-classes.md` §2 |
| 7 | OS command injection | Input in `system`/`popen`/`execSync` string | argv APIs, no shell; allowlist | Express ping, router `popen` [D0 ch. 3, 5] | injection §3 |
| 8 | XSS (stored/reflected/DOM) | Input rendered without context escaping; JSON echoed as HTML | Framework escaping; correct Content-Type; CSP second layer | Invoice description [SDO ch. 3]; dotless-ı bypass [DSS ch. 10] | injection §4, `api-security.md` §5 |
| 9 | CSRF | Cookie auth + state-changing request without token; state change on GET | Synchronizer / hash double-submit token; SameSite as extra | `<img>` deletes invoice [SDO ch. 3] | api-security §4 |
| 10 | Path traversal / Zip Slip | `join(base, userPath)`; archive extract | realpath + `commonpath` confinement; ID-mapped files | `./../../etc/passwd` [DSS ch. 10] | injection §5 |
| 11 | SSRF | Server fetches user URL; `jku` header | Allowlist; resolve and block private IPs; re-validate redirects; authenticate internal services | Capital One metadata [ASiA ch. 10] | injection §6 |
| 12 | Open redirect | `?next=` redirects anywhere | Allowlisted targets | OAuth code theft, SSRF hop [ASiA ch. 7, 10] | api-security §5 |
| 13 | XXE / Billion Laughs | DTD processing enabled | Disable DTD/external entities; pipeline test | <1 KB → GBs [SbD ch. 1] | injection §7 |
| 14 | Insecure deserialization | `pickle`, Java `Serializable`, `yaml.load` on input | Data-only formats; class allowlist; MAC | Jackson RCE [ASiA ch. 2]; DDIA ch. 4 | injection §7 |
| 15 | ReDoS | Backtracking regex on unbounded input | Length cap first; single-path regex or RE2 | `(D+)+$` [DSS ch. 10] | injection §8 |
| 16 | Integer / allocation overflow | `count * size`; narrowing casts | Check before multiply; widen; checked helpers | Expat CVE-2021-46143 [D0 ch. 3]; overtime pay [DSS ch. 9] | injection §9 |
| 17 | Buffer overflow / trusted length | Copy size from wire/file | Check against input left and dest capacity | Heartbleed [DSS ch. 9]; dhcp6relay [D0 ch. 1] | injection §9 |
| 18 | Floats for money | `double price` | Decimal/int cents + currency type + caps | 1e30 payment fraud [DSS ch. 9]; tolar→euro [SbD ch. 12] | domain primitives §2 |
| 19 | TOCTOU / races | mktemp; create-then-chmod; check-then-act on balance | Atomic create with mode; transactions | Paramiko key race [D0 ch. 2]; ATM −$25 [SbD ch. 7] | injection §10 |
| 20 | Timing leak | Early-exit secret compare; branchy lookup | Constant-time compare; single code path | Token in 640 guesses [ASiA ch. 4]; 3 s vs 5 s [DSS ch. 8] | injection §11 |
| 21 | Session fixation | Session ID not rotated at login; IDs in URL | New session after authN; cookie-only | [ASiA ch. 4; TM ch. 5] | `authentication.md` §4 |
| 22 | JWT alg / key confusion | Library chooses alg from header; trusts `jwk`/`jku`; no `aud` | Pin algorithm; keys by `kid` from own JWKS; check iss/aud/exp | `alg:none` [ASiA ch. 6] | authentication §6 |
| 23 | Weak password storage | Fast hash, no/shared salt | Argon2/scrypt/bcrypt/PBKDF2, per-user salt | [ASiA ch. 3; SDO ch. 3] | authentication §2 |
| 24 | Predictable tokens / IDs | Sequence-based session or reset tokens | CSPRNG ≥128 bits | Next user's session [ASiA ch. 5] | authentication §5 |
| 25 | Secrets in code/images/env/logs | Literal keys; `ENV PASSWORD`; deleted-layer secrets | Secret store; file mounts; scanning; rotate on leak | Toyota, Samsung leaks [SSCS ch. 7] | `secrets-and-cryptography.md` §6 |
| 26 | Crypto misuse | ECB; CTR without MAC; GCM nonce reuse; homegrown MAC | AEAD via libsodium/Tink; HMAC; unique nonces | `user=brian`→`admin` bit flip [ASiA ch. 6] | secrets §3 |
| 27 | TLS validation disabled | `-k`, `verify=False`, custom TrustManager, no hostname check | Pin private CA; never skip verify | Samples with hostname checks off [MSiA ch. 6, 9] | secrets §4 |
| 28 | Sensitive data in URLs | Tokens/PII in query or path | Headers / POST body | [DWA ch. 8; MSiA ch. 2] | api-security §6 |
| 29 | Excessive data exposure | Whole entity serialized | Field allowlist; minimization | 3Fun location leak [MSiA ch. 13] | api-security §6 |
| 30 | Missing rate limits / unbounded results | No 429; no page cap | Rate limit first; caps | Token endpoint DoS [MSiA ch. 5] | api-security §3 |
| 31 | Verbose errors / stack traces | Exception text to client | Generic errors + correlation ID | `SQLException` stack [SbD ch. 9] | api-security §5 |
| 32 | Log injection / PII in logs | Unchecked input or `toString` in logs | Sanitize, explicit fields, separate audit stream | Twitter plaintext passwords [DSS ch. 1] | `data-privacy-and-logging.md` §6 |
| 33 | Business-logic abuse | Negative quantities; client-set prices; abusable free cancellation | Domain primitives; server-side recompute; behavior alarms | −1 Hamlet [SbD ch. 2]; hotel DoS [SbD ch. 8] | domain primitives §1, injection §12 |
| 34 | Vulnerable / malicious dependency | Old versions; typosquats; unpinned scripts | Pin + hash; KEV-first patching; internal registry | Equifax Struts [BM ch. 11]; Codecov [SSCS ch. 5] | `supply-chain-and-dependencies.md` |
| 35 | Dependency confusion | Internal names resolvable on public registry | Scoped names; no public fallback | PyTorch `torchtriton` [SSCS ch. 5] | supply-chain §3 |
| 36 | CI/CD compromise | Over-scoped tokens; secrets to fork PRs; docker.sock in CI | Least-privilege integrations; OIDC creds; no secrets to untrusted code | CircleCI [SSCS ch. 7]; HtOS | supply-chain §7 |
| 37 | Privileged / root containers | `privileged`, root user, hostPath `/`, host namespaces | Restricted PSS; drop caps; non-root | Node takeover via hostPath [HK ch. 6] | `containers-and-kubernetes.md` §3–5 |
| 38 | Over-broad K8s RBAC | `cluster-admin` for workloads; secrets list; wildcard verbs | Namespaced least-privilege Roles; no automount | Book sample binds cluster-admin [MSiA ch. 11] | containers §6 |
| 39 | Flat cluster network | No NetworkPolicy; metadata reachable | Default-deny + enforcing CNI; block IMDS | [HK ch. 5; CSF ch. 10] | containers §7 |
| 40 | Unencrypted / unauthenticated internal traffic | Plain HTTP between services; PERMISSIVE mTLS; Kafka 9092 | TLS everywhere; STRICT; mTLS + ACLs | DB password sniffed [ASiA ch. 10] | service-to-service §2, §5–6 |
| 41 | Debug / test endpoints in production | `/logs`, consoles, staging APIs left on | Remove; toggle tests | Caribbean breach debug console [SDO ch. 10]; TM ch. 1 | api-security §8, threat-modeling §2 |
| 42 | Default / shared credentials | Default passwords; shared admin or SSH keys | Unique per person; MFA; no defaults | [DSS ch. 4; SDO ch. 4] | authentication §3 |
| 43 | Charset / normalization mismatch | Validation and storage use different encodings | Same charset end to end; canonicalize first | utf8 truncation takeover [SDO ch. 12] | trust boundaries §4 |
| 44 | Missing audit trail / non-repudiation | No log of who did what; shared accounts | Audit after authN; append-only, signed | [DSS ch. 1; ASiA ch. 3] | data-privacy §5, §7 |
| 45 | Over-collection / no retention | *collect just in case*; no deletion | Minimize; retention policy; crypto-shred | Intranet search leak [RSE ch. 5] | data-privacy §2 |
