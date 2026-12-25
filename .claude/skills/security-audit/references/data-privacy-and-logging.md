# Data privacy and security logging

Collect less, keep it shorter, anonymize properly, respect consent and control, keep PII and secrets out of logs, and still log enough to detect and investigate attacks. Log-pipeline operations, alert routing and incident process are owned by **devops-sre** (`references/observability.md` §5, `alerting-and-on-call.md`, `incident-response-and-postmortems.md`); GDPR legal interpretation belongs to your legal/privacy team (flag, don't rule).

Format: **Rule** → *Why* →. Quotes are verbatim; *(digest)* marks quotes taken from a Notion digest of the book.

Contents: 1. Privacy principles · 2. Minimization and retention · 3. Anonymization · 4. Consent, transparency, control · 5. What to log for security · 6. What never to log · 7. Log integrity, access, design · 8. Detection and user notification · 9. Disagreements

## 1. Privacy principles

- **Treat collected data as private by default** "until declared otherwise by an explicit policy" *(digest)*. Users type sensitive data into the wrong fields. "Strong privacy protection is only possible when security is solid." *(digest)*.
- **Datasets are about people.** "We must treat such data with humanity and respect" *(digest)*. Tracking turns the user from a customer into a subject. As a test, "try replacing the word data with surveillance" *(digest)*.
- **Anonymous isn't automatically safe.** An intranet published anonymized employee search queries (maternity leave, cancer benefits), creating legal exposure; it was shut down in 24 h. "Data that seems anonymous sometimes isn't."
- **Sensitivity depends on context and combination.** A license plate plus geolocation plus time is sensitive; hotel room 4711 plus a lost-and-found coat is sensitive. Assuming aggregator services "can't be more sensitive than their parts" is a mistake. ZIP + age + doctor re-identifies people.
- **Privacy threats get their own pass.** Use LINDDUN (Linkability, Identifiability, Nonrepudiation, Detectability, Disclosure, Unawareness, Noncompliance) and prefer privacy-enhancing technology over contractual controls. "Be sensitive to the possibility of seeming creepy" *(digest)*.
- **Get privacy requirements in writing** from the privacy-policy owner and enforce every promise in code. Example: "We do not share your data" next to easily shared cloud storage is a broken promise. Fines run up to €20M or 4% of global revenue; breach notice is due within 72 h under GDPR.

## 2. Minimization and retention

- **Collect only what a stated purpose needs.** "Minimization means you shouldn't collect data" *just in case*: a restaurant recommender needs approximate location only. "Frivolously collecting data for use 'someday' is risky" *(digest)*. GDPR requires data "adequate, relevant, and limited to what is necessary".
- ***Datensparsamkeit*.** "if you don't store it, no one can steal it" *(digest)*, and nobody can subpoena it. Truncate IPs in logs, scrub PII as early as possible.
- **Don't move sensitive data around.** "Limit the need to move sensitive data around" *(digest)*. Store user data behind one well-guarded service; other services hold only IDs. Keep data on device where possible (Face ID).
- **Retention policy before launch, with deletion triggers including backups.** "Storing sensitive data indefinitely creates an endless obligation to protect it" *(digest)*. Delete "when the potential risk of disclosure exceeds the potential value of retaining it" *(digest)*. Retention periods should be justified by the purpose (illustrative: 3 months for ad personalization, 13 for seasonal businesses).
- **Make deletion real.** A 30-day soft-delete flag that every job must check failed (a bulk mail still went out). Move the data to an offline backup and delete promptly. In immutable stores, "Deletion is more a matter of 'making it harder to retrieve the data'" *(digest)*, so plan crypto-shredding (per-user key) up front.
- **Masked data in non-production.** Don't put production PII in staging unmasked, and send test email to company accounts, not `test@gmail.com`. Developers get no production data by default.
- **Plan end-of-life disposition**, backups included.

## 3. Anonymization

- **"It's easy to invent ways to anonymize data, but it's very difficult to anonymize well."** Birth date + postal code + gender identify ~87% of US individuals (Sweeney).
- **Pseudonymous IDs are a red flag.** Netflix Prize data was joined with IMDb reviews and identified subscribers: "having unique identifiers—even obfuscated ones—in an anonymized dataset is a red flag". Generalization fails on rare values (the only person aged 101–110).
- **k-anonymity breaks on homogeneous groups.** If everyone in postal prefix 123 is vaccinated, membership reveals status. Use bucket sizes of ≥ 50 and a formal review for small-bucket queries.
- **Differential privacy for the most sensitive aggregates.** "Don't roll your own DP software"; limit the queries and their number (the Fundamental Law of Information Recovery); clear queries with privacy experts.
- **Use opaque identifiers in logs.** An auditor looks up the customer; the log holds no customer details.

## 4. Consent, transparency, control

- **No surprises.** Don't combine separately consented data (health appointments placed on maps). Consent is per purpose, "clear", "unambiguous", "freely given", and withdrawal is "as easy as giving consent". No dark patterns (a cookie dialog whose big button accepts everything).
- **Consent is weak protection.** Users don't know what is collected, data about non-users is included, and extraction is one-way. Privacy is "a decision right" that collection transfers to the company. Build mechanisms for data that is "wrong, undesirable, or inappropriate".
- **Control**: users can see, export and delete their data, including what is shared and how to stop sharing. A list of special victims (e.g. NCEI) would itself be a dangerous dataset if leaked.
- **Location and sharing features off by default**, never enabled silently by another user, with periodic reminders.
- **Data residency.** Route users to an in-country region where the law requires it.

## 5. What to log for security

- **Log events, not contents.** Log authentication successes and failures, authorization denials, startup and shutdown, admin access, and changes to security settings and data. "Logs should record operational details but not store any actual private information" *(digest)*.
- **OWASP security events** (security defines the list, because "You shouldn't expect developers to know which events to log" *(digest)*): request anomalies, authentication failures, session anomalies, access-control violations, invalid input, unusual encoding, injection-looking input, upload-limit violations, **honey traps**, user and system trend anomalies, reputation.
- **Who / when / what / which resource / outcome / correlation ID**, logged at request start and end. Shared admin accounts destroy non-repudiation ("a terrible idea").
- **Include service name, version and instance ID**, inside the signature, to tell where data came from (a v1.0 vs v1.1 rounding bug). Propagate a trace ID.
- **Capture third-party and cloud audit logs** (CloudTrail on every account, GitHub org audit). Outsourcing a function outsources its opsec, but you still monitor accounts.
- **Goldilocks.** Too much logging bloats and leaks; too little leaves gaps (the "fog of war"). If you can't explain what happened after an incident, you can't prevent it next time.

## 6. What never to log

- **Never log**: passwords, tokens, cookies, session IDs, API keys, private keys, full card numbers, plaintext of encrypted content, sensitive API parameters, message contents in E2E systems ("never log the contents of a message"), unchecked user input.
- **No business data in technical exceptions.** `"Unable to retrieve account %s for %s"` on every DB error put account numbers and SSNs in error logs.
- **No debug switches for sensitive logging**: "it is unacceptable to have switches in code that control whether sensitive content should be logged for debugging purposes".
- **Log via explicit accessors, never `toString`**. Reflection-based `toString` leaks fields added later. Read-once objects make accidental logging fail loudly in tests.
- **Strip CR/LF and bound the length of logged input.** Log injection forges entries; a 100M-char reservation ID floods logs; a script in a log line runs in a browser-based viewer (second-order XSS).
- **Test it.** Log in with a distinctive fake password like `/123!abc$XYZ` and grep every log, cache, temp file and page for it (Twitter 2018 logged raw passwords).

## 7. Log integrity, access, design

- **Logs are "like El Dorado" for attackers**, and attackers delete traces. "No one, beyond maybe a handful of operators, should ever be able to destroy log data" *(digest)*. Use append-only storage where only the app writes; sign entries (hash each payload); send logs over TLS (they cross a network); and keep high-risk audit logs on an independent system at a different trust level.
- **Separate streams by sensitivity.** Log levels describe urgency, not confidentiality. "Never intermix sensitive and nonsensitive data in the same log". Keep audit, behavior and error categories apart; only the audit stream may hold sensitive data, under strict access with its own access audit trail. Developers see technical logs only.
- **Avoid local log files.** Downloaded files can't be access-controlled, are lost on decommission and fill disks. Use logging as a service, which also lets you find and remove all data about a person (GDPR).
- **Domain-oriented logger API.** `logger.bookingCancelled(id)` instead of free-text `info()` makes sensitive fields a design decision.
- **Tracing systems hold audit-relevant data**: protect their integrity too.
- **Audit logs are PII**: treat them as confidential and retain them per legal requirements, even after the system is decommissioned.

## 8. Detection and user notification

- **Assume breach.** Every internet system gets attacked. Detect each kill-chain stage: payload, C2, lateral movement, exfiltration (IDS, NetFlow, auditd for `execve`, sensitive-file watches, and "the impossible" such as kernel module loads or time changes).
- **Behavioral signals**: geoprofiling of logins (identity theft, password reuse; IP geolocation is inaccurate for VPNs and corporate networks), the same token used from two countries within minutes, anomalous user agents, unusual volumes.
- **Actionable alerts, not noise**: say what happened and what to do. AWS's "your credentials have been leaked" email is the model. Don't send alerts to individuals' inboxes or mailing lists; route them to an on-call rotation (mechanics → devops-sre `references/alerting-and-on-call.md` §5).
- **Notify affected users** with clear instructions (Firefox Accounts during a 2016 password-reuse wave). If PII is involved, follow both the security and the privacy notification processes; mishandled aftermath compounds penalties.
- **Preserve evidence.** Freeze and isolate compromised systems, but don't power them off (live memory forensics).

## 9. Disagreements

| Debate | Positions | Apply |
|---|---|---|
| Log everything vs log minimally | SDO ch. 7: forward all logs at first, filter later; "you should never delete logs unless you absolutely must" *(digest)*. RSE ch. 5, DSS ch. 6, BM: minimize and set retention limits. | Log security *events* broadly, with field allowlists and redaction at the source. Define retention per stream (security logs long enough for investigations, ~90 days hot, then archive). PII-bearing streams follow privacy retention. |
| Pseudonymization as anonymization | Common practice. RSE: obfuscated unique IDs are a red flag (Netflix). | Treat pseudonymized data as personal data. Real anonymization needs k ≥ 50 buckets or differential privacy, reviewed by privacy experts. |
| Consent as the legal basis | Common practice. DDIA ch. 12: consent is rarely meaningful. | Minimize regardless of consent. Consent never justifies collection without a purpose. |
