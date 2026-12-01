# Service-to-service security

East/west traffic: service identity, mTLS, propagating user context safely across hops, gateways, service meshes, brokers, and zero trust vs perimeter. User-facing auth flows are in `authentication.md`; authorization models in `authorization-and-access-control.md`; network policies and pod identity in `containers-and-kubernetes.md`. Retry/timeout/circuit-breaker mechanics are owned by **distributed-systems**.

Format: **Rule** → *Why* → [source]. Quotes are verbatim; *(digest)* marks quotes taken from a Notion digest of the book.

Contents: 1. Trust model · 2. Service identity and mTLS · 3. Propagating user context · 4. Gateways and edge · 5. Service mesh · 6. gRPC and brokers · 7. Service credentials · 8. SSRF and internal surfaces · 9. Disagreements

## 1. Trust model

- **Don't trust the network.** "Over time, trust-the-network has become an antipattern". Under trust-the-network, "Whatever it claims about itself and the end user is trusted by other microservices", so one compromised service can impersonate any user. Every request is authenticated and authorized at each node. [MSiA ch. 1, pp. 8, 23–24; BM ch. 11 §Zero Trust]
- **Every entry point needs equal protection.** "The security of a system is no stronger than the strength of its weakest link." A monolith function reached only via `orders` becomes callable by "anyone with direct access to the microservice at the network level" once split out. [MSiA ch. 1, p. 8; ch. 8, pp. 185–186]
- **Zero trust is a spectrum, chosen by data sensitivity.** MedicalCo zones: public ≈ implicit trust, secret zone = zero trust, and lower zones can't reach higher ones. Trust-the-network is acceptable only as a documented accepted risk where the network truly prevents interception. [BM ch. 11 §It's a Spectrum; MSiA ch. 1, p. 23]
- **Services get wider access than users**, so "the damage from compromise of a service account can be greater than any individual user account" *(digest)*. [ASiA ch. 11 §intro]
- **Encrypt internal traffic.** Sniffing the API↔DB connection captured the DB password, which bypassed the API entirely. Clusters usually have no segmentation, so use TLS everywhere (it also defeats ARP spoofing, DNS poisoning and rebinding). TLS-bridging proxies see cleartext: "If your proxy server uses TLS bridging, don't trust it". [ASiA ch. 10 §Securing microservice communications; MSiA ch. 1, pp. 15–16]

## 2. Service identity and mTLS

- **mTLS adds identity, not transport security.** "mTLS is not by itself any more secure than normal TLS" *(digest)*; its value is an authenticated client identity *used for authorization*. [ASiA ch. 10 §Mutual TLS]
- **CA membership ≠ authorization.** Trusting "any client with a certificate signed by your CA" lets Shipping call Inventory when only Order Processing should. Authorize the specific identity (SAN / SPIFFE ID allowlist, mesh `principals`) per endpoint. [MSiA ch. 6, p. 149; ch. 8, pp. 186–189]
- **The handshake can't be replayed.** CertificateVerify signs the transcript, so certificates can't be reused like bearer tokens. [ASiA ch. 11 §How TLS certificate authentication works]
- **Behind an ingress that terminates mTLS, trust forwarded cert headers only if the verify header says SUCCESS**, and test that the ingress strips client-supplied `ssl-client-*` / XFCC headers. *Why:* otherwise an attacker forges the identity header. Mesh sidecars append XFCC entries (the original client comes first). [ASiA ch. 11 §Client certificate authentication, §Using a service mesh]
- **Certificate lifecycle**: a private CA (root offline, intermediate online), automated provisioning in CI/CD, short-lived certs with hot reload ("without restarting the server"), rotation before expiry, monitoring of handshake failures, and logging of key lifecycle events. Revocation via CRL/OCSP "can be defeated in multiple ways". [MSiA ch. 6, pp. 151–160; ASiA ch. 10 §Using an intermediate CA]
- **Long-lived certs weaken mTLS.** "certificates have lifetimes as long as years, so the value of mTLS over protocols such as basic authentication is limited". [MSiA ch. 3, p. 67]
- **Separate certificates for the edge and for each internal service.** [DDS note]
- **Default service accounts are shared identities.** One Kubernetes service account per namespace by default means every pod has the same mTLS identity. Give each workload its own. [ASiA ch. 11 §Using a service mesh; MSiA ch. 11, p. 289]

## 3. Propagating user context

- **Never pass the user as a plain header.** "The second microservice doesn't have any guarantee that the user context isn't altered". A self-issued JWT can lie too: "it can fool the recipient microservice by adding any name it wants". Use a token from an STS that all services trust. [MSiA ch. 1, pp. 22, 27–28; BM ch. 11 §Decentralizing Authorization]
- **Backends authorize on the original user, not just the calling service** (confused deputy). Kubernetes 2018: a privileged backend connection was hijackable, and system-account activity was filtered out of audit logs. [ASiA ch. 11 §Service API calls in response to user requests]
- **Per-hop token exchange beats one shared token.** A shared JWT needs a wildcard audience (`*.ecomm.com`), so a compromised service replays it everywhere. Mint a narrow-`aud` token per call: "If the token goes to the wrong microservice, it will still be rejected". The book's own samples use the wildcard; don't copy them. [MSiA ch. 7, pp. 163–164, 178]
- **Reject foreign audiences even with valid signatures.** "it must reject that JWT, even if its signature is valid". The STS validates `aud` on tokens it exchanges. [MSiA ch. 1, p. 29]
- **Phantom token pattern.** The gateway introspects an opaque external token and forwards a short-lived (seconds–minutes) signed JWT, optionally narrowing scope and audience. Prefer opaque tokens across trust boundaries and self-contained ones within. Cost: an in-DC round trip is ≥ 0.5 ms, while signature verification ranges from 1/10× (RSA-2048) to 10× (ECDSA P-521 in Java). [ASiA ch. 11 §The phantom token pattern]
- **Token exchange (RFC 8693) with `act`** for delegation. Prefer delegation over impersonation (impersonation produces misleading audit logs). Authorize on `sub`; consider only the outermost `act`, the rest is audit trail. Use coarse checks at the STS and fine-grained at the service. [ASiA ch. 11 §OAuth2 token exchange; MSiA ch. 7, pp. 165, 177]
- **Nested JWT** (caller-signed outer, STS-signed inner) carries both service and user identity; self-issued tokens add non-repudiation that mTLS can't. [MSiA ch. 7, pp. 166–168]
- **Use both: JWT for user context, mTLS underneath** ("a second layer of defense"). Inter-service bearer JWTs must be short-lived. [MSiA ch. 7, pp. 162–167]
- **Use public-key signatures** so services verify but can't mint. See `authentication.md` §6. [ASiA ch. 7]
- **Macaroons attenuate locally** before calling external services (only notes from the last 24 h) without an AS round trip. [ASiA ch. 11 §Macaroons for service APIs]
- **Cross trust domains through your own STS.** Services trust only their domain's STS; exchange at the boundary. [MSiA ch. 1, pp. 28–31; ch. 4, pp. 104–107]
- **Long-running async work.** Decide where user authority ends; after that, the service acts under its own identity with an audit link. [BM ch. 11 §Challenges]

## 4. Gateways and edge

- **Gateway does edge authN, coarse authZ, throttling; services still verify.** "you need to build a mechanism in which the microservice rejects any requests coming from clients other than the API gateway". Use a firewall plus gateway→service mTLS. [MSiA ch. 3, pp. 79–82; ch. 1, p. 22]
- **Fail closed**: "Unless the authorization server responds with 200, consider that the authentication has failed." [MSiA ch. 3, p. 75]
- **Expose only what external clients need**; keep the AS internal; never leave both a LoadBalancer and a gateway route for one service. [MSiA ch. 1, p. 18; ch. 3, p. 71; ch. 12, pp. 300, 309]
- **Push revocations to JWT-validating gateways** (revoked IDs until expiry) in addition to short lifetimes. [MSiA ch. 3, p. 78]
- **The ingress controller is cluster-wide**: TLS termination, rate limiting and audit logging at the edge; its configuration affects every namespace. [ASiA ch. 10 §Securing incoming requests]
- **The SSO gateway can give "a false sense of security"** *(digest)*. Developers must be able to run services behind it, and defense in depth still applies. [BM ch. 11 §Single Sign-On Gateway]

## 5. Service mesh

- **PERMISSIVE mTLS accepts plaintext; enforce STRICT** mesh-wide with `PeerAuthentication`. "Istio 1.5.0 does not enforce mTLS by default for all the microservices". [MSiA ch. 12, pp. 311, 321]
- **RequestAuthentication alone doesn't require a JWT.** "if the request does not carry any JWT at all, Istio will not reject the request". Pair it with an `AuthorizationPolicy` (`requestPrincipals: ["*"]`). Pin the issuer and audience exactly. [MSiA ch. 12, pp. 318, 322–323]
- **AuthorizationPolicy by mTLS principal and operation**: DENY is evaluated before ALLOW. Use roles or scopes, not hard-coded user names; use mesh-wide default deny so new namespaces aren't silently open. [MSiA ch. 12, pp. 327–332]
- **Mesh authorization doesn't stop SSRF**: "the malicious requests will be transparently authenticated by the proxies" *(digest)*. It complements API authorization; it doesn't replace it. [ASiA ch. 10 §Locking down network connections]
- **Use SDS so private keys never leave the node** and rotation needs no restart. [MSiA ch. 12, pp. 335–338]
- **Simpler meshes have less attack surface** (Linkerd vs Istio). Most meshes lack certificate revocation, so use short-lived certificates and "avoid relying on this as your only authentication mechanism" *(digest)*. Some only upgrade HTTP (the DB protocol stayed plaintext). [ASiA ch. 10 §Using a service mesh for TLS]

## 6. gRPC and brokers

- **gRPC: missing config silently means plaintext.** `usePlaintext()` is an explicit downgrade; the server must `REQUIRE` client auth. Validate JWTs from metadata in a **server interceptor** so every method is covered. [MSiA ch. 8, pp. 183–195]
- **Kafka: mTLS + per-topic ACLs + deny by default.** "Any microservice that's trusted by Kafka can technically send events to its topics unless restricted by ACLs". Keep `allow.everyone.if.no.acl.found=false`, close the plaintext 9092 listener, keep hostname verification on, use TLS 1.2+, grant minimal operations per role, and restrict hosts. *Why:* forged producer events. [MSiA ch. 9, pp. 212–221]
- **Event streams**: a single writer per stream, private internal topics, client identity from day one. Decide whether consumers act on the producer's or the user's authority, and validate any token carried in the payload. [BEDM ch. 14, p. 244; MSiA ch. 9 note]
- **Secure the metrics endpoint** (TLS + auth); metrics leak topology and load. [MSiA ch. 5, pp. 128–129]

## 7. Service credentials

- **API keys and client secrets are long-lived bearer credentials.** Scope them and give them expiry; signed-JWT API keys let one portal mint keys that many APIs verify. The API must tell user tokens from service tokens, or one can impersonate the other. [ASiA ch. 11 §API keys and JWT bearer authentication, §The OAuth2 client credentials grant]
- **Prefer JWT client assertions or mTLS over client secrets.** The AS may store secrets in recoverable form, secrets are stolen in transit, and rotation is hard. Assertions carry `aud` = token endpoint, short `exp` and a `jti`; publish JWKS (and only public keys: "Make sure you don't forget the .toPublicJWKSet() method call" *(digest)*). The JWT bearer *grant* (asserting a user) needs stricter AS checks on trusted issuers. [ASiA ch. 11 §The JWT bearer grant for OAuth2]
- **Certificate-bound access tokens** (`cnf` `x5t#S256`) make stolen tokens useless without the private key. The API compares thumbprints only (no chain validation needed) and rejects unknown confirmation methods. Public mobile clients can bind tokens to hardware-stored keys. [ASiA ch. 11 §Certificate-bound access tokens]
- **Service accounts in the shared directory** when APIs need roles; per-instance credentials to rotate or revoke individually; no shared admin accounts. [ASiA ch. 11 §Service accounts; BM ch. 11 §Limiting scope]
- **Short-lived bootstrap tokens** injected per pod by a controller (single use, so stolen-before-use is detected) keep long-lived keys away from request-serving pods. [ASiA ch. 11 §Avoiding long-lived secrets on disk; MSiA ch. 6, p. 153]

## 8. SSRF and internal surfaces

- **SSRF turns internal endpoints public.** Authenticate every internal service ("regardless of whether the request originated from an internal network" *(digest)*), validate outbound URLs, and isolate fetchers in low-privilege services (privilege separation). Details are in `injection-and-bug-classes.md` §6. [ASiA ch. 10]
- **Validate the `Host` header** on internal APIs (DNS rebinding) and bind internal daemons to specific interfaces, not `INADDR_ANY`. [ASiA ch. 10 §DNS rebinding attacks; D0 ch. 2 §Network Protocols]
- **Lateral movement**: use network policies / segmentation so a compromised service can't reach the DB directly (MITRE ATT&CK). See `containers-and-kubernetes.md`. [ASiA ch. 10 §Locking down network connections]

## 9. Disagreements

| Debate | Positions | Apply |
|---|---|---|
| Gateway-only security | MP ch. 11: authenticate at the gateway, "only one place to get right" *(digest)*. MSiA/BM: every node authenticates; the gateway gives a false sense of security. | Gateway for edge authN, throttling, coarse scopes. Every service verifies a signed, audience-bound token and does object-level checks; mTLS underneath. |
| Forward the user's JWT vs exchange per hop | ASiA ch. 11 lists passing the token as an option, with drawbacks. MSiA ch. 7: shared token needs a wildcard `aud`, so exchange or nest. | Inside one trust boundary, a short-lived phantom JWT (seconds–minutes) may be forwarded. Across boundaries or to sensitive services, use exchange with a narrow `aud` and `act`. |
| Shared HMAC vs asymmetric JWT signing | MP ch. 11 uses a shared secret. ASiA ch. 7/11: any holder can mint. | Asymmetric (EdDSA/ES256) whenever more than one service verifies. |
| Hard shell vs zero trust | DSS ch. 6: a shell is fine if no path bypasses it. BM/MSiA/ASiA: assume compromise. | Zero trust for sensitive zones and anything reachable via SSRF. A shell is acceptable only as a documented accepted risk for low-value zones. |
