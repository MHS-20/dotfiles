# API design and evolution

Designing network and module APIs that consumers can use without help and that can evolve without breaking them. Library SemVer and compatibility promises for packages → **open-source** `maintaining-a-project.md` §5 (link, not repeated here). Authentication, signing and OAuth → **security-audit**. Retry/back-off mechanics, messaging and streaming infrastructure → **distributed-systems**. Protocol tuning → **performance**.

Format: **Rule** → *Why* (the failure it prevents) → [source].

Contents: 1. Start from the consumer · 2. Style (resource vs RPC vs GraphQL) · 3. Resources, names and data · 4. Methods and semantics · 5. Errors · 6. Lists: pagination, filtering, sorting · 7. Long-running, bulk and safety patterns · 8. Contracts and coupling · 9. Compatibility and evolution · 10. Versioning strategy · 11. Network efficiency · 12. Docs, guidelines and reviews · Disagreements

## 1. Start from the consumer

- **Treat every API as a contract you can't recall.** "when the builders of a web API make changes, these changes are forced on users whether they ask for them or not"; to a computer, no change is "cosmetic only" This holds for private APIs too, because "new developers will inevitably arrive". [ADP ch. 1; DWA ch. 1]
- **Design from the consumer's goals, not the provider's internals.** Kitchen Radar 3000: a "magnetron on/off" API forced every consumer to write a duty-cycle loop (the book's own sample has a bug), while "heat food at power for duration" is one line that can't be misused. "An API must be designed from its consumer's perspective and not its provider's." [DWA ch. 2]
- **List goals before endpoints with a goals canvas: whos, whats, hows, inputs (with source), outputs (with usage), goals.** Trace every input to its source and every output to its use. *Why:* this surfaced missing goals ("search for products", "manage orders", an admin user) and split a wrong "buy product" into "add to cart" + "check out". [DWA ch. 2]
- **Check each goal for the four provider leaks: data model, business logic, architecture, org chart.** Examples: tables CUSA/CUSB exposed as two reads; a "one active address" rule forcing a 3-call client dance that breaks integrity if a client forgets a step; separate catalog and pricing backends forcing N+1 calls; departments exposed as "prepare order" / "ship order". "Consumers don't care about your software architecture choices." [DWA ch. 2]
- **Challenge the need before designing; the answer may not be an API.** A requested `POST /send-email {email, msg}` would have let anyone send any content "on behalf of the Banking Company". The real need was notifying customers of profile changes, which an event-driven notification service met. [DWA ch. 13]
- **Judge an API by four qualities: operational, expressive, simple, predictable.** "Make the common case awesome and the advanced case possible." Workarounds in usage (looping TranslateText over every language to detect one) signal a missing method. [ADP ch. 1]
- **Model only relationships fundamental to the API's purpose.** *Why:* an accidental many-to-many "follows" can force updating "millions of records" when a celebrity deletes their account. [ADP ch. 4]

## 2. Style: resource-oriented, RPC, GraphQL

- **Default to resource orientation (standard methods × resources) for stateful APIs; RPC is fine for stateless calls.** *Why:* ad-hoc RPCs (ScheduleFlight, CancelReservation, ShowAllBookings…) make users memorize inconsistent verbs and nouns, while with standard methods "learning about one new resource is actually the same as learning five new RPCs". ADP calls resource orientation "a special type of RPC" with a standard pattern. [ADP ch. 1]
- **Choose REST by default; GraphQL or gRPC only with stated reasons.** GraphQL: private mobile API, needs advanced querying, no HTTP caching needed, backends protected against arbitrary queries. gRPC: internal app-to-app where milliseconds matter and it won't go public. Styles can coexist (gRPC inside, REST outside; a GraphQL mobile BFF). [DWA ch. 11]

| Style | Strengths | Costs |
|---|---|---|
| REST | HTTP semantics, caching, conditional requests, content negotiation, predictable load for rate limits | still easy to design badly |
| gRPC | HTTP/2 + Protobuf speed, streaming, standard error codes | no HTTP caching; you invent all naming semantics; strict contract (brittle) |
| GraphQL | exactly the data needed in one call; standard errors | POST-only, so no HTTP caching; mixed TTLs; arbitrary queries can overload backends |

- **Contract strictness is a spectrum: RPC → gRPC → strict JSON Schema → REST/GraphQL → name-value pairs.** Use strict contracts "only when advantageous" because "strict contracts create brittleness in integration architecture". Decide the contract type before picking a technology ("that's an implementation, not an architecture"). [HP ch. 13]

## 3. Resources, names and data

- **Prefer flat resources with references; use parent/child only for true ownership** (cascading delete and inherited access, exactly one parent, never moves). Avoid "resources for everything" (four resources = 20 methods when two plus data types would do) and deep hierarchies (University/School/Course/Semester/Document). [ADP ch. 4, 6]
- **Names are permanent: imperative verbs, the same name for the same concept, no prepositions, units in names.** `maxPageSize`, not `pageSize` (users read it as exact, get 8 of 10, and stop early); `sizeBytes`, not `size`. Mars Climate Orbiter was lost to lbf-s vs N-s. `BookWithAuthor` and similar names explode into many RPCs; use field masks instead. Use ≤3 words, no abbreviations or type suffixes: `bkAccOverProtFtActBln` → `overdraftProtection`. [ADP ch. 3; DWA ch. 5]
- **IDs: server-generated, opaque, permanent, single-use forever, unpredictable, URL-safe.** ADP: Crockford Base32 with a checksum character (13 chars ≈ 60 bits per type, 25 ≈ 120 bits global); a collection prefix (`books/…`); never let clients choose IDs (PII ends up in logs, tombstone collisions), except for offline-sync cases. A reused ID makes old references ambiguous; sequential IDs let attackers enumerate. [ADP ch. 6]
- **Use portable wire types and decide missing vs `null` vs zero for every field.** IDs are strings; large or decimal numbers are strings (`0.1+0.2`; JS loses 64-bit integers); dates are ISO 8601, not epoch; avoid numeric enums on the wire (validated strings or standards like ISO 4217 / E.164 / RFC 5646); bound every string and list and reject rather than truncate; a growing family of Booleans is a missing type. [ADP ch. 5; DWA ch. 5–6]
- **Tailor representations to the goal.** Return ready-to-use values (`safeToSpend`, `currency`, labels next to codes). Request only what the consumer can supply: "If a parameter contains data that cannot be provided by consumers, you missed something." Keep summaries small but include what list screens need, otherwise you get N follow-up calls. Above ~20 properties or 3 levels deep, reorganize. [DWA ch. 3, 5, 7, 10]
- **Keep the API schema separate from the storage schema.** *Why:* sharing them "achieves great initial velocity at the cost of long-term flexibility". Exposing an `exp_dt` epoch instead of the `DATE` column kept a column drop local. [SMT ch. 12; HP ch. 6]
- **Wrap everything in objects for extensibility:** return the created object, not a bare ID string; lists as `{"items": [...]}`; `status: {code, label}` over Booleans; `events: [...]` over `creationDate` / `executionDate` / …; ISO 8601 durations over a `MONTHLY` enum. *Why:* a bare array can't later carry `totalItems`, and each new Boolean multiplies states. [DWA ch. 9; ADP ch. 5]

## 4. Methods and semantics

- **Give standard methods the same semantics on every resource:** Get, List, Create (POST), Update (PATCH with a field mask), Delete, Replace (PUT). "standard methods should (and likely will) get an API 90% of the way there". Return 405 for a method that doesn't apply to the type and 403 for one not allowed on this instance, never 404 for a missing route. [ADP ch. 7]
- **Standard methods have no side effects; state transitions and actions are custom methods.** `UpdateEmail({state:'sent'})` hides an SMTP call; use `:send`. ADP form: `POST /rockets/1:launch`. DWA's pragmatic alternative is an action resource (`POST /cart/check-out`) when the pure REST mapping hurts understanding. Too many custom methods signal a wrong resource layout ("duct tape"). [ADP ch. 9; DWA ch. 3]
- **Methods express intent, not storage operations.** `DELETE /orders/O123` may set the status to CANCELED. [DWA ch. 3]
- **Support partial update; full replace loses data.** An old client that doesn't know `description` erases it on replace. Two writers on whole resources: last write wins. Pass field masks as repeated query parameters and ignore unknown mask paths. [ADP ch. 8; SMT ch. 12]
- **Create is strongly consistent (read-your-writes); if the store is eventual, use an LRO or a custom method.** *Why:* create followed by get → 404. [ADP ch. 7]
- **Keep flows stateless and chainable.** Every goal is usable alone, with every input coming from the consumer or a previous output. "Such flow is stateful and this is definitely not a good idea". Design flows and IDs for consumers beyond the first: a back-office tool holding real account numbers got "Unknown source account" from a mobile-centric flow that used internal IDs. [DWA ch. 5, 9]

## 5. Errors

- **Errors are machine-readable and specific; never make clients parse messages.** Use `type`/`code`, `source` field, JSON `path`, structured `details`. *Why:* once users code against message text, "fixing a typo becomes a breaking change". [ADP ch. 10; DWA ch. 5]
- **Return all validation errors at once.** One missing field per round trip "is a great way to frustrate consumers". [DWA ch. 5]
- **4XX = consumer's fault, 5XX = provider's; pick one convention for business-rule failures and document it** (see Disagreements). Include all errors in the contract. Changing status codes is "safe only in theory": a client coded for 201 breaks on 202. [DWA ch. 5, 9]
- **Don't leak existence.** Callers without access must not be able to tell 403 from 404 when probing resources. Never echo sensitive data or stack details in errors. Never put sensitive data in paths or query strings, because proxies and monitoring log URLs. [ADP ch. 7; DWA ch. 8]
- **Decide error-handling semantics system-wide** (see `architecture-characteristics.md` §7). **Define errors out of existence where callers don't need them.** Clamp ranges the way Python slicing does; give delete "ensure absent" semantics. But "when something is important, it must be exposed": a module that swallowed network errors made robust clients impossible. [PoSD ch. 10]

## 6. Lists: pagination, filtering, sorting

- **Paginate every list from day one.** *Why:* adding pagination later is breaking; old clients silently see only page 1 (an average over the first chunk "could go undetected for quite some time"). 500,000 messages ≈ 70 MB in one response. [ADP ch. 2]
- **Use a cursor (page token), not offset/limit.** `maxPageSize` + `pageToken` → `nextPageToken`; an empty `nextPageToken` marks the end (a short or empty page doesn't). Tokens are opaque and encrypted (clients that can read `{"offset":10}` make it public API) and expire within minutes to an hour. Default page size ~10 (up to 100 for tiny items); cap large requests. *Why:* offset leaks `OFFSET … LIMIT` forever, gets slower with depth, and duplicates items on insert (banking feeds showed already-seen transactions). [ADP ch. 21; DWA ch. 10]
- **Fill pages up to a time budget, not to an exact count.** With a 200 ms p99 target, return the 5 matches found by ~180 ms rather than scanning 10 billion rows. [ADP ch. 21]
- **Filtering:** offer it on List as a string expression (SQL-WHERE-like, e.g. CEL/AIP-160), evaluated against one resource only (no dereferencing or external calls). Be strict: unknown fields and type mismatches are errors. [ADP ch. 22]
- **Total counts and sorting are expensive promises.** If you must expose a count, name it an estimate (`resultCountEstimate`); sorting across shards costs a lot (see Disagreements). [ADP ch. 7, 21]

## 7. Long-running, bulk and safety patterns

- **If a call may take longer than a few hundred ms, return a long-running operation:** `{id, done, result | error, metadata, expireTime}` in a top-level `/operations` collection. Offer polling and `:wait`; cancel/pause only when meaningful. Report progress as typed metadata, not only a percentage. Keep operations ~30 days after completion if volume forces expiry. DWA's lighter form: 202 + a resource with `status` (PENDING → VALIDATED → EXECUTED), plus webhooks with lightweight events for human-in-the-loop steps. [ADP ch. 10; DWA ch. 11]
- **Make non-idempotent writes retry-safe with a client `requestId`.** Cache the full response for ~5 min after last use; same ID with a different body (fingerprint) → 409. Don't derive the key from a body hash (that silently blocks genuine repeats). *Why:* a client can't tell a lost request from a lost response. Send full state rather than deltas where possible: a duplicated "+1" event turned a cart quantity of 2 into 3. [ADP ch. 26; SMT ch. 10]
- **Document which errors are retriable** (408, 429, 503 yes; 500/502/504 only with request IDs; 403/405/412 never). Send `Retry-After` as seconds, not a date (clock skew). Back-off mechanics → distributed-systems `service-communication.md` §4. [ADP ch. 29]
- **Offer `validateOnly` on dangerous or costly methods; make destructive bulk methods preview-only by default.** Purge needs `force=true`; a typo such as `fliter` must not match everything. [ADP ch. 19, 27]
- **Batch operations:** results in request order, documented maximum size. Choose atomic or partial semantics per goal (see Disagreements). [ADP ch. 18; DWA ch. 11]
- **Soft delete where accidental deletion is costly:** a `deleted` flag, `:undelete`, `:expunge`, and an `expireTime` set at deletion. Adding it to an existing API may be breaking. [ADP ch. 25]
- **Import/export are data movers, not backup/restore.** [ADP ch. 23]

## 8. Contracts and coupling across services

- **Keep contracts need-to-know; no stamp coupling.** *Why:* a consumer that needed only `name` broke when `state` changed. Sending 500 KB for a 200-byte need at 2,000 req/s costs ~1,000,000 KB/s instead of ~400 KB/s. [HP ch. 13; FoSA ch. 9]
- **Loosen contracts toward clients you can't redeploy quickly** (mobile apps waiting on store approval); add consumer-driven contract tests where you need fidelity. That requires maturity: "teams that ignore failing contract tests break integration". [HP ch. 13]
- **Match strictness to semantic coupling and rate of change per link.** Tightly coupled orchestration links get strict contracts; slow-changing notification links get loose ones. "implementation cannot reduce semantic coupling". [HP ch. 11, 13]
- **Don't leak dependency types or config through your API.** Wrap third-party exceptions; abstract a dependency's settings if it may change incompatibly (the plaintext → hashed password change broke every pass-through user). Ship defaults when you add an interface, otherwise "we outsourced the complexity to external clients." [SMT ch. 3–4, 6]
- **Start public surfaces small.** Removal is breaking ("Every public class, method, property, or interface… is a potential headache"). Guard user hooks: exceptions, blocking (each blocking 1,000 ms hook added ~1 s to a 300 ms call), and pass only immutable state to listeners. [SMT ch. 4, 12]

## 9. Compatibility and evolution

- **Write an explicit compatibility policy for your consumers.** "Backward compatible" has no universal definition (banks ≠ startups ≠ IoT). The policy covers: adding fields (can crash memory-tight IoT clients), bug fixes that change behavior people rely on, mandatory changes (security, GDPR) with notice, under-the-hood changes (100 → 150 ms latency is fine; 10 s changes the programming model), and semantic changes (ordering, rate limits). [ADP ch. 24]
- **Use the input/output asymmetry tables.**
  - Output: adding properties and decreasing ranges are safe. Renaming, moving, retyping, reformatting, removing, making optional, increasing ranges or lengths (25 → 150 chars broke a `VARCHAR(25)`), adding enum values, and changing meaning ("Expect the worst") break consumers.
  - Input: adding optional fields, making fields optional, widening ranges and adding enum values are safe. New mandatory fields, narrowing, and removing enum values break consumers.
  - Error envelopes, flows (a new mandatory step silently breaks old clients), scopes and token claims count too.
  [DWA ch. 9]
- **Treat every observable behavior as contract (Hyrum's Law):** list order, observed max lengths, response time, hash order. Loosening a null check printed "Welcome, null". Prefer adding a method over changing the behavior of an existing one. [SEG ch. 1; SMT ch. 12; DWA ch. 9]
- **Live with old naming mistakes rather than ship "benevolent" breaking fixes.** Renaming `amt` → `amount` crashed Android, hid amounts on iOS, and corrupted a stats consumer. [DWA ch. 9]
- **Check every breaking change against every representation:** source, binary and semantic compatibility. Changing a parameter from String to Object compiles but fails at runtime; adding an interface method breaks implementers. Preserve unknown fields and enum values in code that round-trips data. [SMT ch. 12]
- **Migrate storage and contracts with expand → migrate → contract.** Add the new field, read new-else-old, write both, backfill, wait, remove old references, wait, reserve the old field number. Never run three code versions against the same data. "if it turned out there was one service that didn't get the memo… significant problems". [SMT ch. 12]
- **Deprecate deliberately.** Keep a change log, mark deprecations in the contract, signal retirement at runtime (`Sunset` header, RFC 8594), measure endpoint usage before removal, and keep old IDs valid across versions. Bundle "boring" breaking changes with features consumers want. For libraries, ship a bridging minor release that adds the new form and deprecates the old (NodaTime 1.4) → open-source. [DWA ch. 9, 12; SMT ch. 2, 12]
- **Plan prereleases (alpha/beta) before stabilizing.** Publish only after rollout and rollback are ready, because "API design is hard". Mark unavoidable unstable surface (`@Beta`, internal namespaces). [SMT ch. 12]

## 10. Versioning strategy

- **Decide versioning on day one, unless the API is truly throwaway.** "don't close your eyes and hope that versioning will turn out to be unnecessary". Discuss compatibility with concrete version numbers in given/when/then scenarios; "backward/forward" talk makes people "talk past each other". [SMT ch. 12]
- **Version the contract, not the implementation.** "Two completely different implementations can expose exactly the same version of an API." [DWA ch. 9]
- **Pick a strategy and state its deprecation policy up front** (ADP ch. 24):

| Strategy | How | Good for | Bad for |
|---|---|---|---|
| Perpetual stability | compatible changes only within vN; breaking ones wait for vN+1 | most users, high compatibility bar | consumers needing exact pins; too strict a bar → v1…v100 |
| Agile instability | preview → current → deprecated → deleted on a fixed cadence | engaged users who want features | "write it and forget it" consumers |
| Semantic versioning | MAJOR.MINOR.PATCH per policy | balance of stability and features | many versions to run; choice overload |

  DWA's practical form: BREAKING.NONBREAKING, exposing only the major to consumers. [ADP ch. 24; DWA ch. 9]
- **Version selection:** path (`/v1/…`) or per-consumer configuration are the simplest (DWA prefers both); a query parameter "is not really clean"; headers and content negotiation are elegant but rarely used. Version the whole API by default; per-resource versions make it "impossible to guess which versions work together". [DWA ch. 9]
- **Client-controlled vs server-controlled versioning changes read-modify-write safety.** With server-controlled versions (major only), clients must use patch semantics, or a v1.0 full update erases a field set by a v1.1 client. Client-controlled (exact minor) lets the server update only known fields but costs version propagation. [SMT ch. 12]
- **Support windows are product decisions with costs.** Example: v1 supported for 12 months means two backends for 12 months. Decide how many versions run in parallel and whether one implementation serves them all. [DWA ch. 9]
- **"versioning is simple" is "the ninth fallacy of distributed computing".** Too many versions become an "integration nightmare". For shared libraries, set deprecation windows by rate of change; never depend on LATEST. [HP ch. 8, 13]

## 11. Network efficiency (decision level)

- **Estimate the consumer's cost of a screen or flow.** On 3G, one call ≈ 300 ms latency + transfer; a 25-call dashboard took 4.2 s and 310 KB. Compression and persistent connections fixed most of it without design changes. Ask for them early. [DWA ch. 10]
- **Make responses cacheable with conditional requests** (`Cache-Control`, `ETag`/`If-None-Match` → 304). Caching cut "46% for calls and 50% for data volume". Set TTL from the most volatile field; legal freshness rules may force `max-age=0`. [DWA ch. 10]
- **Aggregate small, slow-changing sub-resources; keep large, filterable or fast-changing collections separate.** Aggregation took 21 calls / 2,258 ms to 1 call / 700 ms, but hurts caching (TTL of the most volatile part) and usability if it merges unrelated goals. Field selection, expansion or GraphQL are alternatives; "reconsider its design" before switching style. [DWA ch. 10]
- **Say no to client-specific shapes in a shared API.** "If consumers really have specific needs, they should build their own APIs on top of the provider's" (backend-for-frontend). [DWA ch. 10–11]
- **Match consumers' real constraints** ("When in Rome, do as the Romans do"): ISO 20022 XML for corporate tools that can't send JSON or headers; GET/POST-only clients. Distrust "technical limitations": most are fixable in the implementation. [DWA ch. 11]

## 12. Docs, guidelines and reviews

- **Keep the contract in a machine-readable description (OpenAPI) in version control.** Design-first: goals → concepts → contract → code. Don't rely only on docs generated from annotations ("far from complete"). [DWA ch. 4, 12]
- **Write four kinds of documentation:** reference (constraints, realistic examples per variant, all errors, scopes), user guide (flows, credentials, conventions), implementer spec (data and error mapping, security checks), change log. *Why:* an implementer returned balances in cents, an internal currency code, the first error only, and another customer's account with 200 instead of 404. [DWA ch. 12]
- **Write organization-wide API design guidelines.** Three layers: principles with *why*, use-case recipes, and process. Start small, keep them co-owned, allow exceptions, no "API police". [DWA ch. 6, 13]
- **Review in stages:** challenge the need → lint (names, required flags, breaking changes vs policy, consistency with existing APIs and standards) → provider review (implementable? secure? performance per flow?) → consumer review (by outsiders) → verify the implementation, through the real network chain (gateways that rewrite 5XX into HTML pages). [DWA ch. 13]

## Disagreements between sources

| Topic | Positions | Apply |
|---|---|---|
| DELETE idempotency | ADP: imperative; a repeat returns 404, and retries rely on request IDs. HTTP and many guides: idempotent. | Pick one and document it. For public HTTP APIs return 404 on repeat but make DELETE retry-safe with request IDs or "ensure absent" semantics for cleanup-style calls [ADP ch. 7; PoSD ch. 10] |
| Business-rule errors | DWA: 403. ADP: 403 is for permission; 409/412 for state and preconditions. Common alternative: 422. | Keep 403 for authorization only; choose 409/412/422 for business rules and put the precise `type` in the body; state it in the guidelines [DWA ch. 5; ADP ch. 7] |
| Pagination style | DWA ch. 6: page/pageSize and Range headers; ADP: opaque tokens only; DWA ch. 10: cursors for feeds | Opaque cursor tokens by default; page numbers only for small, static, admin-style lists [ADP ch. 21; DWA ch. 10] |
| Sorting and total counts | DWA: offers `sort` and `totalPages`. ADP: avoid both (cost at scale). | Offer sorting only on indexed fields with a documented default; expose counts as estimates [ADP ch. 7; DWA ch. 6] |
| Batch atomicity | ADP: all-or-nothing. DWA: partial with 207. | Atomic when partial success could corrupt state or users need "both or neither"; partial (with per-item results in request order) for independent items such as bulk categorization [ADP ch. 18; DWA ch. 11] |
| Unknown input | DWA: lenient by default (Postel). ADP: lenient for field masks, strict for filters. | Lenient where ignoring has no harmful effect; strict where silent misreading is dangerous (filters, purge, money); never "correct" business-significant values [DWA ch. 9; ADP ch. 8, 22] |
| Meaningful vs opaque IDs | DWA: meaningful IDs (account number) are ready-to-use. ADP and DWA ch. 8: opaque, permanent, not sensitive. | Opaque IDs in paths; expose business identifiers as fields; never put sensitive identifiers in URLs [ADP ch. 6; DWA ch. 5, 8] |
| Actions | ADP: `:verb` custom methods with strict rules. DWA: action resources by judgment. | Use one form API-wide (prefer ADP's) and keep actions for real transitions and side effects [ADP ch. 9; DWA ch. 3] |
| Search with sensitive criteria | ADP: GET List with a filter. DWA ch. 8: `POST …/search` to keep data out of logged URLs. | GET by default; POST search only when criteria are sensitive, accepting the loss of caching [DWA ch. 8, 10] |
| Hypermedia | DWA: provide links and metadata. ADP: not emphasized. | Add `next` links and per-item allowed actions where they help clients; don't build HATEOAS for its own sake [DWA ch. 6] |
| Upfront vs iterative API design | ADP: get public APIs right up front (rigid + public = "worst of both worlds"). PP/PoSD: iterate. DWA: design-first, but iterate on goals. | Iterate privately (prototype, beta, gated preview); freeze only at "stable"; private, flexible interfaces can iterate freely [ADP ch. 2; SMT ch. 12; DWA ch. 2] |
