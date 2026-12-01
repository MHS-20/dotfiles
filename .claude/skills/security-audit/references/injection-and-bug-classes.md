# Injection and bug classes

For each class: the sign in code, a minimal vulnerable vs fixed sketch where useful, and the fix. One illustrative payload per class at most; no exploit chains. Where input is validated is covered in `trust-boundaries-and-input-validation.md`; how to hunt classes across a codebase (sink-to-source, variant analysis, fuzzing) in `security-review-method.md`; a one-line catalog in `common-vulnerabilities.md`.

Format: **Rule** → *Why* → [source]. Quotes are verbatim; *(digest)* marks quotes taken from a Notion digest of the book.

Contents: 1. Injection in general · 2. SQL/NoSQL/LDAP · 3. OS command · 4. XSS and template injection · 5. Path traversal and file handling · 6. SSRF and URL validation · 7. XML, deserialization, eval · 8. ReDoS and resource exhaustion · 9. Integer, float, memory safety · 10. Races and TOCTOU · 11. Timing and side channels · 12. Logic and business-integrity bugs

## 1. Injection in general

- **Injection = a constructed string mixing operations and untrusted data, crossing into a higher-privilege interpreter.** The interpreters include SQL, shell, file paths, regex, XML, `eval`, HTML and HTTP headers, LDAP, and HTTP requests to another API. [DSS ch. 10 §Injection Vulnerabilities; ASiA ch. 2 §Injection attacks]
- **Fix ladder: keep data separate from code** with parameterized APIs, then non-interpreting APIs (`readdir` instead of shelling `ls`), and only as a last resort allowlist + correct quoting (`shlex.quote`). Read library docs for a security note, because some implementations "just slap strings together" *(digest)*. Escaping is fragile: it is DB-specific and changes across releases. [DSS ch. 10 §Mitigating Injection Attacks; ASiA ch. 2 §Preventing injection attacks]
- **Make injection scannable**: grep and lint for string-built SQL, `exec*`, `system`, `popen`, `eval`, `pickle.loads`, `yaml.load`. Enforce *only via the safe wrapper* with a Semgrep rule, and look for sink calls that bypass the wrapper. [DSS ch. 10; D0 ch. 5 §Summary]
- **Second-order injection.** Stored data reaches a different interpreter later (log viewer, admin page, another service's SQL). Test stored fields against injection dictionaries for every downstream context. [SbD ch. 8, p. 199; ch. 9, p. 245]

## 2. SQL, NoSQL, LDAP

- **Prepared statements, always.** "there is no excuse not to use them" *(digest)*; check that your ORM uses them; NoSQL needs parameterized calls too. You can't ban apostrophes (O'Brien). A *single-statement only* driver is not a defense: `Robert', 'A+');--` changed a grade without a second statement. [ASiA ch. 2; DSS ch. 10 §SQL Injection]

```python
# vulnerable
cur.execute("INSERT INTO students (name) VALUES ('" + name + "')")
# fixed
cur.execute("INSERT INTO students (name) VALUES (?)", (name,))
```

- **Dynamic queries**: placeholders for values; identifiers (column or sort fields) from an allowlist map, never from input. [ASiA ch. 8 §Users and groups]
- **Least-privilege DB account as damage control**: with no DDL or DELETE rights, an injected `DROP TABLE` fails. [ASiA ch. 2; SDO ch. 4 §4.4.3]
- **LDAP**: use filter parameters (JNDI `{0}` arguments) so input is escaped. [ASiA ch. 8 §LDAP groups]
- **Sanitizing input is extra defence; parameterization is the fix.** [MSiA ch. 13]

## 3. OS command injection

- **Sign: user data in a shell string** (`execSync(\`ping -c 5 ${ip}\`)`, `snprintf(cmd, "iperf -c %s", host); popen(cmd)`). The example payload is `;whoami`. [D0 ch. 3 §CodeQL; ch. 5]
- **Fix: no shell.** Pass an argv array (`execFile`, `subprocess.run([...])`, `execv`) and allowlist-validate values (an IP must parse as an IP). Numeric conversion is an effective sanitizer for numeric params. A "printable ASCII" allowlist is not a shell sanitizer (ImageMagick `SanitizeString`). [D0 ch. 3; ch. 5 §Using Canary Strings]
- **Tool options are injection too.** User-set ImageMagick options flowed into an ffmpeg command line (CVE-2023-34153). Allowlist options passed to converters and sandbox them. [D0 ch. 5]
- **Prefer established command-execution libraries; validate, quote, least privilege.** [TM ch. 5, p. 158]

## 4. XSS and template injection

- **Escape on output with the framework**, and never override its safeguards. Look for a framework with "an explicit security declaration in the documentation" *(digest)*. Name raw escape hatches loudly (`unsafe_raw_html`). [DSS ch. 11 §Build on a Framework; ch. 13 §Don't Reinvent Security Wheels]
- **Contexts differ.** A color param inside `<h1 style="color:%s">` breaks out with `orange">`. Reflected, stored and DOM-based XSS all exist. Avoid inserting input at all (named pages, allowlisted values). [DSS ch. 11 §Cross-Site Scripting; SDO ch. 3 §3.2.1]
- **Case-folding and Unicode bypass filters.** `<scrıpt>` (dotless ı) uppercases to `<SCRIPT>`. Never build a blocklist filter. [DSS ch. 10 §Unicode Issues]
- **CSP, Trusted Types and HttpOnly are second layers.** "There is no reasonable defense if an attacker can exploit XSS" *(digest)*. [ASiA ch. 5; DSS ch. 11]
- **JSON APIs echoing input in `text/html` errors are XSS-able.** See `api-security.md` §5. [ASiA ch. 2]
- **Test with a parser, not a character list.** Parse rendered output with an HTML parser and assert the attribute value round-trips. [DSS ch. 12 §Testing for XSS]
- **Electron/webviews**: with `nodeIntegration` on, renderer XSS becomes code execution. Keep it off, with context isolation and the sandbox on. [D0 ch. 4]

## 5. Path traversal and file handling

- **Sign: a user-supplied name joined to a base path.** A `..` or leading-`/` check is bypassed by `./../../../../../etc/passwd`. [DSS ch. 10 §Path Traversal]

```python
# fixed: canonicalize, then confine
path = os.path.realpath(os.path.join(base, name))
if os.path.commonpath([base, path]) != base: raise PermissionError
```
[DSS ch. 10 §Path Traversal]

- **Best: don't take paths at all.** Map IDs to files, or restrict names to `[A-Za-z0-9]`. Handle links; check close to use. [DSS ch. 10; TM ch. 5, p. 158]
- **Archives (Zip Slip)**: entry names like `../../../../tmp/file` escape on extract. Confine every entry to the target dir after canonicalizing. Child formats (XML manifests) bring XXE. [D0 ch. 2 §Directory-Based]
- **File exposure leaks secrets** (`/public/../../../etc/secrets/db-password`; a Rails template bug read any file). Secrets on disk are reachable by path bugs. [ASiA ch. 11 §Security of Kubernetes secrets]
- **Predictable paths in shared writable dirs → symlink attacks.** In Apport, root followed an attacker symlink from world-writable `/var/lock`. Create private dirs securely, verify ownership, pass explicit modes. Use absolute library paths. [D0 ch. 2; TM ch. 5, p. 147]
- **Uploads**: validate type by content, cap size, store outside the web root with generated names, and reject *and delete* malformed files. [DSS ch. 4 §Fail Securely; SbD ch. 4, pp. 105–106]

## 6. SSRF and URL validation

- **Sign: the server fetches a URL influenced by the user** (link previews, webhooks, importers, PDF/image renderers, `jku` headers). Capital One 2019: an SSRF reached the cloud metadata service, then S3 data. [ASiA ch. 10 §Preventing SSRF attacks; ch. 6 §The JOSE header]
- **Fixes, best first**: allowlist exact URLs or hosts; otherwise resolve **all** addresses and block loopback, link-local (169.254/fe80), private, ULA, multicast and 0.0.0.0; block non-HTTP schemes (`file://`); **disable auto-redirects and re-validate every hop** (cap at 10 hops); use a bounded timeout. [ASiA ch. 10]
- **DNS rebinding beats check-then-connect.** Connect to the IP you validated (pin it); validate the `Host` header on your own APIs; use TLS everywhere; filter DNS answers that point internal. [ASiA ch. 10 §DNS rebinding attacks]
- **Authenticate internal services anyway.** "The best defense against SSRF attacks is to require authentication for access to any internal services, regardless of whether the request originated from an internal network" *(digest)*. Mesh mTLS doesn't help, because the SSRF'd request comes from a legitimately authenticated service. Block the cloud metadata endpoint from workloads that don't need it (see `containers-and-kubernetes.md`). [ASiA ch. 10]
- **Never validate URLs with substrings or hand-rolled regex.** `contains("/safepath")` accepts `.evil.com/safepath`; an unescaped `.` let `00example.com` pass. Parse with the standard URL parser and compare the host exactly, or check that it ends with `.` + domain. [D0 ch. 9 §Jazzer, §Go Fuzzing]
- **Open redirects on trusted sites feed SSRF and OAuth code theft.** Allowlist redirect targets. [ASiA ch. 10; ch. 7]

## 7. XML, deserialization, eval

- **XML**: disable DTDs and external entities (`disallow-doctype-decl`, no external general/parameter entities, no external DTD load). Billion Laughs turns < 1 KB into gigabytes; `SYSTEM "file:///etc/passwd"` discloses files. Add a pipeline test that fails if a recursive entity is accepted. [SbD ch. 1, pp. 23–25; DSS ch. 10 §Dangers of XML]
- **Deserialization of untrusted data = RCE.** "Deserialization is, in effect, an interpreter that does whatever the serialized bytes of its input tell it to do, so its use with untrusted data is never a good idea" *(digest)*. Java `Serializable`, Jackson polymorphic typing, `pickle`, `yaml.load` (use `yaml.safe_load`), language-native formats (DDIA calls them "generally a bad idea"). Use data-only formats (JSON into explicit DTOs). Otherwise allowlist classes ("Avoid frameworks that do not allow you to control which classes are deserialized" *(digest)*), plus a MAC on the bytes. "Don't allow remote code execution". [DSS ch. 8 §Serialization; ASiA ch. 2 §Input validation; TM ch. 5, p. 158; DDIA ch. 4; CCC ch. 25]
- **`eval` and dynamic dispatch on input.** `eval(macro.code)`, `getattr(obj, rpc_string)` are hidden flaws, hard to search and test. [D0 ch. 4; SEG ch. 8, pp. 149–150]
- **Embedded interpreters** (Lua, JS, Lisp) and policy engines that `eval` their rule files are attack surface (pytm's own threat files). [TM ch. 5, p. 147; ch. 4, p. 125]
- **Library features that read files.** WeasyPrint `<link rel=attachment href=file:///etc/passwd>`; ICS `X-` properties. Disable local file access when rendering untrusted documents. [D0 ch. 2 §Custom Fields]

## 8. ReDoS and resource exhaustion

- **ReDoS**: `re.match(r'(D+)+$', 'D'*24 + '!')` takes > 3 s, and each extra D doubles it. "Design your regular expressions so that there is always only a single way to match any input ... If you're not sure, prefer using simpler string operations" *(digest)*. Never let input define the regex; cap length *before* matching ("the length check protects the regexp engine"); add timeouts or use linear-time engines (RE2). [DSS ch. 10 §Regular Expressions; ASiA ch. 2 §ReDoS attacks; SbD ch. 4, p. 106; ch. 8, p. 201; CCC ch. 25]
- **Attacker-sized allocations.** `new byte[buf.getInt()]` allocates up to 2 GB; decompression without an output cap (snappy) exhausts memory. Bound sizes from the actual remaining input. [ASiA ch. 2; D0 ch. 9]
- **Nonlinear algorithms on input.** Measure N and N+1 to estimate growth (doubling: N=20 at 1 s means N=30 takes ≈ 1,024 s) and set limits accordingly. [DSS ch. 12 §Availability Testing]
- **Counters wrap.** A 32-bit ID counter wrapped at 2,147,483,647 and produced duplicate IDs. Alert at 0.99×INT_MAX; use 64-bit. [DSS ch. 12 §Threshold Testing]

## 9. Integer, float, memory safety

- **Integer overflow** is silent (16-bit 300×300 = 24,464). Intermediate values overflow even when the result fits: overtime pay `hours × rate × 150` came out $2,211.51 instead of $3,500. Validate ranges *before* computing, widen intermediates (64-bit), and range-check before narrowing. "Do not get clever and experiment to find a tricky way to detect the undefined result" *(digest)*. [DSS ch. 9 §Fixed-Width Integer Vulnerabilities, §Example: Integer Overflow]
- **Allocation size overflow.** `realloc(p, count * sizeof(int))` overflowed to 0, freed the buffer and caused a use-after-free (Expat CVE-2021-46143, with 6+ sibling CVEs). Check `count > SIZE_MAX / size` or use `reallocarray` / `__builtin_mul_overflow`. [D0 ch. 3 §Root Cause Analysis]
- **Floats aren't money.** "Never, ever, ever represent money as a float!". A fake 1e30 payment plus its −1e30 reversal netted 0 and shipped 1,000 TVs. Use exact decimal or integer cents with realistic caps; convert input to safe types before computing. [SbD ch. 2, p. 41; DSS ch. 9 §Example: Floating-Point Underflow]
- **Never trust a length field.** Heartbleed (claimed 16,000 bytes, sent 16). dhcp6relay copied a 65,535-byte `uint16` option length into a 4,096-byte buffer. OpenOffice DBF used a file length (≤ 255) to `memcpy` into a 4-byte int. Check each length against both the remaining input and the destination capacity; for fixed fields require `len == sizeof(field)`. [DSS ch. 9 §Case Study: Heartbleed; D0 ch. 1, ch. 2 §Type–Length–Value]
- **Bounds checks on both ends.** A missing `i < 0` check let `update_setting(ua, "-12", "1")` write into `isAdmin`. [DSS ch. 9 §Example: Memory Allocation]
- **Uninitialized memory leaks across trust boundaries.** Zero buffers that cross a trust boundary; avoid `strcpy`; know that `strncpy` may not terminate and `strlcpy` doesn't zero-fill. Ban `strcpy/strcat/sprintf/vsprintf` (git `banned.h`). [DSS ch. 9 §Leaking Memory; D0 ch. 1 §Choosing the Right Sinks]
- **Memory-unsafe languages raise risk.** Record language and compiler hardening (ASLR, DEP, canaries) in the threat model; canaries turn overflows into aborts, they don't fix them. Prefer memory-safe languages for new parsers. [TM ch. 1, p. 5; D0 ch. 1]

## 10. Races and TOCTOU

- **Temp files.** `tempfile.mktemp` leaves a name-then-open gap in which an attacker pre-creates the file. Use `NamedTemporaryFile` / `mkstemp`. [DSS ch. 8 §Atomicity; SDO ch. 12 §12.2.3]
- **Create-then-chmod.** Paramiko wrote a private key with default permissions, then `chmod 600`; an attacker who opened it in the window kept reading. Create with the final mode atomically: `os.open(p, O_CREAT|O_EXCL|O_WRONLY, 0o600)`. [D0 ch. 2]
- **IPC squatting.** For Unix sockets in `/tmp`, verify peers with `SO_PEERCRED`. Windows named pipes need an explicit ACL plus `FILE_FLAG_FIRST_PIPE_INSTANCE`, and must never execute client-supplied paths. [D0 ch. 2]
- **Business TOCTOU.** Two withdrawals both pass a $100 balance check. Use transactions, conditional updates and locks. Sequence diagrams expose where state is read too early. [SbD ch. 7, pp. 165–166; TM ch. 2, p. 39]
- **Entropy bugs are exploitable.** Races and memory corruption are unpredictable but retried by automation; "entropy-inducing bugs can be dangerous and are well worth fixing" *(digest)*. [DSS ch. 8 §Bugs and Entropy]

## 11. Timing and side channels

- **Constant-time comparison for secrets** (`hmac.compare_digest`, `MessageDigest.isEqual`). Early-exit compare recovered a token in ~640 guesses. [ASiA ch. 4 §Timing attacks]
- **Remove timing differentials in lookups.** Forgot-password took 3 s vs 5 s depending on whether a phone number was registered, which leaked medical-forum membership. Use a single code path; artificial delay only blurs. [DSS ch. 8 §Timing Attacks]
- **Length leaks.** Don't compress attacker-influenced data together with secrets (CRIME/BREACH); traffic volume leaks activity. [ASiA ch. 6; DSS ch. 5 §Using Crypto]

## 12. Logic and business-integrity bugs

- **No code is broken, the model is wrong.** Negative quantities (−1 Hamlet ran for months), negative books used as DIY discount vouchers, payment *registered* vs *received* ("What a system does can be interpreted as what it's intended to do"). Fix with domain primitives and semantic mapping, not filters. [SbD ch. 2; ch. 11, p. 287]
- **Vulnerability chains.** A customer-editable warehouse field plus a P3 "fix someday" refund bug added up to free merchandise. "one person's opinion that it will be fine is just that, an opinion, not a proof" *(digest)*. Fix fragility near critical assets aggressively. [DSS ch. 8 §Vulnerability Chains]
- **Client-controlled prices or state.** Client-stored cart prices and client-set scores must be recomputed server-side. [DSS ch. 11; SDI2 ch. 10, p. 380]
- **Logic flaws in security code hide in plain sight.** GotoFail's duplicated `goto fail;` skipped signature verification while valid connections kept working. Write tests that *reject* each invalid case; use braces; turn on unreachable-code warnings; require coverage of security code. [DSS ch. 8 §Case Study; ch. 12]
- **Charset truncation account takeover.** MySQL `utf8` vs `utf8mb4` truncated emails at unsupported characters. [SDO ch. 12 §12.2.2]
