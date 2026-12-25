# Threat modeling

Find design flaws before they become vulnerabilities: model the system, find what can go wrong, decide what to do, check the result. Rapid risk assessment and finding severity also live here. Turning findings into a review report is in `security-review-method.md`. Privacy threat categories (LINDDUN, minimization) are in `data-privacy-and-logging.md`. Incident response process is owned by **devops-sre** (`references/incident-response-and-postmortems.md` §8).

Format: **Rule** → *Why* (a concrete failure) →. Quotes are verbatim; *(digest)* marks quotes taken from a Notion digest of the book.

Contents: 1. When and how much · 2. Model the system · 3. Find threats · 4. Rank and decide · 5. Continuous threat modeling · 6. Output and follow-up · 7. Disagreements

## 1. When and how much

- **Threat-model at design time, then for every change that moves the attack surface.** "The key objective of threat modeling is to identify flaws so they become findings (issues that you can address) and not vulnerabilities (issues that can be exploited)". *Why:* by-design flaws are "nearly impossible to fix after the fact without breaking compatibility" *(digest)*; a design-time fix is a doc edit, while a post-release fix is a breaking migration.
- **Start left, not too early and not too late.** Too early means churn; "too late, the design will be fixed... a documentation exercise rather than an analysis".
- **Not for compliance.** "An empty exercise that aims only at putting the check mark in the compliance list will lead you to more frustration". *Why:* a checkbox model finds nothing and teaches the team that threat modeling is waste.
- **Perfection isn't the goal.** "Perfection and completeness are not goals of this exercise"; an initial model beats none; "Today's threat model needs to be better than yesterday's". First pass: "biggest and most likely threats to the high-value assets only" *(digest)*, then widen until the remaining risk is acceptable.
- **Use the four questions.** What are we working on? What can go wrong? What are we going to do about it? Did we do a good job? "a good threat model is one that produces valid findings": timely, relevant, actionable.
- **Look holistically.** Modeling one or two services in isolation gives "a false sense of security" *(digest)*; "threat models are not additive", so gluing per-element models together loses cross-component threats (the insurance-letter flaw spanned three domains that were each correct).
- **Pick a method by team maturity.** No method is best. Teams with no security knowledge need educational, low-hanging-fruit methods (STRIDE whiteboard, card games). Teams with a champion use structured, guided ones (STRIDE per element, PASTA for risk-heavy orgs). Mature teams use documentation-oriented CTM.
- **Classify the threat model as sensitive.** "a complete threat model needs to be classified as sensitive and treated accordingly... since it contains practical blueprints about how to attack the system".

## 2. Model the system

- **Draw a DFD for relationships and a sequence diagram for ordering.** "use DFDs to describe relationships between objects, and use sequence diagrams to describe ordering of operations". Sequence diagrams find what DFDs can't: business-logic and protocol flaws, missing exception handling, inconsistent or suppressed controls, races including TOCTOU. Good subjects are login and authorization flows.
- **Granularity: Goldilocks.** "Completing the process quickly with little to show for it is a sure sign of insufficient granularity, just as making little headway after hours of work indicates your model may be too granular" *(digest)*. Internet → server → DB is too coarse. Group data assets and show processes, privileges, caches and channels.
- **Annotate elements with security metadata.** Record privilege level ("always root, or setuid'd"), language (C/C++ means memory-safety risk), signing, compiler hardening flags, and whether a component is production or dev-only. Watch for **test modules/APIs open in staging that remain open in production** after the module is removed. Annotate data stores with classification and **replication/backup** ("copied to another place for safety, but with potentially reduced security and access controls"). Annotate flows with protocol, auth, data sensitivity and **who initiates**.
- **Put access controls on endpoints, not flows.** "Be careful expressing authentication or other security controls on the data flow itself": the endpoint enforces them. "an open listening endpoint on a service can be a major source of architectural risk".
- **Mark trust boundaries.** Inside a boundary, everything trusts everything symmetrically; asymmetric trust gets annotated on the flow. Authenticated users are trusted for their own data only, "very much untrusted beyond that, since anyone can typically create a login" *(digest)*. A flow takes "the most restrictive classification of the data going through" it.
- **Semantic boundaries are trust boundaries too.** "When data crosses a boundary, it implicitly accepts the semantics of the receiving context... every time no action is taken, a potential security vulnerability opens". Example: a bank's *payment registered* was mapped to *payment received*, and the policy system issued cover for an unpaid policy.
- **Model "what is", not "what should be".** Question marks beat known inaccuracies ("Loose ends are OK"). The model is done when the team agrees it represents the system.
- **DFD checklist** (12 items): whole system incl. deployment; labeled components; flow directions; main actions; protocols; trust boundaries and networks; data types in L1; personas and their access; each authentication step; each authorization step; order of actions; crown jewels.

## 3. Find threats

- **Use STRIDE as a prompt, not a method.** "STRIDE is simply a taxonomy of threats... not a methodology" *(digest)*, from its co-author. Spoofing → authN; Tampering → integrity (MAC, mTLS); Repudiation → logging on a separate system; Information disclosure → encryption, minimization; DoS → rate limits, quotas; Elevation of privilege → least privilege, input validation, parameterized queries. Warm-up: write the six letters on a whiteboard and brainstorm without judging.
- **Find one instance → hunt the class.** "To think otherwise would be a grave mistake". *Why:* testers and threat modelers find some of each kind, rarely all.
- **Usual suspects** (immediate red flags): non-secure protocols (http, ftp, telnet, SNMPv1, SSLv3) carrying assets; a process or store without authentication; missing or flat authorization ("having a weak authorization model means effectively any account will do"); no security-event logging; sensitive assets in plain text; no integrity controls; wrong crypto (hashing what must be recovered, key stored with the data, non-CSPRNG, homegrown algorithms); flows crossing trust boundaries.
- **Work inward from exposed surfaces toward valuable assets.** Anonymous internet entry points come first, then trust boundaries that guard valuable resources. An intranet is still an attack surface "with reduced risk".
- **Include abuse of legitimate features.** These are no-bug threats: −1 book in an order credits the attacker; free-cancellation hotels let a competitor reserve and cancel every room; Lyft vs Uber 5,000 fake rides. "there's no difference between benevolent and malevolent use of domain rules—it's only the intent that differs".
- **Include abusers of other users.** Assume "that some of your users, today, are experiencing abuse". Abuser test: "Can a person with malicious intent harm other people by abusing your product?" Survivor test: can a harmed user block it? Examples: an ex-partner on a shared phone plan disabled the victim's line; location sharing must be off by default and not silently enabled by another user.
- **Include safety and availability effects of controls.** A fingerprint lock on a crash cart failed for bloody gloved hands. Life-critical flows need audited break-glass access.
- **Attack trees for attacker goals.** Root = goal, children = actions with cost/difficulty. "an exhaustive list of possibilities is better than a partial list of feasibilities" while brainstorming; prune by feasibility later.
- **Use leading questions, not "think like a hacker".** Telling novices to think like a hacker is "as useful as telling a novice cook to think like a Michelin chef". Use the subject list in `checklists/threat-model-review.md`.
- **Don't cry wolf.** Implementation flaws (which 3 of 200 C calls overflow) aren't threat-model findings; "focus on actionable and defensible results".
- **Threat libraries are a floor.** Relying only on CAPEC/ATT&CK catalogs is "threat modeling via rearview analysis".

## 4. Rank and decide

- **Severity ≠ risk.** "CVSS does not measure risk but severity... a very imperfect way to manage risk". Risk = value × likelihood; means + opportunity + motive. Score each exploitation path separately: the same MQTT flaw is CVSS 8.8 from the subnet and 8.0 from a cloud account.
- **Size assets with T-shirts and defend Large first.** "avoid attempting to assign dollar values" *(digest)*. "defend all Large assets before spending any time on these [Small]" *(digest)*. Customer data protection "should arguably exceed that of the company's own" *(digest)*.
- **Four responses:** mitigate, remove the asset, transfer, or accept "once it is well understood" *(digest)*. Partial mitigation makes a threat less likely, less severe, undoable or obvious. Removing an insecure legacy feature eliminates the risk.
- **Mitigate the most impactful and easiest first**, "working up to the point of diminishing returns" *(digest)*. Do cheap protections opportunistically.
- **Don't stack seven deadbolts.** "Overuse can be counterproductive" *(digest)*; defense-in-depth layers must be independent and different. Code that duplicates the same check adds little. "defense in depth does not always mean defense at all costs".
- **Rapid Risk Assessment for a service** (1 hour, security + owner + engineers): elevator pitch → data dictionary with classification → 3×3 table (C/I/A × reputation/productivity/finances), one likelihood per row, impact × likelihood → risk → recommendations. "It shouldn't take more than 20 minutes for an assessment team to fill up these three tables" *(digest)*; longer means split the scope. Ask "What would happen if the database of the invoicer leaks, and all its content ends up on Twitter?" *(digest)*.
- **Classification: four levels.** Public, Staff Confidential, Workgroup Confidential, Specific Individuals Only. An even number forces a choice. Credentials and config are Workgroup Confidential.
- **Impact scales are company-specific.** Example: financial LOW < $100k, MEDIUM ≤ $1M, HIGH ≤ $10M, MAXIMUM > $10M (ask the CFO); reputation by press coverage; productivity by duration × share of the workforce blocked.
- **Trust zones by data sensitivity.** A service runs in the zone of the most sensitive data it touches; lower zones can't reach into higher ones; the secret zone is zero trust. *Why:* this spends zero-trust cost where the data justifies it.

## 5. Continuous threat modeling (CTM)

- **Baseline once, then "Threat Model Every Story".** Of hundreds of daily changes, only a few are "security notable events" (attack surface, posture or secure configuration changes). Catch them at the story.
- **Labels and a curator.** A developer tags a story `potential-tm-update` when it changes the threat model or produces outputs others consume. The curator promotes it to `security-tm` (a tracked finding), or resolves it as a doc change or a new QA test.
- **Secure Developer Checklist (if this, then that).** It is meant to become muscle memory. Highlights: new sensitive-object functionality → authN, least-privilege authZ, **account for client-bypass vectors**; new crypto → approved toolkit, no hardwired keys; third-party component → threat-model it, "Don't ship your product if it has unaddressed critical or high vulnerabilities in your third-party components"; uncontrolled input → server-side validation even if client-side, context encoding, give QA the parser spec for fuzzing; web → POST for sensitive args, session fixation defenses, identifiers from a CSPRNG with ≥ 256 bits; transmitted data → MAC with timestamp/nonce against replay; CLI/system command → no eval/exec injection, canonical paths, `yaml.safe_load`; destructive capability → out-of-band 2FA + logged requester; log entry → no passwords/cookies, signed entries if possible.
- **Automation helps but needs experts.** Threat-model-as-code (pytm, Threagile) is versioned and re-runs rules on new intel. Annotations in code (Threatspec) shift right, "which is in the wrong direction". GIGO applies to both, and pytm's own `eval()` of threat files is attack surface.

## 6. Output and follow-up

- **Finding format**: unique ID, **fully descriptive attack scenario** (split if ambiguous), severity in the org-wide metric ("it is crucial that all threat modeling efforts in an organization use the same method"), mitigation. Template: `templates/threat-model.md`.
- **Accepted risk in writing, with reasoning and an invalidating condition.** "Unencrypted data on the wire... acceptable because the datacenter is physically secured... If the system moves to a third-party datacenter we should revisit" *(digest)*. The service owner accepts it, in the tracker.
- **Remediation SLOs per severity, no "no time" exceptions.** "For every given criticality rank, set a policy, or a service-level objective, for the time allowed". A valid exception is a core design flaw that needs rework, with interim "bumps in the road"; "we don't have the time right now" is not valid: "Otherwise, you are just creating documented security debt".
- **Track findings like features** and mine them for patterns: many authorization findings → centralize authorization decisions.
- **Revisit** at least yearly and on every architecture change; feed pen-test, bug-bounty and incident findings back into the model.
- **Make it an action plan with owners**, "Otherwise, the workshop will just be an interesting exercise."

## 7. Disagreements

| Debate | Positions | Apply |
|---|---|---|
| Numeric risk scores | DSS: T-shirt sizes, "I do not recommend assigning a numerical score" *(digest)*, no DREAD sums. TM intro presents DREAD sums and FAIR. SDO: DREAD "may not always work at a mathematical level" *(digest)* but drives discussion. | Report CVSS (or the org metric) for severity, with a short exploitability + impact rationale. Rank qualitatively inside one system. Use quantitative FAIR only with specialists, for executive decisions. Never sum DREAD. |
| "Think like a hacker" | DSS ch. 2 adopts the adversarial view (attackers go for the weakest link). TM ch. 5 calls it useless for novices. | Novices get leading questions and checklists. Experienced reviewers add the attacker view (attack trees, chains). |
| Security features off by default | TM fn 26 allows default-off for usability. DSS: Secure by Default, "never configure an insecure state with the intention of making it secure later" *(digest)*. | Default-on for anything protecting other users or data. Default-off only for non-critical hardening, with the risk explained next to the toggle. |
| Hard shell vs zero trust | DSS ch. 6: a protective shell is fine if no path bypasses it. BM, ASiA ch. 10: assume compromise, authenticate internal calls. | Use zero trust for sensitive zones and any service an SSRF could reach. Accept a shell only where every path is enforced and the data is low value (BM trust spectrum). |
