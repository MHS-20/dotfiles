# Data privacy and security logging

Collect less, keep it shorter, anonymize properly, respect consent and control, keep PII and secrets out of logs, and still log enough to detect and investigate attacks. Log-pipeline operations, alert routing and incident process are owned by **devops-sre** (`references/observability.md` §5, `alerting-and-on-call.md`, `incident-response-and-postmortems.md`); GDPR legal interpretation belongs to your legal/privacy team (flag, don't rule).

Format: **Rule** → *Why* → [source]. Quotes are verbatim; *(digest)* marks quotes taken from a Notion digest of the book.

Contents: 1. Privacy principles · 2. Minimization and retention · 3. Anonymization · 4. Consent, transparency, control · 5. What to log for security · 6. What never to log · 7. Log integrity, access, design · 8. Detection and user notification · 9. Disagreements

## 1. Privacy principles

- **Treat collected data as private by default** "until declared otherwise by an explicit policy" *(digest)*. Users type sensitive data into the wrong fields. "Strong privacy protection is only possible when security is solid." *(digest)*. [DSS ch. 1 §Confidentiality, §Privacy]
- **Datasets are about people.** "We must treat such data with humanity and respect" *(digest)*. Tracking turns the user from a customer into a subject. As a test, "try replacing the word data with surveillance" *(digest)*. [DDIA ch. 12 §Doing the Right Thing, §Surveillance]
- **Anonymous isn't automatically safe.** An intranet published anonymized employee search queries (maternity leave, cancer benefits), creating legal exposure; it was shut down in 24 h. "Data that seems anonymous sometimes isn't." [RSE ch. 5, p. 101]
- **Sensitivity depends on context and combination.** A license plate plus geolocation plus time is sensitive; hotel room 4711 plus a lost-and-found coat is sensitive. Assuming aggregator services "can't be more sensitive than their parts" is a mistake. ZIP + age + doctor re-identifies people. [SbD ch. 13, pp. 331–332; DSS ch. 1 §Confidentiality]
- **Privacy threats get their own pass.** Use LINDDUN (Linkability, Identifiability, Nonrepudiation, Detectability, Disclosure, Unawareness, Noncompliance) and prefer privacy-enhancing technology over contractual controls. "Be sensitive to the possibility of seeming creepy" *(digest)*. [TM ch. 3, pp. 75–80; DSS ch. 2 §Privacy Considerations]
- **Get privacy requirements in writing** from the privacy-policy owner and enforce every promise in code. Example: "We do not share your data" next to easily shared cloud storage is a broken promise. Fines run up to €20M or 4% of global revenue; breach notice is due within 72 h under GDPR. [DSS ch. 6 §Integrating Privacy into Design; RSE ch. 5, p. 103; ASiA ch. 1 §GDPR]

## 2. Minimization and retention

- **Collect only what a stated purpose needs.** "Minimization means you shouldn't collect data" *just in case*: a restaurant recommender needs approximate location only. "Frivolously collecting data for use 'someday' is risky" *(digest)*. GDPR requires data "adequate, relevant, and limited to what is necessary". [RSE ch. 5, pp. 115–116; DSS ch. 1 §Privacy]
- ***Datensparsamkeit*.** "if you don't store it, no one can steal it" *(digest)*, and nobody can subpoena it. Truncate IPs in logs, scrub PII as early as possible. [BM ch. 11 §Be frugal]
- **Don't move sensitive data around.** "Limit the need to move sensitive data around" *(digest)*. Store user data behind one well-guarded service; other services hold only IDs. Keep data on device where possible (Face ID). [DSS ch. 6 §Designing Data Handling; ASDI ch. 3, p. 75; RSE ch. 5, p. 123]
- **Retention policy before launch, with deletion triggers including backups.** "Storing sensitive data indefinitely creates an endless obligation to protect it" *(digest)*. Delete "when the potential risk of disclosure exceeds the potential value of retaining it" *(digest)*. Retention periods should be justified by the purpose (illustrative: 3 months for ad personalization, 13 for seasonal businesses). [DSS ch. 6, ch. 1; RSE ch. 5, pp. 116–117; DDIA ch. 12]
- **Make deletion real.** A 30-day soft-delete flag that every job must check failed (a bulk mail still went out). Move the data to an offline backup and delete promptly. In immutable stores, "Deletion is more a matter of 'making it harder to retrieve the data'" *(digest)*, so plan crypto-shredding (per-user key) up front. [DSS ch. 3 §Minimize Data Exposure; DDIA ch. 11; ASDI ch. 3, p. 74]
- **Masked data in non-production.** Don't put production PII in staging unmasked, and send test email to company accounts, not `test@gmail.com`. Developers get no production data by default. [TM ch. 5, p. 148; DSS ch. 13 §Maintaining a Secure Development Environment]
- **Plan end-of-life disposition**, backups included. [DSS ch. 6 §Planning for the Full Software Life Cycle]

## 3. Anonymization

- **"It's easy to invent ways to anonymize data, but it's very difficult to anonymize well."** Birth date + postal code + gender identify ~87% of US individuals (Sweeney). [RSE ch. 5, pp. 117–118]
- **Pseudonymous IDs are a red flag.** Netflix Prize data was joined with IMDb reviews and identified subscribers: "having unique identifiers—even obfuscated ones—in an anonymized dataset is a red flag". Generalization fails on rare values (the only person aged 101–110). [RSE ch. 5, p. 119; DSS ch. 1]
- **k-anonymity breaks on homogeneous groups.** If everyone in postal prefix 123 is vaccinated, membership reveals status. Use bucket sizes of ≥ 50 and a formal review for small-bucket queries. [RSE ch. 5, pp. 119–123]
- **Differential privacy for the most sensitive aggregates.** "Don't roll your own DP software"; limit the queries and their number (the Fundamental Law of Information Recovery); clear queries with privacy experts. [RSE ch. 5, pp. 120–122]
- **Use opaque identifiers in logs.** An auditor looks up the customer; the log holds no customer details. [DSS ch. 6 §Designing Data Handling]

## 4. Consent, transparency, control

- **No surprises.** Don't combine separately consented data (health appointments placed on maps). Consent is per purpose, "clear", "unambiguous", "freely given", and withdrawal is "as easy as giving consent". No dark patterns (a cookie dialog whose big button accepts everything). [RSE ch. 5, pp. 108–113]
- **Consent is weak protection.** Users don't know what is collected, data about non-users is included, and extraction is one-way. Privacy is "a decision right" that collection transfers to the company. Build mechanisms for data that is "wrong, undesirable, or inappropriate". [DDIA ch. 12 §Consent and freedom of choice, §Privacy and use of data]
- **Control**: users can see, export and delete their data, including what is shared and how to stop sharing. A list of special victims (e.g. NCEI) would itself be a dangerous dataset if leaked. [RSE ch. 5, pp. 113–115]
- **Location and sharing features off by default**, never enabled silently by another user, with periodic reminders. [RSE ch. 4 §Implementing Abuser and Survivor Testing]
- **Data residency.** Route users to an in-country region where the law requires it. [SDI2 ch. 1, p. 51]

## 5. What to log for security

- **Log events, not contents.** Log authentication successes and failures, authorization denials, startup and shutdown, admin access, and changes to security settings and data. "Logs should record operational details but not store any actual private information" *(digest)*. [DSS ch. 1 §Auditing]
- **OWASP security events** (security defines the list, because "You shouldn't expect developers to know which events to log" *(digest)*): request anomalies, authentication failures, session anomalies, access-control violations, invalid input, unusual encoding, injection-looking input, upload-limit violations, **honey traps**, user and system trend anomalies, reputation. [SDO ch. 7 §7.1.2]
- **Who / when / what / which resource / outcome / correlation ID**, logged at request start and end. Shared admin accounts destroy non-repudiation ("a terrible idea"). [ASiA ch. 1 §Audit logging; ch. 3; DSS ch. 1 §Auditing]
- **Include service name, version and instance ID**, inside the signature, to tell where data came from (a v1.0 vs v1.1 rounding bug). Propagate a trace ID. [SbD ch. 13, pp. 334–336]
- **Capture third-party and cloud audit logs** (CloudTrail on every account, GitHub org audit). Outsourcing a function outsources its opsec, but you still monitor accounts. [SDO ch. 7 §7.1.3–7.1.4]
- **Goldilocks.** Too much logging bloats and leaks; too little leaves gaps (the "fog of war"). If you can't explain what happened after an incident, you can't prevent it next time. [DSS ch. 1 §Auditing; ch. 2; TM ch. 2, p. 37]

## 6. What never to log

- **Never log**: passwords, tokens, cookies, session IDs, API keys, private keys, full card numbers, plaintext of encrypted content, sensitive API parameters, message contents in E2E systems ("never log the contents of a message"), unchecked user input. [TM intro, p. xli; TM ch. 5, p. 159; ASDI ch. 14, p. 326; SbD ch. 12, p. 304]
- **No business data in technical exceptions.** `"Unable to retrieve account %s for %s"` on every DB error put account numbers and SSNs in error logs. [SbD ch. 9, pp. 231–232]
- **No debug switches for sensitive logging**: "it is unacceptable to have switches in code that control whether sensitive content should be logged for debugging purposes". [TM intro, p. xli]
- **Log via explicit accessors, never `toString`**. Reflection-based `toString` leaks fields added later. Read-once objects make accidental logging fail loudly in tests. [SbD ch. 12, p. 305; ch. 5, pp. 121–126]
- **Strip CR/LF and bound the length of logged input.** Log injection forges entries; a 100M-char reservation ID floods logs; a script in a log line runs in a browser-based viewer (second-order XSS). [ASiA ch. 2; SbD ch. 12, p. 304; ch. 9, p. 245]
- **Test it.** Log in with a distinctive fake password like `/123!abc$XYZ` and grep every log, cache, temp file and page for it (Twitter 2018 logged raw passwords). [DSS ch. 12 §Best Practices]

## 7. Log integrity, access, design

- **Logs are "like El Dorado" for attackers**, and attackers delete traces. "No one, beyond maybe a handful of operators, should ever be able to destroy log data" *(digest)*. Use append-only storage where only the app writes; sign entries (hash each payload); send logs over TLS (they cross a network); and keep high-risk audit logs on an independent system at a different trust level. [SbD ch. 10, pp. 261–265; ch. 13, p. 333; SDO ch. 7 §7.5; DSS ch. 1 §Auditing; TM ch. 3, p. 54]
- **Separate streams by sensitivity.** Log levels describe urgency, not confidentiality. "Never intermix sensitive and nonsensitive data in the same log". Keep audit, behavior and error categories apart; only the audit stream may hold sensitive data, under strict access with its own access audit trail. Developers see technical logs only. [SbD ch. 13, pp. 337–341; ch. 10, p. 264]
- **Avoid local log files.** Downloaded files can't be access-controlled, are lost on decommission and fill disks. Use logging as a service, which also lets you find and remove all data about a person (GDPR). [SbD ch. 10, pp. 261–266]
- **Domain-oriented logger API.** `logger.bookingCancelled(id)` instead of free-text `info()` makes sensitive fields a design decision. [SbD ch. 13, pp. 337–340]
- **Tracing systems hold audit-relevant data**: protect their integrity too. [MSiA ch. 1]
- **Audit logs are PII**: treat them as confidential and retain them per legal requirements, even after the system is decommissioned. [ASiA ch. 1; SbD ch. 13, p. 341]

## 8. Detection and user notification

- **Assume breach.** Every internet system gets attacked. Detect each kill-chain stage: payload, C2, lateral movement, exfiltration (IDS, NetFlow, auditd for `execve`, sensitive-file watches, and "the impossible" such as kernel module loads or time changes). [SDO ch. 1 §1.3.2; ch. 9]
- **Behavioral signals**: geoprofiling of logins (identity theft, password reuse; IP geolocation is inaccurate for VPNs and corporate networks), the same token used from two countries within minutes, anomalous user agents, unusual volumes. [SDO ch. 8 §8.4; MSiA ch. 13]
- **Actionable alerts, not noise**: say what happened and what to do. AWS's "your credentials have been leaked" email is the model. Don't send alerts to individuals' inboxes or mailing lists; route them to an on-call rotation (mechanics → devops-sre `references/alerting-and-on-call.md` §5). [SDO ch. 8 §8.6]
- **Notify affected users** with clear instructions (Firefox Accounts during a 2016 password-reuse wave). If PII is involved, follow both the security and the privacy notification processes; mishandled aftermath compounds penalties. [SDO ch. 8 §8.6.2; BM ch. 11 §Respond]
- **Preserve evidence.** Freeze and isolate compromised systems, but don't power them off (live memory forensics). [SDO ch. 10 §10.3; SbD ch. 14, pp. 353–358]

## 9. Disagreements

| Debate | Positions | Apply |
|---|---|---|
| Log everything vs log minimally | SDO ch. 7: forward all logs at first, filter later; "you should never delete logs unless you absolutely must" *(digest)*. RSE ch. 5, DSS ch. 6, BM: minimize and set retention limits. | Log security *events* broadly, with field allowlists and redaction at the source. Define retention per stream (security logs long enough for investigations, ~90 days hot, then archive). PII-bearing streams follow privacy retention. |
| Pseudonymization as anonymization | Common practice. RSE: obfuscated unique IDs are a red flag (Netflix). | Treat pseudonymized data as personal data. Real anonymization needs k ≥ 50 buckets or differential privacy, reviewed by privacy experts. |
| Consent as the legal basis | Common practice. DDIA ch. 12: consent is rarely meaningful. | Minimize regardless of consent. Consent never justifies collection without a purpose. |
