# Trust boundaries and input validation

Where untrusted data enters, how to validate it, and how to keep it from being interpreted downstream. Specific bug classes (SQLi, path traversal, SSRF, deserialization, ReDoS, XXE, memory safety) are in `injection-and-bug-classes.md`. Domain types that make validation structural are in `secure-by-design-domain-primitives.md`. General validation-at-boundaries style and error-handling basics are owned by **code-quality** (`error-handling`), which links back here for security depth.

Format: **Rule** → *Why* → [source]. Quotes are verbatim; *(digest)* marks quotes taken from a Notion digest of the book.

Contents: 1. What is untrusted · 2. Where to validate · 3. Validation order · 4. Allowlists, canonical form, Unicode · 5. Reject, don't repair · 6. Output encoding and echo · 7. Trust decisions about components · 8. Disagreements

## 1. What is untrusted

- **Distrust virtually all inputs.** "explicitly distrusted inputs—which should include virtually all inputs, especially anything from the public internet or any client" *(digest)*. That includes headers, cookies, tokens' unverified fields, query params, file uploads, filenames, environment from users, data read back from your own DB if others write it, partner APIs, message queues, and config pushed by tenants. [DSS ch. 1 §Trust Decisions; TM ch. 5, p. 156; SbD ch. 6, p. 155]
- **Being called by trusted code doesn't make data trusted.** Untrusted data flows many layers deep; "if you don't know for certain that incoming data is reliably validated, you probably need to do it" *(digest)*. [DSS ch. 10 §Input Validation]
- **The client is never a security boundary.** "Web servers overtrusting potentially untrustworthy client browsers is at the root of many web security vulnerabilities" *(digest)*. Client-stored cart prices must be revalidated server-side ("trust but verify"). Validate server-side even if the client validates, and "account for all client-bypass vectors" (skipped steps, edited values). Never let clients set authoritative state (game scores via a MITM proxy). [DSS ch. 11 §The Web Security Model, §Web Cookies; TM ch. 5, pp. 151, 157; SDI2 ch. 10, p. 380]
- **Authenticated ≠ trusted.** Authenticated users are trusted for their own data only, "very much untrusted beyond that, since anyone can typically create a login" *(digest)*. [DSS ch. 2 §Identify Trust Boundaries]
- **Taint reaches the transitive closure.** Untrusted input steers code directly (data propagates) and indirectly (control flow: `if "!" in input: PlanB()`), so attackers reach every path downstream of an entry point. Attack surface = "how much code and data are touched downstream of each point of entry" *(digest)*. [DSS ch. 8 §Malicious Influence; ch. 3 §Minimize Attack Surfaces]

## 2. Where to validate

- **Validate at the trust boundary, early, once, then hand typed data inward.** "stage input validation in the first layer of code that handles incoming data, then hand the valid input off to business logic" *(digest)*. Convert to domain primitives at the edge. *Why:* scattered checks drift (zip validated two ways); "inconsistency is what attackers love". [DSS ch. 10 §Input Validation; SbD ch. 5, pp. 120–121; ch. 12, p. 313]
- **Decide who validates at every interface, and write it down.** "decide who validates requests and what guarantees to provide downstream" *(digest)*. Document "whether inputs are reliably validated or should be treated as untrusted data" *(digest)*. When unsure about an external component, "assume untrusted inputs if you cannot ascertain whether the input is being validated" *(digest)*. For maximum safety, both sides validate. [DSS ch. 4 §Accept Security Responsibility; ch. 6 §Designing Interfaces]
- **Validate before expensive or privileged work.** "perform error checking ahead of invoking the high-trust code so it can do its work and exit quickly" *(digest)*. Authenticate and rate-limit before parsing big bodies, since unauthenticated requests shouldn't consume resources. [DSS ch. 3 §Narrow Windows; ASiA ch. 3 §Rate-limiting]
- **Separate security filters from business logic.** "it is much easier to review security mechanisms if they are clearly separated rather than mixed into the core logic" *(digest)*. [ASiA ch. 2 §Developing the REST API]
- **Don't use the database as the validator.** "A database is a valuable asset that your API should be protecting from invalid requests" *(digest)*. [ASiA ch. 2 §Input validation]
- **Every microservice call crosses a bounded context.** Validate incoming data immediately and create domain primitives; splitting a monolith hides translations that were implicit before. [SbD ch. 13, pp. 325–328]

## 3. Validation order: cheap first, shield the expensive

- **Origin → size → lexical content → syntax → semantics.** [SbD ch. 4, p. 103]
  - **Origin**: network allowlists for internal services ("provide no guarantee" but a first line); for public APIs, an access key + request signature (validate the key's own format "so that it doesn't become an attack vector"). [SbD ch. 4, pp. 103–105]
  - **Size**: check Content-Length and each part at object creation. "An attacker might hide a 1 GB order number inside a request"; "the length check protects the regexp engine". `new byte[buf.getInt()]` with an attacker-chosen length allocates up to 2 GB → memory DoS. [SbD ch. 4, pp. 105–106; ASiA ch. 2 §Input validation]
  - **Lexical**: scan characters/encoding before parsing (`[0-9X]*` for ISBN; reject `<!ENTITY` before an XML parser sees it). [SbD ch. 4, pp. 107–109; ch. 1, pp. 25–28]
  - **Syntax**: parse with a well-tested parser; "If a regexp makes your head hurt when you look at it, consider writing the logic as code instead". [SbD ch. 4, p. 109]
  - **Semantics**: product exists, order open for amendment → in the domain model. [SbD ch. 4, pp. 110–111]
- **Size → format → range** is the same idea in DSS terms: validate size first against DoS, well-formedness before parsing, then range; "valid for a purpose" means a quantity limit of 1,000,000, not 4,294,967,295. Set an explicit limit plus headroom (4,000 max into a 4,096 buffer). [DSS ch. 10 §Validation Criteria, §Determining Validity]
- **Validate interactions between inputs**: rate × hours can overflow even when each is in range. [DSS ch. 10 §Input Validation; ch. 9 §Example: Integer Overflow]
- **Never trust a length field.** Heartbleed claimed a 16,000-byte payload, sent 16, and `memcpy` leaked server memory (keys, passwords) for two years. Check claimed vs actual and test malformed lengths. [DSS ch. 9 §Case Study: Heartbleed]

## 4. Allowlists, canonical form, Unicode

- **Allowlist, don't blocklist.** Blocklist omissions are vulnerabilities; allowlist omissions are safe and fixable. Invalid-character blocklists forget "NUL (ASCII 0) or perhaps DEL (ASCII 127)" *(digest)*. Username `[a-zA-Z][a-zA-Z0-9]{1,29}`; for Unicode use character classes. [DSS ch. 4 §Allowlists; ASiA ch. 2 §Input validation]
- **Don't forbid legitimate data.** You can't ban `'` (O'Brien, Mary O'Neill); 40-hour weeks are real. Use parameterization for safety, not character bans. [DSS ch. 10 §SQL Injection, §Input Validation; ASiA ch. 2 §Preventing injection attacks]
- **Canonicalize, then validate, then use the canonical value.** Normalize Unicode (combining characters, homoglyphs like Cyrillic Р in "PayPal") before comparing. Checking a different form than you use is a bypass. **Case-change bypass**: a lowercase scan for `<script>` misses `<scrıpt>` (dotless ı), which uppercases to `<SCRIPT>`. "use a trustworthy library to handle character strings, rather than attempting to work on the bytes directly" *(digest)*. Set the locale explicitly. [DSS ch. 10 §Unicode Issues]
- **Mind charset mismatches between layers.** Persona's MySQL `utf8` (not `utf8mb4`) truncated an email at an unsupported character, so an attacker could register an address that truncated to a victim's and take the account over. *Fix:* the same charset end to end; reject unrepresentable input rather than letting storage truncate. [SDO ch. 12 §12.2.2]
- **Paths and URLs need canonical checks too.** See path traversal (`commonpath`) and SSRF (resolve all IPs, re-check redirects) in `injection-and-bug-classes.md`.

## 5. Reject, don't repair

- **Reject invalid input; it is "simplest and safest"** *(digest)*. For humans, explain the rules and flag all errors at once. For machine input, document precisely, validate rigidly, and reject the whole batch when it's out of spec. [DSS ch. 10 §Rejecting Invalid Input]
- **Never sanitize-then-accept as the security control.** A repair filter that stripped `<` and `>` turned `%3<Cscript%3>E` into `%3Cscript%3E` (URL-encoded `<script>`). "Repairing data before validation is dangerous and should be avoided at all costs". [SbD ch. 9, pp. 245–250]
- **Fail securely.** "Ensure that each error is either safely handled, or leads to full rejection of the request" *(digest)*. A malformed image upload is rejected *and* deleted from storage. [DSS ch. 4 §Fail Securely]

## 6. Output encoding and echo

- **Encode for the output context, always**, even with perfect input validation. Domain primitives don't replace "proper output encoding when displaying it on a web page". [SbD ch. 1, p. 21]
- **Never echo input verbatim** in errors, logs or responses. `"Invalid name. Got: " + value` stored a script that ran in a browser-based log viewer: a **second-order attack** where "the attacker isn't attacking the system they face, but rather a second system behind it". "Never log unchecked user input". [SbD ch. 9, pp. 245–248; ch. 12, p. 304; ch. 4, p. 99]
- **Strip CR/LF from anything written to headers or logs.** `\r\n` injects fake headers and fake log lines that confuse investigators. [ASiA ch. 2 §Injection attacks]
- **JSON APIs still need XSS defenses.** A `text/plain` form posted JSON-looking data, the API echoed it in an error served as `text/html`, and the script ran. Require `Content-Type: application/json` on bodies (415 otherwise), build output with a JSON library, set the correct Content-Type on every response including errors, and add `nosniff`. "Developers sometimes assume that if they produce valid JSON output then XSS is not a threat to a REST API" *(digest)*. [ASiA ch. 2 §Exploiting XSS attacks, §Preventing XSS]
- **Test for second-order use.** Run domain primitives and stored fields against SQLi/XSS dictionaries (e.g. Wfuzz lists) for every context the data reaches later, and run extreme input of 10K–40M chars. [SbD ch. 8, pp. 199–201]

## 7. Trust decisions about components

- **Each dependency is a trust decision.** "each dependency also involves a trust decision" *(digest)*. Trust fails through "malice" and "incompetence". Minimize trusted parties: "trusting additional companies increases the opportunities for any of these companies to let you down" *(digest)*. → `supply-chain-and-dependencies.md`. [DSS ch. 1 §Trust]
- **Distrust isn't free.** Refusing to trust a cloud store means running it yourself, which creates new trust decisions. You need at least one candidate you can trust. [DSS ch. 1 §Trust Decisions]
- **Backflow of trust.** A lower-trust component must not control a higher-trust one (admin from a personal laptop; vendor tunnel into the admin interface). "what counts here is not the trust you give components, but how much trust the components merit" *(digest)*. [DSS ch. 4 §Backflow of Trust, §Third-Party Hooks]
- **Transitions across trust boundaries go through well-defined interfaces.** sshd forks a low-privilege child per connection to parse network input; the privileged parent decides. Low → high is the classic risk, but high → low can disclose data (hostnames) and invite DoS. [DSS ch. 2 §Identify Trust Boundaries]

## 8. Disagreements

| Debate | Positions | Apply |
|---|---|---|
| Repair vs reject | SbD ch. 9 forbids repair before validation. DSS ch. 10 allows trimming and stripping hyphens in low-risk UI. | Reject by default. Allow only meaning-preserving normalization (trim, Unicode NFC, strip phone separators), then validate. |
| Validate once vs everywhere | DSS: validate in the first layer, redundant validation OK. SbD ch. 12: repeated defensive checks deep inside are "code that doesn't trust itself". | Validate fully at the boundary into domain types. Inside, rely on types plus precondition checks on public methods. Re-validate only data from another trust zone (other writers to your DB, other services). |
| *Internal input is safe* | Perimeter thinking. DSS ch. 2 and BM: intranet = reduced-risk attack surface; ASiA ch. 10: SSRF turns internal endpoints into public ones. | Treat internal callers as untrusted for validation. Relax only rate limits and depth of checks, never parsing safety. |
