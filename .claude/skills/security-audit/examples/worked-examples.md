# Worked examples

Short reviewed examples: vulnerable → finding → fix. The code is illustrative; the patterns come from the cited sources.

## 1. IDOR on an order endpoint (High)

```python
@app.get("/api/orders/<int:order_id>")
@login_required
def order(order_id):
    return jsonify(Order.query.get_or_404(order_id).to_dict())
```

**Finding.** `api/orders.py:12`. Broken object-level authorization lets any logged-in customer read any order (name, address, items) by incrementing `order_id`. Sequential IDs make enumeration trivial. Severity High: authenticated, PII of all customers, trivially exploitable. [BM ch. 11; DWA ch. 8]

**Fix.**
```python
def order(order_id):
    o = Order.query.get(order_id)
    if o is None or o.customer_id != current_user.id and not current_user.has_role("support"):
        abort(404)                      # hide existence
    return jsonify(OrderView.from_order(o))   # explicit fields, no internal columns
```
Variant search: `grep -rn "query.get(.*_id)" api/` → 7 handlers; 2 more lacked checks. Regression test: user B requests A's order → 404. Defense in depth: random public IDs. [MSiA ch. 13; CCC ch. 25]

## 2. SSRF in a link preview (High → Critical in cloud)

```js
app.get("/preview", async (req, res) => {
  const r = await fetch(req.query.url);          // follows redirects
  res.json(parseOpenGraph(await r.text()));
});
```

**Finding.** `preview.js:3`. A user-controlled URL is fetched from inside the VPC. `http://169.254.169.254/...` returns instance credentials (the Capital One pattern), and redirects from attacker sites reach internal services. Critical if the metadata endpoint is reachable. [ASiA ch. 10]

**Fix.** Run the fetcher in an isolated low-privilege service; allow only `http(s)`; resolve the hostname and reject private, loopback, link-local and ULA addresses for *every* resolved IP; connect to the validated IP; `redirect: "manual"` and re-validate each hop (max 5); timeout; block IMDS at the network level. Authenticate internal services so SSRF can't use them. [ASiA ch. 10; HK ch. 5]

## 3. JWT accepted with the attacker's algorithm (Critical)

```java
Jws<Claims> jws = Jwts.parser().setSigningKeyResolver(headerJwkResolver).parseClaimsJws(token);
```

**Finding.** The key comes from the token's own `jwk` header, so an attacker signs with their own key and becomes any user. There is no `aud` check either, so tokens for other APIs replay here. [ASiA ch. 6]

**Fix.** Keys only from our JWKS by `kid`, algorithm pinned (`EdDSA`), `requireIssuer`, `requireAudience(THIS_API)`, short `exp`; reject `jwk`/`jku` headers. Test: tokens signed with an unknown key, `alg:none`, the wrong `aud` and an expired `exp` are all rejected. [ASiA ch. 6–7]

## 4. Dockerfile and pod spec (High)

```dockerfile
FROM node:20
COPY . /app
RUN npm install && echo "$NPM_TOKEN" > ~/.npmrc && npm ci && rm ~/.npmrc
CMD ["node", "server.js"]
```
```yaml
containers:
- name: api
  image: registry/api:latest
  securityContext: { privileged: true }
  volumeMounts: [{ name: docker, mountPath: /var/run/docker.sock }]
```

**Findings.**
1. The npm token persists in an image layer even after `rm`, so anyone who pulls the image has it. [CSF ch. 6]
2. The container runs as root. [CSF ch. 9]
3. `privileged` plus `docker.sock` means container RCE is host root on that node. [CSF ch. 9; HK ch. 2]
4. `:latest` isn't pinned, so scan results aren't tied to what runs. [CSF ch. 6]

**Fix.**
- Use a multi-stage build with a BuildKit secret mount (`--mount=type=secret`) and a distroless runtime with `USER 10001`.
- Pin the image by digest.
- Pod spec: Restricted baseline (`runAsNonRoot`, `allowPrivilegeEscalation: false`, `drop: [ALL]`, `RuntimeDefault` seccomp, `readOnlyRootFilesystem`), no socket mount, and `automountServiceAccountToken: false`.
- Enforce all of this at admission with `failurePolicy: Fail`. [HK ch. 2, 8]

## 5. CI workflow (High)

```yaml
on: pull_request_target
jobs:
  test:
    steps:
      - uses: actions/checkout@v4
        with: { ref: "${{ github.event.pull_request.head.sha }}" }
      - run: curl -s https://example.com/install.sh | bash
      - run: make test
        env: { DEPLOY_KEY: "${{ secrets.DEPLOY_KEY }}" }
```

**Findings.** Fork PR code runs with repository secrets (the `print ENV[...]` exfiltration pattern), and an unpinned remote script executes in CI (the Codecov pattern). [HtOS pp. 249–250; SSCS ch. 5, p. 88]

**Fix.**
- Use the `pull_request` trigger for untrusted code, with no secrets.
- Run deploy jobs only on protected branches after review, with OIDC-federated short-lived cloud credentials.
- Pin actions by commit SHA and scripts by hash, or vendor them.
- Set least-privilege `permissions:`.

(Workflow-specific details are reviewer judgment beyond the books.) [SSCS ch. 7; SDO ch. 6]

## 6. Sample report header

> **Appraisal:** concerns. Fix F-1 and F-2 before release, held to *internet-facing, stores customer PII*. Positives: parameterized queries throughout, OIDC login with PKCE.
> **Must:** F-1 IDOR on `/api/orders/{id}` (High). F-2 SSRF in `/preview` reaching instance metadata (Critical).
> **Ought:** F-3 session cookie missing `__Host-` prefix and server-side idle timeout (Low).
> **Should:** F-4 add CSP `frame-ancestors 'none'` (Info, defense in depth).
> **Accepted risk:** plaintext between app and cache inside one pod, because pod-local loopback only. Revisit if the cache moves out of the pod.

[Format: DSS ch. 7; TM ch. 5; D0 ch. 10]
