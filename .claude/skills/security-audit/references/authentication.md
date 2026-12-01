# Authentication

Proving who (or what) is calling: passwords and their storage, MFA, sessions and cookies, tokens (opaque, HMAC-tagged, JWT), OAuth2/OIDC flows, logout and revocation. Service identities (mTLS, client assertions, service accounts) are in `service-to-service-security.md`. Key handling and crypto choices are in `secrets-and-cryptography.md`. CSRF, CORS and rate limiting are in `api-security.md`.

Format: **Rule** → *Why* → [source]. Quotes are verbatim; *(digest)* marks quotes taken from a Notion digest of the book.

Contents: 1. Principles · 2. Passwords · 3. MFA and brute force · 4. Sessions and cookies · 5. Tokens · 6. JWT pitfalls · 7. OAuth2 and OIDC · 8. Logout, revocation, expiry · 9. Disagreements

## 1. Principles

- **Separate authentication from authorization, and audit both.** "Secure designs should always explicitly separate authentication from authorization, because combining them leads to confusion, and audit trails are clearer" *(digest)*. A bearer note saying "let the bearer into the vault" is authZ without authN, and nobody can investigate it afterwards. [DSS ch. 1 §The Gold Standard]
- **Don't build it if you can rely on an IdP.** "Whenever feasible, rely on existing trustworthy authentication services" *(digest)*; "you should do everything you can to never store any passwords in your application" *(digest)*. OIDC is "the dominant mechanism for end-user SSO" *(digest)*. [DSS ch. 1 §Authentication; SDO ch. 3 §3.3; BM ch. 11 §Common Single Sign-On Implementations]
- **You authenticate claims.** Bind the claimed owner to the authenticated subject: a `createSpace` that takes `owner` from the body lets anyone create resources as someone else. Remove the field and use the subject. [ASiA ch. 3 §Authenticating users]
- **Match assurance to the operation.** "Your API may allow some operations to be performed with only minimal identification of the user but require a higher level of identity assurance for other operations" *(digest)*. Use step-up authentication (OIDC `prompt=login`, `max_age`, `acr_values`) for payments and destructive actions, and *check the returned claims*, because the user can strip URL parameters. [ASiA ch. 1 §An analogy; ch. 7 §ID tokens]
- **Avoid indicating partial success.** "Avoid indicating partial success" *(digest)*: "wrong password" vs "no such user" helps enumeration, and so do timing differences (§3). [DSS ch. 1 §Authentication]
- **Only process authenticated requests for anything expensive.** This avoids anonymous DoS, and moving anonymous API functions behind authentication adds friction that "slows down attacks, and also helps trace attackers and enforce rate limiting" *(digest)*. [ASiA ch. 1 §Identification and authentication; DSS ch. 3 §Minimize Attack Surfaces]

## 2. Passwords

- **Hash with a slow, salted KDF: Argon2, scrypt, bcrypt or PBKDF2.** Crackers try millions to billions of guesses per second; a slow KDF cuts that to thousands. Example 2019 parameters: scrypt (32768, 8, 1) ≈ 100 ms + 32 MiB; PBKDF2-SHA256 65,536 iterations with a 16-byte random salt. Use a per-hash random salt stored with the parameters, so you can upgrade later. [ASiA ch. 3 §Secure password storage with Scrypt; SDO ch. 3 §3.3.2]
- **Common failures:** salt reuse across users, parameters too low, homegrown hashing. "Developers should not write their own hash algorithms" *(digest)*. [SDO ch. 3 §3.3.2]
- **Secure defaults for parameters.** "establish secure defaults for all security-sensitive algorithms and parameters" *(digest)*, and "Only relax the values if there is no other way" *(digest)*. [ASiA ch. 3]
- **Never send passwords on every request.** HTTP Basic is Base64, so "only ever send passwords over an encrypted connection" *(digest)*. Per-call Basic auth also means ~100 ms of hashing per request, "10 operations per CPU core per second" *(digest)*, and every service must handle passwords. → Apply: Basic is acceptable for CLI and admin scripts over TLS; browsers get a session or token after one login. [ASiA ch. 3 §HTTP Basic; ch. 4 §Drawbacks of HTTP authentication]
- **Components that don't need plaintext shouldn't get it.** The frontend hashes and discards; the auth service compares digests and "never has access to any passwords, so even if compromised, the service cannot leak them" *(digest)*. [DSS ch. 1 §Authorization]
- **Never log credentials.** Twitter in 2018 had raw passwords in internal logs. Test for it: log in with a distinctive password like `/123!abc$XYZ` and grep every output (logs, caches, temp files, pages). [DSS ch. 1 §Auditing; ch. 12 §Best Practices]
- **Follow current NIST/NCSC guidance**: password managers, long passwords, MFA. Credential theft appeared in 80% of hacking breaches (Verizon DBIR 2020). [BM ch. 11 §User credentials]

## 3. MFA and brute force

- **Two weak factors beat one, but not by much.** "Two weak authentication factors are better than one (but not a lot better)" *(digest)*. Two passwords are still one factor. [DSS ch. 1 §Authentication; ASiA ch. 1]
- **Prefer TOTP, push or WebAuthn over SMS.** Carriers port numbers too easily: researchers transferred numbers they didn't own. [SDO ch. 4 §4.3.3]
- **Make guessing expensive.** Make auth "computationally heavyweight, or ... introduce increasing delay" *(digest)*; rate-limit per account and per IP; use exponential delay plus MFA. [DSS ch. 1 §Authentication; TM intro, p. xxxix]
- **Admin panels are the classic entry.** In the Caribbean breach, a brute-forced admin panel led to a debug console left on in production, then local root: "one bad password was enough to spread through the entire infrastructure" *(digest)*. Put admin behind a VPN/bastion with MFA, and never ship debug consoles. [SDO ch. 10 §10.6; ch. 1 §1.3.1]
- **Require MFA for privileged and org-wide accounts** (GitHub org, cloud root, bastion) and an out-of-band second factor before destructive operations. [SDO ch. 6 §6.1.1; ch. 4 §4.3.3; TM ch. 5, p. 158]
- **Humans bypass excess.** "two-factor authentication and not sixteen-factor" (TM intro). *Remember me* only with additional device or user trust signals; anomalies trigger full re-authentication. [TM intro, p. xl; ASiA ch. 4 Table 4.1]

## 4. Sessions and cookies

- **Rotate the session ID at login (session fixation).** If you reuse a pre-login session, an attacker who planted the ID (subdomain XSS, `;JSESSIONID=` in a URL) inherits the victim's login. Invalidate the old session and create a new one after authentication; accept only server-generated IDs; use cookie-only tracking, never IDs in URLs; invalidate on logout. [ASiA ch. 4 §Avoiding session fixation attacks; TM ch. 5, p. 156]
- **Cookie flags.** `Secure`, `HttpOnly`, `SameSite=Strict` (or Lax), no `Domain` attribute ("Don't set a Domain attribute unless you really need"), and the **`__Host-` prefix** so subdomains can't overwrite it. A sub-domain takeover (dangling DNS to abandoned GitHub Pages) steals Domain cookies. `Path` is not a security mechanism. [ASiA ch. 4 Table 4.1; DSS ch. 11 §Web Cookies]
- **Enforce expiry server-side.** Browsers restore sessions, so enforce a maximum session lifetime plus an idle timeout on the server; don't rely on cookie expiry. [ASiA ch. 4; DSS ch. 11 §Web Cookies]
- **Stateful vs stateless sessions.** Stateful sessions can be killed immediately, which is critical for abusive users and compromise; stateless sessions can't be destroyed server-side. [SDO ch. 3 §3.3.4]
- **Regenerate tokens when security attributes change** (privilege change, password change). [ASiA ch. 5 §Alternative token storage databases]

## 5. Tokens

- **Random token IDs from a CSPRNG with ≥ 128 bits of entropy, 160+ when many long-lived tokens exist** (Natter: 20 bytes, base64url). Never use DB sequences: predictable IDs let an attacker hijack the next user's session. The OS doesn't "run out" of entropy; use `/dev/urandom`/`getrandom`, but watch early boot and VM snapshot resumes. TM's checklist asks for ≥ 256 bits for identifiers. [ASiA ch. 5 §Storing token state in a database; TM ch. 5, p. 156]
- **Hash stored tokens** with SHA-256 (high entropy needs no slow KDF), so a DB read leak doesn't hand out live sessions. [ASiA ch. 5 §Hashing database tokens]
- **HMAC-tag tokens** as `tokenId.HMAC(key, tokenId)`. DB write access can't forge them, and forgeries are rejected before the DB lookup (DB comparisons aren't constant-time). "always use HMAC" *(digest)* rather than ad hoc hash constructions. [ASiA ch. 5 §Authenticating tokens with HMAC]
- **Compare secrets in constant time.** `String.equals` exits early, which let an attacker recover a 10-char token in about 640 guesses instead of 64^10. Remote timing differences "as low as 100 nanoseconds" are measurable. Use `MessageDigest.isEqual`, `hmac.compare_digest`, `crypto.timingSafeEqual`. [ASiA ch. 4 §Timing attacks]
- **Bearer tokens go in the `Authorization` header, never in URLs.** URLs end up in history, server logs, proxies and Referer headers. [ASiA ch. 4 §Implementing logout; ch. 5 §The Bearer authentication scheme; DSS ch. 11 §The HTTP Protocol]
- **Expired tokens must be deleted, and deletion must stick.** An attacker who logs in repeatedly can fill token storage. "If a token is deleted due to a suspected security breach, it should not come back to life later due to a glitch" *(digest)*, which rules out eventually consistent stores that can resurrect rows. [ASiA ch. 5]
- **Browser token storage.** `localStorage` is readable by any XSS, but XSS also drives requests from the victim's browser, so "There is no reasonable defense if an attacker can exploit XSS, so eliminating XSS vulnerabilities from your UI must always be your priority" *(digest)* (CSP, Trusted Types). See §9. [ASiA ch. 5 §XSS attacks on Web Storage]

## 6. JWT pitfalls

- **Never let the token choose the algorithm.** Attackers switch `alg` (even to `none`), which "violates the principle that you should never trust a claim that you have not authenticated". Store the algorithm with the key server-side and pass the expected algorithm explicitly to the library. [ASiA ch. 6 §The JOSE header]
- **`kid` OK; `jwk`, `jku` and X.509 headers not.** "Trusting the sender to give you the key ... loses all security properties"; `jku` makes your server fetch an attacker URL, which is SSRF. [ASiA ch. 6 §The JOSE header]
- **Validate `iss`, `aud`, `exp` (and `nbf`) every time.** "The recipient of a JWT must check that its identifier appears in the audience; otherwise, it should reject" *(digest)*. Without `aud`, a token for one API replays against another that shares the key. `jti` + memory until expiry blocks replay where it matters. [ASiA ch. 6 §The standard JWT claims; ch. 7 §JWT access tokens]
- **Use public-key signatures when more than one service verifies.** With a shared HMAC key, "an attacker that compromises any API can then create access tokens that will be accepted by all of them". EdDSA is preferred; ECDSA with repeated or biased nonces leaks the private key (PS3, Android Bitcoin wallets), so use deterministic ECDSA (RFC 6979); prefer RSA-PSS over PKCS#1 v1.5. Fetch keys from a `jwks_uri` over HTTPS and keep old keys during rotation. [ASiA ch. 7 §JWT access tokens, §Choosing a signature algorithm]
- **Encrypt claims the client shouldn't read**, with authenticated encryption only. CTR mode without a MAC lets an attacker flip `user=brian` to `user=admin`. Prefer AEAD and high-level libraries (libsodium, Tink). GCM nonce reuse lets an attacker forge; never say why decryption failed; no compression with encryption (CRIME/BREACH); RSA1_5 JWE is insecure. Details in `secrets-and-cryptography.md`. [ASiA ch. 6 §Authenticated encryption, §Encrypted JWTs; ch. 7 §Encrypted JWT access tokens]
- **Use a maintained library and never paste production JWTs into websites** like jwt.io. Prefer misuse-resistant formats (PASETO) or headless JWTs when you control both ends. [ASiA ch. 6 §The JWT standards zoo, §Generating standard JWTs]
- **Stateless means unrevocable.** Use short expiry plus refresh, or the **hybrid** pattern: a JWT whose `jti` is checked against a DB allowlist ("the simplest and most secure default for most APIs"), which allows instant mass revocation (Facebook revoked 90 million tokens in 2018). [ASiA ch. 6 §Handling token revocation, §Implementing hybrid tokens; MP ch. 11]

Vulnerable vs fixed (sketch):

```python
# vulnerable: algorithm and key chosen by the token itself; no audience check
claims = jwt.decode(tok, key_from_header(tok), algorithms=jwt.get_unverified_header(tok)["alg"])

# fixed: algorithm pinned, key from our JWKS by kid, issuer + audience + expiry enforced
claims = jwt.decode(tok, jwks.key_for(kid(tok)), algorithms=["EdDSA"], issuer=ISS, audience=THIS_API)
```

## 7. OAuth2 and OIDC

- **Authorization code + PKCE for every client type.** The implicit grant puts tokens in URLs; ROPC shows the client the user's password. Both are discouraged by the OAuth Security BCP. PKCE: 32-byte verifier, `S256` challenge. [ASiA ch. 7 §Authorization grants, §Hardening code exchange with PKCE]
- **`state` per request** (login CSRF / code injection), **pre-registered exact redirect URIs** (open redirect → code theft), **system browser** for native apps (RFC 8252), claimed HTTPS redirect URIs over private schemes (any app can register `myapp://`), loopback `127.0.0.1:<random port>` for CLIs. Codes are single-use: on reuse, reject and revoke the tokens issued with them. Fetch discovery documents only over HTTPS from a trusted URL. [ASiA ch. 7 §The Authorization Code grant, §Redirect URIs; SDO ch. 3 §3.3.3]
- **Refresh tokens: rotate on use** so theft is detected. Their main value is enabling short-lived access tokens that the AS can stop renewing. [ASiA ch. 7 §Refresh tokens]
- **Scopes for delegation, permissions for policy.** A login endpoint must require a privileged scope, or a narrowly scoped token can mint a broad one. Missing scope → 403 `insufficient_scope`. Use separate access tokens per API to cap the blast radius of theft. [ASiA ch. 7 §Scoped tokens, §Single sign-on]
- **Validate tokens properly.** Use introspection (RFC 7662) or local JWT verification; for introspection, sanity-check the token (printable ASCII, ≤ 1 KB) and URL-encode it before forwarding, cache briefly (cache TTL = revocation delay), and require `active` plus the expected fields. Harden the HTTPS client: trust only the AS's CA, TLS 1.2/1.3 AEAD suites, hostname verification. [ASiA ch. 7 §Validating an access token, §Securing the HTTPS client configuration]
- **ID tokens are for the client, not your API.** "ID tokens are like usernames; access tokens are like passwords" *(digest)*. They're unscoped and their audience is the client, so any site offering *log in with Google* could replay one to Google's APIs. If an API needs fresh authentication proof, accept the ID token *in addition to* an access token and check `iss`, `aud`, `azp` = client, and `sub` = the access token's subject. Validate `nonce` and `auth_time`/`acr`/`amr` when you asked for them. [ASiA ch. 7 §OpenID Connect, §Passing an ID token to an API]

## 8. Logout, revocation, expiry

- **Revoke server-side on logout.** Browser cookie deletion can fail on Path/Domain mismatch and caches keep copies. Protect logout against CSRF and send the token in a header (`DELETE /sessions`). [ASiA ch. 4 §Implementing logout]
- **Revocation options**: none (only for short-lived, non-sensitive data; "almost all data is sensitive to somebody"); allowlist (DB lookup); blocklist until expiry; attribute-based (all of a user's tokens issued before a password change, to kick attackers out); short-lived + refresh. [ASiA ch. 6 §Handling token revocation]
- **Long async flows outlive tokens.** Decide where the user's authority ends; after acceptance, the service acts under its own identity with an audit link. [BM ch. 11 §Challenges]

## 9. Disagreements

| Debate | Positions | Apply |
|---|---|---|
| Token in HttpOnly cookie vs localStorage + Bearer | ASiA ch. 4–5 shows both. HttpOnly hides the token from XSS but needs CSRF defenses; localStorage avoids CSRF but is readable by XSS. ASiA: XSS defeats both anyway. | Same-site first-party web UI: HttpOnly Secure SameSite `__Host-` cookie + CSRF token. Cross-origin, native or CLI clients: Bearer header. Either way, eliminating XSS (framework escaping + CSP) is the actual control. |
| JWT vs opaque tokens | MP ch. 11: JWTs avoid the validation RPC but are "irrevocable" *(digest)*. ASiA ch. 11: "Prefer using opaque access tokens and token introspection when tokens cross trust boundaries" *(digest)*. | Across trust boundaries (clients, partners): opaque + introspection or hybrid JWT. Inside a boundary: short-lived signed JWTs (phantom-token pattern, `service-to-service-security.md`). |
| OAuth Password Grant at the gateway | MP ch. 11 uses ROPC for API clients. ASiA ch. 7: avoid ROPC. | Users: authorization code + PKCE. API clients: client credentials or JWT client assertions. ROPC is legacy migration only. |
| Basic auth | ASiA ch. 4: bad for browsers. SDO ch. 3: basic auth needs the app to store all passwords. | Fine for scripts, CLIs and machine accounts over TLS with high-entropy credentials. Never for browser users. |
