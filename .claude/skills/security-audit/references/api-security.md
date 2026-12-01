# API security

The controls an HTTP API needs around its business logic: the security filter chain, rate limiting, CORS, CSRF, security headers, error handling, sensitive data in URLs and responses, request signing and replay protection, SSRF-safe outbound calls, and audit logging. Authentication mechanics are in `authentication.md`, object-level authorization in `authorization-and-access-control.md`, injection in `injection-and-bug-classes.md`. API contract design and versioning are owned by **design-decisions** (`api-design.md`); retries and idempotency mechanics by **distributed-systems**.

Format: **Rule** → *Why* → [source]. Quotes are verbatim; *(digest)* marks quotes taken from a Notion digest of the book.

Contents: 1. Whole-API view · 2. Filter chain · 3. Rate limiting · 4. CORS and CSRF · 5. Headers and output · 6. Sensitive data in requests and responses · 7. Signing, replay, conditional requests · 8. Audit logging · 9. OWASP API Top 10 map · 10. Disagreements

## 1. Whole-API view

- **Review operations in combination.** Separate withdraw and deposit calls, each checking limits, can be combined to create money; "A better API would offer a transfer operation". "The security of an API needs to be considered as a whole, and not as individual operations" *(digest)*. [ASiA ch. 1 §Elements of API security]
- **Gateways help, but can't save a bad API.** "There are limits to what these components can do, and poor security practices in your APIs can undermine even the most sophisticated gateway. A poorly configured gateway can also introduce new risks" *(digest)*. TLS terminated at the proxy leaves proxy → backend in plaintext unless you re-encrypt it. [ASiA ch. 1 §A typical API deployment]
- **One entry point per API.** A service exposed both via a LoadBalancer *and* through the gateway bypasses the gateway's controls. Avoid wildcard gateway hosts (`hosts: "*"`). [MSiA ch. 12]
- **Security is a design concern for private and partner APIs too.** "An API should only expose and request what is really needed. Consumers should only be allowed to use what they really need." [DWA ch. 8, p. 212]
- **A step added later must be enforced, not optional.** Adding a mandatory OTP step to an existing flow silently breaks consumers, but adding a parallel "transfer money securely" goal "secures nothing" because the insecure one stays open. [DWA ch. 9, p. 226]

## 2. Filter chain

- **Order: rate limit → authenticate → audit → authorize → business logic.** "only rate-limiting and access control directly reject requests" *(digest)*. A failed authentication only marks the request, so "even failed requests are logged" *(digest)*. [ASiA ch. 3 §Addressing threats]
- **Five mechanisms**: encryption in transit (HTTPS only; reject plain HTTP, since clients send passwords on the first request), authentication, audit logging, access control, rate limiting. They can be outsourced to a gateway but must still be verified in the service for sensitive operations. [ASiA ch. 1 §Security mechanisms; ch. 3 §Enabling HTTPS]
- **Fail closed when the authorization server is unreachable.** Any non-200 from introspection means reject. Keep the authorization server internal. [MSiA ch. 3]
- **Coarse checks at the edge, fine-grained in the service.** [MSiA ch. 1; BM ch. 11]

## 3. Rate limiting

- **Rate-limit first, cheaply.** "The most important aspect of rate-limiting is that it should use fewer resources than would be used if the request were processed normally" *(digest)*. Authentication itself is expensive, so limit before it. Answer 429 with `Retry-After`. "It is better to reject some requests in this case, than to crash" *(digest)*. [ASiA ch. 1 §Rate-limiting; ch. 3 §Rate-limiting for availability]
- **Limit at the proxy and per server.** The per-server limit is defense in depth if the proxy is misconfigured. Per-server share = total / servers (1,000 rps over 10 servers ≈ 100 rps), set below measured capacity. Expensive operations consume more permits. [ASiA ch. 3]
- **Key quotas on identity after authentication** (a hashed token or client ID), with a global cap on top. Before login (login, token endpoints) only IP-based limits work, and `X-Forwarded-For` is spoofable unless set by your own proxy. Tier quotas by privilege and operation. [MSiA ch. 5; ASiA ch. 1]
- **Network-level DDoS is a different problem.** DNS/UDP amplification needs firewalls and DDoS providers; application-layer DoS needs rate limits. "Rate limiting and firewall" is the payment-system baseline. [ASiA ch. 3; DSS ch. 12 §Distributed Denial-of-Service; SDI2 ch. 11, p. 438]
- **Cap work per request too**: maximum page size, result size, body size, nesting depth. *Why:* unbounded queries and payloads are DoS (OWASP API4). [MSiA ch. 13; ASiA ch. 2 §The OWASP Top 10]
- **Domain DoS isn't caught by rate limits.** A competitor reserving every free-cancellation hotel room, or 5,000 fake rides, uses legitimate operations; set thresholds and alarms on business behavior. [SbD ch. 8, p. 215]

## 4. CORS and CSRF

- **CORS loosens the same-origin policy; it's not access control.** Echo `Access-Control-Allow-Origin` "only after an exact comparison with a list of trusted origins" *(digest)* and add `Vary: Origin`. Never reflect any Origin while `Allow-Credentials: true` is set, because that lets any site make authenticated reads. Run the CORS filter before authentication (preflights carry no credentials). After moving to Bearer tokens, drop `Allow-Credentials` and keep origins locked down. [ASiA ch. 5 §Allowing cross-domain requests with CORS; MSiA ch. 13]
- **Never change state on GET.** "GET is safe, POST changes state" makes CSRF defense "vastly easier" *(digest)*; an `<img src=".../invoice/delete/2">` deleted invoices. [DSS ch. 11 §The HTTP Protocol; SDO ch. 3 §3.2.2; ASiA ch. 4]
- **Cookie-authenticated APIs need explicit CSRF tokens.** Use a synchronizer token or a hash-based double submit (`token = SHA-256(session ID)` in a header, compared in constant time). Requiring JSON content types or `X-Requested-With` raises the bar but "has been bypassed", so it is "better to design explicit CSRF defenses" *(digest)*. [ASiA ch. 4 §Preventing Cross-Site Request Forgery attacks, §Hash-based double-submit cookies; DSS ch. 11 §Cross-Site Request Forgery]
- **SameSite is defense in depth.** "The protection against CSRF is as strong as the weakest sub-domain" *(digest)*; the client enforces it, so it's an "additional mitigation rather than the sole defense" *(digest)*. [ASiA ch. 4 §SameSite cookies; DSS ch. 11]
- **Bearer tokens in headers remove CSRF**, but then token storage is exposed to XSS (`authentication.md` §9). [ASiA ch. 5 §Tokens without cookies]
- **Protect logout and login against CSRF too.** [ASiA ch. 4 §Implementing logout]

## 5. Headers and output

- **Security headers on every response, errors included**, set in an after-everything filter:
  - `Content-Type` correct, with `charset=utf-8`. Never copy `Accept` into it.
  - `X-Content-Type-Options: nosniff`.
  - `Cache-Control: no-store` on sensitive responses.
  - `Content-Security-Policy: default-src 'none'; frame-ancestors 'none'; sandbox` for pure APIs.
  - `X-Frame-Options: DENY`.
  - HSTS.
  - `X-XSS-Protection: 0` (the old filters introduced vulnerabilities).

  "It's easy for a security header to be accidentally removed" *(digest)*, so test them. [ASiA ch. 2 §Preventing XSS, §Producing safe output; ch. 3 §Enabling HTTPS]
- **For HTML apps, CSP is the second layer, not a free pass.** Start with `default-src 'self'` and add `frame-ancestors` against clickjacking; `'unsafe-inline'` weakens it. On addons.mozilla.org, weekly XSS bounty reports stopped after CSP was added. Retrofit by running restrictive policies in a test environment and loosening issue by issue. [SDO ch. 3 §3.2.1; DSS ch. 11 §More Vulnerabilities and Mitigations]
- **HSTS rollout**: `max-age=31536000; includeSubDomains; preload` is effectively irreversible once cached, so start small on legacy sites. Test the header value at deploy. [SDO ch. 5 §5.4.3]
- **Don't leak the stack.** Blank the `Server` header, return generic messages, and never send exception class names or stack traces. "Stack traces ... are prime fodder" for attackers. [ASiA ch. 2 §Producing safe output; DSS ch. 2 §The Adversarial Perspective; SbD ch. 9, p. 224]
- **Error status semantics.** 401 means missing or invalid credentials, with `WWW-Authenticate`. 403 means authenticated but not allowed (with a `SCOPE` code for a missing scope). 404 hides existence. Never echo sensitive data in errors. [ASiA ch. 3 §HTTP 401 and 403; DWA ch. 8, pp. 209–210]
- **Only open redirects to allowlisted targets.** "don't allow redirects to arbitrary URLs" *(digest)*. Open redirects turn into phishing, OAuth code theft and SSRF hops. [DSS ch. 11; ASiA ch. 10 §Preventing SSRF attacks]
- **Enable only the HTTP methods you use** (405/501 otherwise; `TRACE` enables cross-site tracing). Test defaults, because "a later release of the framework might change the defaults". [SbD ch. 8, pp. 220–221]

## 6. Sensitive data in requests and responses

- **No secrets or PII in URLs.** Paths and query strings end up in proxy, load-balancer and server logs, in Referer headers and in browser history: "Never put sensitive data in paths or query parameters". Use `POST /accounts/search` with a body. POST for sensitive arguments "even over TLS". [DWA ch. 8, pp. 211–212; DSS ch. 11 §The HTTP Protocol; TM ch. 5, p. 156; MSiA ch. 2]
- **Minimize response data (excessive data exposure).** Remove fields, then replace them (truncated card number, opaque ID, a derived `vip` flag), then fuzz them, and encrypt only as a last resort. Removing one field can make others non-sensitive. Hiding a field in the UI isn't protection. [DWA ch. 8, pp. 203–206; MSiA ch. 13; DSS ch. 4 §Least Information]
- **Mass assignment.** Use separate input DTOs per operation; never bind bodies onto entities. [MSiA ch. 13; SbD ch. 13, p. 327]
- **Card data: shrink PCI scope.** A PSP-hosted payment page or iframe captures the card number, so you store tokens only: "Most companies prefer not to store credit card information internally because if they do, they have to deal with complex regulations such as Payment Card Industry Data Security Standard (PCI DSS)". [SDI2 ch. 11, pp. 418, 438]
- **Pre-signed upload/download URLs** must be short-lived and scoped to one object and method. [SDI1 ch. 14, pp. 237–238]

## 7. Signing, replay, conditional requests

- **Choose authentication by requirement.** Origin and integrity: HMAC or a short-lived token over TLS. Non-repudiation (signed requests executed later, health or financial records, audit disputes): asymmetric signatures, keypair generated by the client, signing a canonical fingerprint of `(request-target)`, host, date and body digest. [ADP ch. 30, pp. 416–429]
- **A valid MAC isn't a fresh request.** "it is dangerous to make access control decisions based solely on the Message Authentication Code" *(digest)*. Freshness options, weakest to strongest: timestamp window (replayable until expiry), nonce + timestamp (remember nonces until expiry), challenge-response. Include the nonce or timestamp *inside* the MAC. The widget order replayed: "The problem isn't that the cryptography is weak, it's that it wasn't used properly" *(digest)*. [ASiA ch. 13 §End-to-end authentication; DSS ch. 5 §Replay Attacks; TM ch. 5, p. 157]
- **Idempotency keys are a security control too**: they stop a replayed or duplicated payment from charging twice. Use a UUID per payment order (SDI2's "nonce"). Mechanics are owned by **distributed-systems**. [SDI2 ch. 11, p. 422]
- **Idempotent ≠ replay-safe.** A replayed PUT can overwrite a newer version. Use `ETag` + `If-Match` (412 on mismatch); include a counter in hash-based ETags so they don't revert; use `If-None-Match: *` for creation. [ASiA ch. 13 §Avoiding replay in REST APIs]
- **Webhooks**: authenticate the sender (signature or callback verification) before acting. The deployer verified Docker Hub's notification by calling back, which stops forged deploy triggers. [SDO ch. 4 §4.1.2]

## 8. Audit logging

- **Audit after authentication, before authorization**, so attempts are recorded. Log at request start *and* end with a correlation ID, so requests that crash are still visible. Use durable storage, restrict access to auditors (separation of duties from admins), and don't put foreign keys on the audit table. A `GET /logs` debug endpoint must not exist in production. [ASiA ch. 3 §Audit logging for accountability]
- **Questions a log answers**: who (user and client), when, what, which resource, success or why not, what else happened around then. Audit logs contain PII, so they are confidential. More in `data-privacy-and-logging.md`. [ASiA ch. 1 §Audit logging]

## 9. OWASP API Top 10 (2019) → where it's covered

| Risk | Covered in |
|---|---|
| API1 Broken Object Level Authorization | `authorization-and-access-control.md` §2 |
| API2 Broken User Authentication | `authentication.md` |
| API3 Excessive Data Exposure | §6 above |
| API4 Lack of Resources & Rate Limiting | §3 above |
| API5 Broken Function Level Authorization | `authorization-and-access-control.md` §2, §5 |
| API6 Mass Assignment | §6 above; `secure-by-design-domain-primitives.md` §2 |
| API7 Security Misconfiguration | §5 above; `security-review-method.md` (config hot spots) |
| API8 Injection | `injection-and-bug-classes.md` |
| API9 Improper Assets Management (old versions, shadow APIs) | `security-review-method.md`; `threat-modeling.md` §2 (dev endpoints left open) |
| API10 Insufficient Logging & Monitoring | §8; `data-privacy-and-logging.md` |

"avoiding the Top 10 will not by itself make your application secure. There is no simple checklist" *(digest)*. The 2023 edition renames and regroups these (e.g. SSRF and unsafe consumption of APIs become separate items); map the same way. [ASiA ch. 2 §The OWASP Top 10; MSiA ch. 13]

## 10. Disagreements

| Debate | Positions | Apply |
|---|---|---|
| Sensitive search via `POST` vs `GET` | DWA ch. 8: POST to keep data out of URLs. DWA ch. 3/10 and ADP: GET for searches, which keeps cacheability. | Use GET only for non-sensitive filters. Search by PII, account or health data goes in a POST body (or an opaque search ID). |
| Gateway does security vs service does security | MP ch. 11: authenticate once at the gateway. BM/MSiA: the gateway gives a false sense of security. | Gateway: TLS, authentication, coarse scope checks, rate limits. Service: verify the forwarded token's signature and audience, plus fine-grained authorization. |
| `X-XSS-Protection` | SDO ch. 3 treats it as a failing scan item. ASiA ch. 2: set it to `0`, because the filters introduced vulnerabilities. | Set `0` or omit it. Rely on CSP and output encoding. |
| Clickjacking directive | SDO ch. 3 recommends CSP `child-src 'self'`, which only governs what the page itself embeds. ASiA uses `frame-ancestors`. | Use `frame-ancestors 'none'`/`'self'` plus `X-Frame-Options`. |
