# Service-to-service security

East/west traffic: service identity, mTLS, propagating user context safely across hops, gateways, service meshes, brokers, and zero trust vs perimeter. User-facing auth flows are in `authentication.md`; authorization models in `authorization-and-access-control.md`; network policies and pod identity in `containers-and-kubernetes.md`. Retry/timeout/circuit-breaker mechanics are owned by **distributed-systems**.

Format: **Rule** → *Why* →. Quotes are verbatim; *(digest)* marks quotes taken from a Notion digest of the book.

Contents: 1. Trust model · 2. Service identity and mTLS · 3. Propagating user context · 4. Gateways and edge · 5. Service mesh · 6. gRPC and brokers · 7. Service credentials · 8. SSRF and internal surfaces · 9. Disagreements

## 1. Trust model

- **Don't trust the network.** "Over time, trust-the-network has become an antipattern". Under trust-the-network, "Whatever it claims about itself and the end user is trusted by other microservices", so one compromised service can impersonate any user. Every request is authenticated and authorized at each node.
- **Every entry point needs equal protection.** "The security of a system is no stronger than the strength of its weakest link." A monolith function reached only via `orders` becomes callable by "anyone with direct access to the microservice at the network level" once split out.
- **Zero trust is a spectrum, chosen by data sensitivity.** MedicalCo zones: public ≈ implicit trust, secret zone = zero trust, and lower zones can't reach higher ones. Trust-the-network is acceptable only as a documented accepted risk where the network truly prevents interception.
- **Services get wider access than users**, so "the damage from compromise of a service account can be greater than any individual user account" *(digest)*.
- **Encrypt internal traffic.** Sniffing the API↔DB connection captured the DB password, which bypassed the API entirely. Clusters usually have no segmentation, so use TLS everywhere (it also defeats ARP spoofing, DNS poisoning and rebinding). TLS-bridging proxies see cleartext: "If your proxy server uses TLS bridging, don't trust it".

## 2. Service identity and mTLS

- **mTLS adds identity, not transport security.** "mTLS is not by itself any more secure than normal TLS" *(digest)*; its value is an authenticated client identity *used for authorization*.
- **CA membership ≠ authorization.** Trusting "any client with a certificate signed by your CA" lets Shipping call Inventory when only Order Processing should. Authorize the specific identity (SAN / SPIFFE ID allowlist, mesh `principals`) per endpoint.
- **The handshake can't be replayed.** CertificateVerify signs the transcript, so certificates can't be reused like bearer tokens.
- **Behind an ingress that terminates mTLS, trust forwarded cert headers only if the verify header says SUCCESS**, and test that the ingress strips client-supplied `ssl-client-*` / XFCC headers. *Why:* otherwise an attacker forges the identity header. Mesh sidecars append XFCC entries (the original client comes first).
- **Certificate lifecycle**: a private CA (root offline, intermediate online), automated provisioning in CI/CD, short-lived certs with hot reload ("without restarting the server"), rotation before expiry, monitoring of handshake failures, and logging of key lifecycle events. Revocation via CRL/OCSP "can be defeated in multiple ways".
- **Long-lived certs weaken mTLS.** "certificates have lifetimes as long as years, so the value of mTLS over protocols such as basic authentication is limited".
- **Separate certificates for the edge and for each internal service.**
- **Default service accounts are shared identities.** One Kubernetes service account per namespace by default means every pod has the same mTLS identity. Give each workload its own.

## 3. Propagating user context

- **Never pass the user as a plain header.** "The second microservice doesn't have any guarantee that the user context isn't altered". A self-issued JWT can lie too: "it can fool the recipient microservice by adding any name it wants". Use a token from an STS that all services trust.
- **Backends authorize on the original user, not just the calling service** (confused deputy). Kubernetes 2018: a privileged backend connection was hijackable, and system-account activity was filtered out of audit logs.
- **Per-hop token exchange beats one shared token.** A shared JWT needs a wildcard audience (`*.ecomm.com`), so a compromised service replays it everywhere. Mint a narrow-`aud` token per call: "If the token goes to the wrong microservice, it will still be rejected". The book's own samples use the wildcard; don't copy them.
- **Reject foreign audiences even with valid signatures.** "it must reject that JWT, even if its signature is valid". The STS validates `aud` on tokens it exchanges.
- **Phantom token pattern.** The gateway introspects an opaque external token and forwards a short-lived (seconds–minutes) signed JWT, optionally narrowing scope and audience. Prefer opaque tokens across trust boundaries and self-contained ones within. Cost: an in-DC round trip is ≥ 0.5 ms, while signature verification ranges from 1/10× (RSA-2048) to 10× (ECDSA P-521 in Java).
- **Token exchange (RFC 8693) with `act`** for delegation. Prefer delegation over impersonation (impersonation produces misleading audit logs). Authorize on `sub`; consider only the outermost `act`, the rest is audit trail. Use coarse checks at the STS and fine-grained at the service.
- **Nested JWT** (caller-signed outer, STS-signed inner) carries both service and user identity; self-issued tokens add non-repudiation that mTLS can't.
- **Use both: JWT for user context, mTLS underneath** ("a second layer of defense"). Inter-service bearer JWTs must be short-lived.
- **Use public-key signatures** so services verify but can't mint. See `authentication.md` §6.
- **Macaroons attenuate locally** before calling external services (only notes from the last 24 h) without an AS round trip.
- **Cross trust domains through your own STS.** Services trust only their domain's STS; exchange at the boundary.
- **Long-running async work.** Decide where user authority ends; after that, the service acts under its own identity with an audit link.

## 4. Gateways and edge

- **Gateway does edge authN, coarse authZ, throttling; services still verify.** "you need to build a mechanism in which the microservice rejects any requests coming from clients other than the API gateway". Use a firewall plus gateway→service mTLS.
- **Fail closed**: "Unless the authorization server responds with 200, consider that the authentication has failed."
- **Expose only what external clients need**; keep the AS internal; never leave both a LoadBalancer and a gateway route for one service.
- **Push revocations to JWT-validating gateways** (revoked IDs until expiry) in addition to short lifetimes.
- **The ingress controller is cluster-wide**: TLS termination, rate limiting and audit logging at the edge; its configuration affects every namespace.
- **The SSO gateway can give "a false sense of security"** *(digest)*. Developers must be able to run services behind it, and defense in depth still applies.

## 5. Service mesh

- **PERMISSIVE mTLS accepts plaintext; enforce STRICT** mesh-wide with `PeerAuthentication`. "Istio 1.5.0 does not enforce mTLS by default for all the microservices".
- **RequestAuthentication alone doesn't require a JWT.** "if the request does not carry any JWT at all, Istio will not reject the request". Pair it with an `AuthorizationPolicy` (`requestPrincipals: ["*"]`). Pin the issuer and audience exactly.
- **AuthorizationPolicy by mTLS principal and operation**: DENY is evaluated before ALLOW. Use roles or scopes, not hard-coded user names; use mesh-wide default deny so new namespaces aren't silently open.
- **Mesh authorization doesn't stop SSRF**: "the malicious requests will be transparently authenticated by the proxies" *(digest)*. It complements API authorization; it doesn't replace it.
- **Use SDS so private keys never leave the node** and rotation needs no restart.
- **Simpler meshes have less attack surface** (Linkerd vs Istio). Most meshes lack certificate revocation, so use short-lived certificates and "avoid relying on this as your only authentication mechanism" *(digest)*. Some only upgrade HTTP (the DB protocol stayed plaintext).

## 6. gRPC and brokers

- **gRPC: missing config silently means plaintext.** `usePlaintext()` is an explicit downgrade; the server must `REQUIRE` client auth. Validate JWTs from metadata in a **server interceptor** so every method is covered.
- **Kafka: mTLS + per-topic ACLs + deny by default.** "Any microservice that's trusted by Kafka can technically send events to its topics unless restricted by ACLs". Keep `allow.everyone.if.no.acl.found=false`, close the plaintext 9092 listener, keep hostname verification on, use TLS 1.2+, grant minimal operations per role, and restrict hosts. *Why:* forged producer events.
- **Event streams**: a single writer per stream, private internal topics, client identity from day one. Decide whether consumers act on the producer's or the user's authority, and validate any token carried in the payload.
- **Secure the metrics endpoint** (TLS + auth); metrics leak topology and load.

## 7. Service credentials

- **API keys and client secrets are long-lived bearer credentials.** Scope them and give them expiry; signed-JWT API keys let one portal mint keys that many APIs verify. The API must tell user tokens from service tokens, or one can impersonate the other.
- **Prefer JWT client assertions or mTLS over client secrets.** The AS may store secrets in recoverable form, secrets are stolen in transit, and rotation is hard. Assertions carry `aud` = token endpoint, short `exp` and a `jti`; publish JWKS (and only public keys: "Make sure you don't forget the.toPublicJWKSet() method call" *(digest)*). The JWT bearer *grant* (asserting a user) needs stricter AS checks on trusted issuers.
- **Certificate-bound access tokens** (`cnf` `x5t#S256`) make stolen tokens useless without the private key. The API compares thumbprints only (no chain validation needed) and rejects unknown confirmation methods. Public mobile clients can bind tokens to hardware-stored keys.
- **Service accounts in the shared directory** when APIs need roles; per-instance credentials to rotate or revoke individually; no shared admin accounts.
- **Short-lived bootstrap tokens** injected per pod by a controller (single use, so stolen-before-use is detected) keep long-lived keys away from request-serving pods.

## 8. SSRF and internal surfaces

- **SSRF turns internal endpoints public.** Authenticate every internal service ("regardless of whether the request originated from an internal network" *(digest)*), validate outbound URLs, and isolate fetchers in low-privilege services (privilege separation). Details are in `injection-and-bug-classes.md` §6.
- **Validate the `Host` header** on internal APIs (DNS rebinding) and bind internal daemons to specific interfaces, not `INADDR_ANY`.
- **Lateral movement**: use network policies / segmentation so a compromised service can't reach the DB directly (MITRE ATT&CK). See `containers-and-kubernetes.md`.

## 9. Disagreements

| Debate | Positions | Apply |
|---|---|---|
| Gateway-only security | MP ch. 11: authenticate at the gateway, "only one place to get right" *(digest)*. MSiA/BM: every node authenticates; the gateway gives a false sense of security. | Gateway for edge authN, throttling, coarse scopes. Every service verifies a signed, audience-bound token and does object-level checks; mTLS underneath. |
| Forward the user's JWT vs exchange per hop | ASiA ch. 11 lists passing the token as an option, with drawbacks. MSiA ch. 7: shared token needs a wildcard `aud`, so exchange or nest. | Inside one trust boundary, a short-lived phantom JWT (seconds–minutes) may be forwarded. Across boundaries or to sensitive services, use exchange with a narrow `aud` and `act`. |
| Shared HMAC vs asymmetric JWT signing | MP ch. 11 uses a shared secret. ASiA ch. 7/11: any holder can mint. | Asymmetric (EdDSA/ES256) whenever more than one service verifies. |
| Hard shell vs zero trust | DSS ch. 6: a shell is fine if no path bypasses it. BM/MSiA/ASiA: assume compromise. | Zero trust for sensitive zones and anything reachable via SSRF. A shell is acceptable only as a documented accepted risk for low-value zones. |
