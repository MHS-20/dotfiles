# Authorization and access control

Deciding whether *this* principal may do *this* action on *this* object: object-level checks (IDOR), one enforcement point, deny by default, RBAC/ABAC/capabilities, confused deputy, multi-tenancy, least privilege for databases and accounts. Token formats and validation are in `authentication.md`; service identities in `service-to-service-security.md`; cloud IAM and Kubernetes RBAC in `containers-and-kubernetes.md` and `supply-chain-and-dependencies.md`.

Format: **Rule** → *Why* → [source]. Quotes are verbatim; *(digest)* marks quotes taken from a Notion digest of the book.

Contents: 1. Enforcement · 2. Object-level authorization (IDOR) · 3. Models: ACL, RBAC, ABAC, ReBAC · 4. Capabilities · 5. Confused deputy and delegation · 6. Least privilege for data stores and accounts · 7. Multi-tenancy and isolation · 8. Testing authorization · 9. Disagreements

## 1. Enforcement

- **Deny by default; deny overrides permit.** "The safest option is to default to denying requests unless explicitly permitted by some access rule, and to give deny decisions priority over permit decisions" *(digest)*. Default-permit is acceptable only when layering extra denies over a system that already denies by default. [ASiA ch. 8 §Combining decisions]
- **One guard per resource, used by every path (complete mediation).** "A single guard should enforce authorization on a given resource. Authorization code scattered throughout a codebase is a nightmare to maintain and audit." *(digest)*. A tax ID hidden in the UI but printed on the replacement tax form leaked. "Avoid having multiple paths for accessing the same resource" *(digest)*. [DSS ch. 1 §Authorization; ch. 4 §Complete Mediation; SbD ch. 1, p. 7]
- **Authorization decisions must be current at access time.** Re-check on each access; update tokens and permissions on state change; cover all objects. [TM ch. 5, p. 147]
- **Filter vs business logic.** Central filters are consistent and reviewable; checks in business logic apply however the code is reached. Use both for sensitive operations. Each service enforces its own fine-grained rules (refund caps by role, call-center agents can't see payment details); the gateway does coarse checks only. [ASiA ch. 3 §Access control lists; BM ch. 11 §Fine-Grained Authorization; MP ch. 11 §Handling authorization]
- **Use standard models, not ad hoc logic.** Use RBAC/ABAC/PBAC. Fine-grained rules worth expressing: rate (20 records/h), time of day, no self-service, dual approval above $10,000. [DSS ch. 1 §Authorization]
- **Start from an ideal access policy.** A single web process serving all principals means "in the presence of a vulnerability, all client data is potentially at risk" *(digest)*. Cap what each role can touch (a support agent ≤ 100 customer records per shift), with an audited self-declared **relief valve** for exceptions; raise the cap if the valve is used often. [DSS ch. 3 §Access Policy]
- **Authorization model weakness multiplies credential attacks.** "having a weak authorization model means effectively any account will do". [TM ch. 2, p. 36]

## 2. Object-level authorization (IDOR / BOLA)

- **Check ownership of the specific object on every request.** "What happens if I change the user ID in a request?" leads to "I get other users' data!" (the "kindergarten level" hack). API1 in the OWASP API Top 10 is Broken Object Level Authorization. A logged-in customer requesting `/orderStatus/12345` and then guessing other order IDs gets other people's orders, because the web shop authenticated the user but nobody authorized the object. [DWA ch. 8, pp. 183–184; ASiA ch. 2 §The OWASP Top 10; BM ch. 11 §The Confused Deputy Problem]
- **Instance-based security belongs in the owning service.** Only the consumer who placed the Order (and an agent helping them) may read it. [MP ch. 11 §Handling authorization]
- **Unpredictable IDs are defense in depth, not the check.** Sequential IDs leak business volume (a competitor signs up periodically and diffs IDs) and invite enumeration: "Don't expose obvious consecutive IDs … Use dark keys or UUIDs". But a random ID without an ownership check is still IDOR. [DSS ch. 1 §Confidentiality, ch. 4 §Avoid Predictability; CCC ch. 25]
- **Don't leak existence.** Return 404 rather than 403 when the caller may not know the object exists; never echo sensitive data in the error. [DWA ch. 8, pp. 209–210; ADP ch. 7, p. 106]
- **Bind created objects to the subject.** Taking `owner` from the request body lets users create objects as someone else. [ASiA ch. 3 §Authenticating users]
- **Function-level authorization and mass assignment.** Expose domain operations (`markPaid()`, `addConfirmedPayment`) rather than settable fields (`setPaid(boolean)`, `setCustomerActivated`), and never bind request bodies straight onto entities. *Why:* the API can't uphold invariants when callers set state directly. [SbD ch. 6, p. 157; ch. 13, pp. 326–328; ASiA ch. 2 OWASP API5–API6]

Vulnerable vs fixed (sketch):

```python
# vulnerable: authenticated, but any order id works
@app.get("/orders/<order_id>")
def get_order(order_id): return db.orders.get(order_id)

# fixed: object-level check in the owning service; 404 hides existence
@app.get("/orders/<order_id>")
def get_order(order_id):
    order = db.orders.get(order_id)
    if order is None or not policy.can_read(current_principal(), order): abort(404)
    return order
```

## 3. Models: ACL, RBAC, ABAC, ReBAC

- **ACLs** are simple but explode: 1M users × 1M objects ≈ 1B entries; permissions that aren't removed accumulate, which violates least privilege. "Too many permissions and they may cause damage ... Too few permissions and they may try to work around the security" *(digest)*. Grant the owner's permissions in the same transaction as creating the object. [ASiA ch. 8 §intro; ch. 3 §Access control lists]
- **Groups organize users; roles organize permissions.** Groups are org-wide, roles per app. RBAC forbids per-user grants, so you can see who can do what from role assignments alone. Keep defining roles separate from assigning them (separation of duties); mutually exclusive roles (a sysadmin can't also manage audit logs). NIST RBAC sessions activate a subset of roles, like scoped tokens. [ASiA ch. 8 §Role-based access control, §Dynamic roles]
- **Collect authorization attributes during authentication**, then decide. Joining groups inside the permission query couples the layers and breaks when identity moves to LDAP or OIDC. [ASiA ch. 8 §Users and groups]
- **Parameterize LDAP and dynamic SQL in permission queries.** JNDI filter parameters prevent LDAP injection; placeholders only for group lists. [ASiA ch. 8 §LDAP groups]
- **ABAC for context**: subject, resource, action, environment. Example: a call-center agent may read only the customer currently on the call, plus 5 minutes. Inject time as an attribute so rules are testable. PEP enforces, PDP decides, PIP fetches attributes, PAP manages (XACML); OPA is a common engine. [ASiA ch. 8 §Attribute-based access control]
- **ABAC best practices.** XPath deny rules silently stopped matching after another team changed the document format, and invalid requests ran for weeks while tests still used the old format. So: layer ABAC over RBAC, write automated endpoint tests that alert when a policy change grants unintended access, version and review policies, balance centralization (bureaucracy keeps broad policies alive), and measure evaluation cost. [ASiA ch. 8 §Best practices for ABAC]
- **Roles should model the organization, not a service.** Fine-grained decisions stay local to the service. [BM ch. 11 §Fine-Grained Authorization]

## 4. Capabilities

- **A capability is an unforgeable reference plus permissions.** `cat <a >b` needs only two file descriptors; `cp a b` runs with all your authority. Capabilities give per-resource, delegable access that can live longer, because the potential for abuse is narrow. Example: the Dropbox Chooser hands out a 4-hour link to one user-chosen file, with no consent screen. [ASiA ch. 9 §Capability-based security, §Capabilities and REST]
- **Capability URIs.** Put the token in the fragment for browser UIs (not sent to servers or in Referer, though copied across redirects, so set an explicit fragment on redirects). Query and path tokens are fine for API calls with short lifetimes. Validate an exact path match. Derived links never exceed the permissions of the capability used (strip `w` for child links). [ASiA ch. 9 §Capability URIs for REST APIs, §HATEOAS]
- **Combine with identity.** Authenticate claims ("Permission to post the message comes from the capability, while proof of identity comes from authentication"); bind capabilities to the user so a stolen link is useless without the HttpOnly cookie; keep CSRF protection unless capabilities are user-bound. Sharing endpoint: the new permissions must be ⊆ the original's. [ASiA ch. 9 §Combining capabilities with identity, §Hardening capability URIs]
- **Macaroons attenuate locally.** Anyone can add caveats; nobody can remove them. Caveats must only restrict, never grant; unknown caveats → reject (fail closed); contextual caveats (*this PUT, this URI, 5 s*) cap theft damage. [ASiA ch. 9 §Macaroons]

## 5. Confused deputy and delegation

- **The confused deputy is "the mother of all anti-patterns"** *(digest)*: a privileged component tricked into acting for a lower-privilege caller (CSRF, SSRF, utility code unaware of the caller's privilege). Fix: "Keep the context associated with requests throughout the process ... so that authorization can be fully checked" *(digest)*. **Ambient authority** (cookies, source IP) "increases the risks of confused deputy attacks and should be avoided whenever possible" *(digest)*. [DSS ch. 4 §Confused Deputy; ASiA ch. 9 §Confused deputies and ambient authority]
- **Backends authorize on the original user, not just the calling service.** Pass a signed principal (JWT minted by the gateway, token exchange with `act`), not a bare username header that any caller can set. Kubernetes 2018: the API server's privileged backend connection could be hijacked, and system-account activity was filtered out of audit logs. [ASiA ch. 11 §Service API calls in response to user requests; BM ch. 11 §Decentralizing Authorization]
- **No privilege escalation via delegation.** `addMember` required only read permission and let the caller choose permissions, so a reader added an accomplice with `rwd`. Granted permissions must be ≤ the granter's, or adding members requires full permissions. A login endpoint must require a privileged scope. [ASiA ch. 3 §Avoiding privilege escalation attacks; ch. 7 §Scoped tokens]
- **Separation of privilege.** Use two keys or two people from different reporting lines for critical actions; one team records and reviews audit logs, another initiates actions. [DSS ch. 4 §Separation of Privilege; ASiA ch. 3 §Audit logging]

## 6. Least privilege for data stores and accounts

- **Least privilege includes time.** Grant the minimum "and only for the time period they need it" *(digest)*; use short-lived operator credentials (< 1 h); go superuser "only when strictly necessary, and for the minimum possible duration" *(digest)*. [BM ch. 11 §Principle of Least Privilege; DSS ch. 4 §Least Privilege]
- **The app's DB user gets exactly what it needs.** "create a new user and only grant it exactly the permissions that it needs" *(digest)* rather than REVOKE from an admin user (you'll forget one). Example: `GRANT SELECT, INSERT` + column-level `UPDATE`, sequence `USAGE`, no DELETE/DROP (soft delete). *Why:* an unrestricted app user turns SQLi into `DROP TABLE` (Bobby Tables). [ASiA ch. 2 §Mitigating SQL injection with permissions; SDO ch. 4 §4.4.3]
- **Separate populations**: app (CRUD, no DDL), operators (admin, one role per person for audit), developers (non-PII columns via column grants). Blocking all developer access is also damaging; find a middle ground with training. "Data is a lot like radioactive waste" *(digest)*. [SDO ch. 4 §4.4]
- **Assert grants in the pipeline.** Query actual grants and fail the deploy on drift. [SDO ch. 4 §4.4.4]
- **Read-only snapshots for read paths.** Only clients allowed to change state get the write service. [SbD ch. 7, p. 180]
- **Per-instance credentials** let you rotate or revoke one compromised instance and trace a leak; read-only creds for CDC/ETL consumers. [BM ch. 11 §Limiting scope]
- **Least information.** APIs return the minimal fields requested (`items=['name','zip']`), not the whole customer record. [DSS ch. 4 §Least Information]

## 7. Multi-tenancy and isolation

- **Least common mechanism.** Shared mechanisms bridge users; prefer per-tenant databases or scoped access; when you share, "be alert to the added risk and explicitly enforce the necessary separation" *(digest)*. Row-level security restricts rows to the current user. [DSS ch. 4 §Least Common Mechanism; ASiA ch. 5 §Encrypting database attributes]
- **Noisy-neighbor DoS.** One tenant's compute, IO or storage must not starve others: quotas per tenant. [TM ch. 5, p. 147]
- **Stream ACLs.** Single writer per stream, private internal/changelog topics, client identity from day one: "Adding identification after the fact is extremely painful". [BEDM ch. 14, p. 244]

## 8. Testing authorization

- **Turn security goals into tests.** Two users with dummy data: the first can't read the second's; unauthenticated users can't read any. "The most important security tests often check for actions such as denying access, rejecting input, or failing" *(digest)*. [ASiA ch. 1 §Security goals; DSS ch. 12 §The Limits of Security Tests]
- **Test every feature toggle**, including that unfinished endpoints stay closed: a merge mistake once enabled public API endpoints "without any form of authorization controls in place". Protect runtime toggles with authorization and audit who flipped them. [SbD ch. 8, pp. 202–209]
- **Review every API change for authorization drift.** New response fields leaking to unauthorized consumers; a dangerous goal added to a broad scope (`DELETE /accounts/{id}` granted to all `/accounts` holders); dropping the end-user ID claim so the implementation treats the call as admin. [DWA ch. 9, pp. 226–228]

## 9. Disagreements

| Debate | Positions | Apply |
|---|---|---|
| Authorize at the gateway vs in services | MP ch. 11: centralizing in the gateway "reduces the risk of security vulnerabilities" *(digest)* but couples deployments. BM ch. 11: upstream authorization implies implicit trust; decentralize. | Gateway: authentication plus coarse route/scope checks. Services: object-level and business-rule checks, always. |
| Centralized policy (XACML/OPA) vs local | ASiA ch. 8: central eases review, but bureaucracy leaves broad policies in place. | Centralize shared rules (tenant isolation, roles); keep domain rules in the service; test both. |
| Capabilities vs identity-based | ASiA ch. 9: capabilities kill confused deputies and ease sharing but complicate auditing and revocation. | Use capabilities for sharing links and delegation, bound to user identity for sensitive data. Keep identity-based RBAC as the base layer. |
