# Security review method

How to review a design, a diff or a codebase for security; how to rate and write findings; what to do after a fix; and the what and when of SAST, DAST, fuzzing, pen tests and bug bounties. General PR review etiquette and the review process are owned by **code-review** (which calls this skill for deep security passes). Test design is owned by **testing**; this file keeps the security testing strategy.

Format: **Rule** → *Why* →. Quotes are verbatim; *(digest)* marks quotes taken from a Notion digest of the book.

Contents: 1. Stance · 2. Design review (SDR) · 3. Code review · 4. Rating findings · 5. Writing findings · 6. After a fix · 7. Security testing strategy · 8. External audits and bounties · 9. Disagreements

## 1. Stance

- **Know the system; review what you understand.** "You will almost certainly do a better SDR on the software systems that you work with and know well than someone with more security experience who is unfamiliar" *(digest)*. The designer keeps responsibility; the reviewer "shouldn't pontificate" *(digest)*.
- **Vulnerabilities are bugs; fixing beats proving harmless.** "it's almost always easier to just fix a bug than to investigate and prove that it's harmless" *(digest)*; "just because you can't see how to exploit a bug, that by no means proves that a determined attacker won't" *(digest)*.
- **Small flaws chain.** Attackers "combine two tiny flaws... to produce a major attack" *(digest)*; "Many successful real-world attacks result from chaining together multiple vulnerabilities" *(digest)*.
- **No theater, no dogma.** Don't demand seven deadbolts or encryption of data already on HTTPS; don't nitpick; don't block on theoretical issues ("take care to not be the person in your organization that 'cries wolf'").
- **Security is a team concern.** Consultants "should supplement solid in-house security understanding" *(digest)*; "A security strategy that isn't owned by the engineering teams won't survive for long" *(digest)*.

## 2. Design review (SDR)

- **When**: the design is stable, after the functional review, before it's finalized; do it separately from the functional review ("I strongly recommend against trying to handle security as part of the functional review" *(digest)*). Complex designs get a preliminary SDR too. Review updates as deltas: "Underestimating the impact of a 'simple change' is a common invitation to a security disaster" *(digest)*.
- **Six stages**: study, inquire, identify, collaborate, write, follow up; spread over days ("sleep on it").
- **Inquire**: fix doc gaps. "store customer data securely" without specifics is a "big red flag"; "Blanket statements without specifics almost always betray naivety" *(digest)*. "Ask members of the team what they worry about most" *(digest)*.
- **Identify**: C-I-A, authN/authZ/audit, assets, attack surfaces, trust boundaries; "Work inward from the most exposed attack surfaces toward the most valuable assets" *(digest)*. Check interfaces, storage, communications, explicit assumptions, scope (backups fall through cracks), and the essential threat model. Use `threat-modeling.md` and `checklists/threat-model-review.md`.
- **Flag reinvented security mechanisms** (point to standard libraries) and **redundant ones** (theater).
- **Privacy pass**: walk the privacy policy passages that apply and get privacy/legal sign-off.
- **Collaborate**: argue with scenarios, offer more than one solution, "Accept that the designer gets the last word" *(digest)*, and don't surprise them with "a 97-bullet-point email" *(digest)*.
- **Escalate properly.** Minor: a "Recommendations Declined" section with consequences. Major: a joint memo with both positions, common ground, outcomes and costs, sent to management. Ask "if we changed our minds after release, how much harder would the change be".

## 3. Code review

- **Second pass with the security hat.** Check untrusted-input handling, validation robustness, confused deputy, and whether security tests exist. "if you hypothesize that certain inputs might be problematic, write a security test case and see what happens, rather than guessing" *(digest)*. Skip clearly non-security changes.
- **Map the attack surface from code**: routes (including framework magic such as inherited routes and `redirect:` prefixes), listeners (`INADDR_ANY`), IPC, file formats, outbound HTTP, hidden surfaces (WebSocket, localhost OAuth callbacks, autoupdate, debug endpoints). New features mean "rushed or less hardened code" *(digest)*; old ones mean unmaintained code.
- **Review sink-to-source in large codebases; source-to-sink for a small new entry point.** Source-first explodes into "exponentially branching paths of tainted variables that are impossible to follow" *(digest)*. Pick sinks from banned APIs (`strcpy`, `sprintf`, `system`, `eval`, string-built SQL, `pickle`), heavily reused wrappers, and framework escape hatches.
- **Filter mechanically, then prove reachability twice.** Drop calls with a constant or `sizeof(dest)` length (237 `memcpy` hits cut to under a quarter). Then prove the sink is reachable from input with each gate noted, *and* that the source is reachable by an attacker: "simply discovering a path from sink to source is insufficient to confirm an exploitable vulnerability" *(digest)*.
- **Know each sink's failure modes per argument** (`memcpy`: null, overflow on `n` > dest, info leak on `n` > src, overlap).
- **Confirm dynamically when cheap.** Canary strings show where input lands (logs, child-process arguments); coverage shows what your inputs actually reach.
- **Look for absences.** Confirmation bias hides missing checks in big methods (`addItem(String, int)` missed the ISBN checksum and negative quantity). Watch for inconsistent duplicates of the same rule, debug toggles, and tests that only cover the good case.
- **Checklist-driven pass**: `checklists/security-review.md`. Prune items that never find anything.
- **Configuration is code.** Hot spots: security headers, CSRF, output encoding, TLS, parser behavior, authentication on/off, enabled HTTP methods, defaults ("a later release of the framework might change the defaults"). Watch for "Integer values, magic strings, and negating statements".

## 4. Rating findings

- **Cross a security boundary or it's a bug.** "If a weakness exists in the system without there being some means of exploiting it, it's a bug rather than a vulnerability" *(digest)*. If the precondition already grants the impact (superuser needed to DoS a DB the superuser controls), downgrade it to hardening.
- **Severity = sink impact × source exposure** (internet → LAN → local → admin-only), stated in C/I/A terms. Report CVSS or the org metric for communication: "CVSS does not measure risk but severity". Score each exploitation path separately.
- **No exploit required.** A PoC is the strongest case but rarely necessary; failing to exploit ≠ not exploitable; write a regression test that triggers the bug. In internal reviews, file a clearly reachable tainted sink as "unconfirmed" rather than dropping it.
- **DREAD dimensions as prompts, not sums.** Damage, Reproducibility, Exploitability, Affected users, Discoverability as T-shirt sizes; "discourage adding up the five scores" *(digest)*; on discoverability, "if you've thought of this, then it's best to assume others will too" *(digest)*.
- **Triage policy**: "'just fix it' is a great standing policy" *(digest)*. Fix bugs near privileged code or assets, chain candidates and toss-ups; defer only isolated, verified-harmless ones; assign investigation instead of debating hypotheticals. Fragility near critical assets gets fixed aggressively (vulnerability chains).
- **Remediation SLOs per severity**; "no time" is not an exception.
- **Don't inflate.** An exaggerated CVE made node-ip's maintainer archive the repo; inflation costs trust. "not all buffer overflows are exploitable, and the impact might simply be a crash" *(digest)*.
- **Severity labels used in this skill**: *Critical* (remote, unauthenticated, high impact, e.g. SQLi on a public endpoint, auth bypass, RCE, secret in a public repo; also a flaw behind a login that anyone can get by signing up, when it exposes many customers' data); *High* (authenticated or adjacent-network, or high impact with conditions: IDOR on PII, a leak between customer companies, SSRF to metadata behind a login); *Medium* (needs unusual preconditions or limited impact); *Low* (defense in depth, hardening); *Info* (no exploit path; note only). Each label carries its exploitability + impact reasoning.

## 5. Writing findings

- **Overall appraisal first**, in one line: secure as is / secure with suggestions / concerns + recommendations, plus the standard you hold it to. A minimal report is still substantive ("Looks good!" isn't): cite the features security depends on.
- **Rank Must / Ought / Should**; give ink proportional to priority; organize around design changes.
- **Each finding**: ID; title (component + bug class + impact); severity with exploitability and impact; a **fully descriptive attack scenario** (the steps, not jargon); evidence (file:line, request, config); root cause (exact lines and the variable that needed handling, which "helps them find other variants" *(digest)*); fix in developer language with a code sketch; variant search; regression test; references. Template: `templates/security-finding.md`.
- **Write for the reader.** Business language for non-security readers (stored XSS in Comments steals session IDs) rather than "you have a cross-site scripting flaw" or a bare CVSS vector. State assumptions. "believable and achievable attack scenarios".
- **Example of a good finding sentence**: "The monitoring API should not be exposed publicly because it discloses our website's levels of use... I recommend requiring an access key" *(digest)*.
- **Have someone without your context reproduce from the report.**

## 6. After a fix

- **Hunt the class, not the instance.** "If a developer made a mistake that caused a vulnerability, they likely made that mistake elsewhere in the codebase, too" *(digest)*. Pen-test response levels: fixing only the listed bugs is level 1 (testers find some of each kind); **level 2 = find similar bugs (grep, add to the pipeline); level 3 = systemic learning** (retro, update checklists and pipeline).
- **Report variants, don't fix them unasked.** When the request names one finding, fix that one and list the variants with location and severity, then offer to fix them. Include a variant in the same change only if asked or if it shares the same few lines. Small security PRs are easier to review and roll back.
- **A security fix PR is complete only with**: root cause; a variant rule (Semgrep/CodeQL, exact → general) run over the repo, with its blind spots reported; a regression test that generalizes beyond the exact exploit (Bobby Tables variants); the rule kept in CI as a guardrail. Probe for similar bugs *before* release ("releasing a fix will be a big clue" *(digest)*).
- **Check the patch is complete.** Insufficient patches and regressions happen (iOS 12.4 reintroduced a bug fixed in 12.3).
- **Tool-ify each new bug class** (lint rule, compiler warning, banned API).
- **Release notes that help defenders**: dates, how it was introduced, the similar-flaw search, regression prevention, not "A logic issue was addressed with improved restrictions" *(digest)*. Disclosure process → open-source.

## 7. Security testing strategy (what and when)

- **Test what must *not* happen.** "The most important security tests often check for actions such as denying access, rejecting input, or failing" *(digest)*. Write them "when you write other unit tests, not as a reaction to finding vulnerabilities" *(digest)*. Use the four input types: normal, boundary, invalid, extreme (10K–40M chars). GotoFail passed functional tests; only mutation of each signed field caught it.
- **Test-driven security baseline in CI**: small specific controls ("enforce HTTPS with ciphers X, Y, and Z on all traffic"), tests written first, ownership handed to the teams; examples include headers, TLS level, SSH config and DB grants.
- **SAST**: CodeQL for scheduled deep inter-file taint, Semgrep for fast per-PR custom and banned-pattern rules; taint tracking, not plain data flow, for injection; every hit needs triage in context; it needs people who can code or it floods teams with false positives.
- **DAST**: a ZAP baseline in CI on every PR (< 1 min); deep scans offline; "alerts aren't the same as vulnerabilities" *(digest)*; scanners can't know which pages need auth and stop at the login page; passive mode via a proxy for SPAs. Never run active scans against production without permission.
- **Fuzzing**: for any parser of untrusted input, start cheap ("Some fuzzing is better than no fuzzing at all." *(digest)*: radamsa, `go test -fuzz`), then a coverage-guided harness around the parse function with ASan; seed every format variant and minimize; patch out CRCs but never bounds checks; confirm crashes on the release build; run long campaigns off-PR, since a 10-min CI fuzz is a smoke test. *Already in OSS-Fuzz* isn't proof of safety (libxls crashed in minutes). Give QA the parser spec. Harness code → testing.
- **Property and differential fuzzing for validators**: assert "validator accepts ⇒ parsed host matches".
- **Dependency, secret, image and cloud-config scanning** in the pipeline: see `supply-chain-and-dependencies.md` and `containers-and-kubernetes.md`. Cloud: Trusted Advisor, ScoutSuite, custom org rules.
- **Availability and threshold tests**: nonlinear inputs, resource growth (N vs N+1), counters near INT_MAX, certificate expiry.
- **Leak test**: a distinctive fake password, then grep all outputs.
- **Authorization tests** for every role × object × action, including toggles.

## 8. External audits and bounties

- **Pen tests complement design, they don't replace it.** Good design "isn't a substitute for pen tests". Include business-rule abuse. Run them after new features, API changes and integrations, then turn findings into pipeline tests and share them with the team.
- **Scope tightly** in the RFP: "Broad audits end up consuming time and resources and yield poor results" *(digest)*. List in-scope infrastructure, source location, addresses and explicit exclusions. The SOW lists deliverables; accepting the report ends the contract. Prefer guided white-box audits for internal services. Make teams check their own services for similar findings.
- **Bug bounty only with triage capacity and a baseline**; start with a `security.txt`/VDP intake; publish payouts; respond fast. "Make sure you understand what it means to run a bug bounty program before you announce a challenge". Program operation → open-source/devops-sre.
- **Assess what you buy**: scoped product assessments and fuzzing of vendor parsers.

## 9. Disagreements

| Debate | Positions | Apply |
|---|---|---|
| PoC before filing | D0 (external research): PoC‖GTFO. DSS ch. 13: PoC rarely necessary. | Internally: file reachable tainted sinks as "unconfirmed" with a triggering test. Externally (bounties, vendors): include a minimal reproduction. |
| Fuzz early vs later | D0: quick fuzzing first. SDO ch. 12: cover the easier tests first. | For untrusted-input parsers, a zero-setup fuzz loop *is* the easy test. Invest in harnesses after the basics. |
| Security in the functional review | Common practice merges them. DSS ch. 7: separate SDR. | Separate pass for sensitive designs; the merged review is acceptable for small changes with no new attack surface. |
| Bug bounty "no downside" | SDO ch. 12 claims there's no downside. SbD ch. 14 and SDO's own Mozilla numbers show the triage cost. | VDP first; bounty once triage capacity exists. |
