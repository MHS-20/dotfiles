# Supply chain and dependencies

Everything you didn't write but ship or run: dependencies, build systems, CI/CD, artifact registries, signing, SBOMs, vendors. Consumer-side vetting, CVE triage, provenance and pipeline hardening live here. CI mechanics and deploy strategy are owned by **devops-sre** (`references/ci-cd-pipelines.md`, `deployment-strategies-and-release-safety.md`); publishing your own library and handling disclosures as a maintainer by **open-source**; dependency coupling style by **code-quality**. License compliance is a note here; legal decides.

Format: **Rule** → *Why* → [source]. Quotes are verbatim; *(digest)* marks quotes taken from a Notion digest of the book.

Contents: 1. Threat model · 2. Choosing and admitting dependencies · 3. Pinning, registries, dependency confusion · 4. CVE triage and patching · 5. Build integrity and provenance · 6. Signing and verification · 7. CI/CD and source control hardening · 8. SBOM and VEX · 9. Vendors and commercial software · 10. Disagreements and gaps

## 1. Threat model

- **Assume upstream compromise: when, not if.** SolarWinds Orion went undetected from October 2019 to December 2020 with 18,000 customers exposed. 3CX was trojanized through its build environment, which was itself breached via another compromised package on a developer machine (a cascading attack). [SSCS ch. 1, p. 4; ch. 3, pp. 42–43]
- **Every dependency is a trust decision in its maintainers and in everything they trust.** "You must trust not only the component's source, but everything the source trusts as well" *(digest)*. Minimize trusted parties. [DSS ch. 13 §Dependencies; ch. 1 §Trust]
- **Attackers target your soft dependencies, not your hardened code.** A Netatalk RCE hit multiple NAS vendors; the liblzma backdoor; "No organization is immune to supply chain risk from third-party code and libraries" *(digest)*. Spend some review and fuzzing on the critical parsers you depend on. [D0 ch. 0; ch. 10 §In the Software Development Life Cycle]
- **The pipeline is production.** "Compromising a CI/CD pipeline can grant an attacker full control over the software that runs in production" *(digest)*. CCleaner and ASUS ShadowHammer injected malware in build systems before compilation. [SDO ch. 1 §1.3.1; SSCS ch. 5, pp. 85–86]
- **Dev tools and plugins are supply chain.** A fake Xcode (XcodeGhost) infected 4,000+ apps; Octopus Scanner backdoored NetBeans projects; Jenkins disclosed 29 plugin zero-days. "You must consider all development tools, especially open source and public domain tools, at risk for software supply chain attacks". [SSCS ch. 3, pp. 44–45; ch. 5, p. 79]
- **Unpatchable components are permanent liabilities.** "Any component in a system that you cannot patch will eventually become a permanent liability" *(digest)*. [DSS ch. 4 §Unpatchable Components]
- **AI-generated code is untrusted third-party code**: review and test it, and check license and IP terms. Studies found many vulnerable suggestions (one 2021 Copilot study found about 40% in CWE-prone scenarios, which is not a general rate). [SSCS ch. 5, pp. 77–78]

## 2. Choosing and admitting dependencies

- **Vet before adoption.** Use legitimate registries only; check maintainers, contributors, update cadence, tests, compatibility promise, popularity, how long you'll depend on it, and who will upgrade it. Code copied from GitHub or Stack Overflow "may contain back doors". Tools: OpenSSF Scorecard, the Concise Guide for Evaluating OSS, S2C2F. [SSCS ch. 5, pp. 74–75; SEG ch. 21, pp. 436–437]
- **Trivial dependencies cost more than they save.** `is-odd`-style packages: "depend on a certain concrete version to avoid hijacking", or inline the code. [CCC ch. 25]
- **Popular ≠ safe; scanners miss things.** Log4Shell sat in a heavily reviewed library since 2013; SCA misses unrecognized libraries; difficulty of finding a bug ≠ its criticality. [SSCS ch. 5, pp. 74, 80; D0 ch. 0 §Code Review]
- **Single-maintainer and abandoned projects.** At EOL, "your organization must take responsibility for fixing any publicly known vulnerabilities in the open source code within your software, or it should remove that open source". Ownership rot at Google: both third_party OWNERS left, and a forced security upgrade later spanned years of releases. Flag bus-factor-1 dependencies on critical paths. [SSCS ch. 5, p. 75; SEG ch. 21, pp. 437–438]
- **Forks and vendored copies inherit unpatched bugs.** An RCE fixed in LibreOffice remained in OpenOffice; every fork multiplies security patching. Check your copy when a sibling ships a fix. [D0 ch. 0; SEG ch. 22]
- **Typosquatting** ("similar names to well-known ones" *(digest)*): verify exact names and publishers. [DSS ch. 13 §Dependencies]
- **Two reviewers when adding OSS; peer review before anything enters the build.** It "would take collusion to insert malicious code". [SSCS ch. 5, pp. 80–82]
- **Choose components you can update quickly.** "Don't tempt fate by using anything you are not confident you can update quickly" *(digest)*. Prefer vendors with a track record of fast fixes and no logging of content. [DSS ch. 4; ch. 13 §Choosing Secure Components]
- **Licenses**: review all OSS and commercial licenses, watching for extra conditions on standard text. Vendored or bundled dependencies bring their licenses with them. [SSCS ch. 5, pp. 75–76]

## 3. Pinning, registries, dependency confusion

- **Pin exact versions with lockfiles and integrity hashes; review lockfile diffs.** *Why:* an unpinned or floating version pulls whatever was published last, including a hijacked release. (The books give the principle; hash-locking mechanics come from ecosystem docs.) [SDO ch. 3 §3.4; CCC ch. 25]
- **Host dependencies internally; quarantine new ones and updates.** "Internally host all code packages and library dependencies"; inspect before promoting, and store them "as if they were proprietary code". [SSCS ch. 5, pp. 84–85]
- **Dependency confusion**: a public package with your internal name and a higher version wins. PyTorch nightly's malicious `torchtriton` "had a higher version number, it had replaced the legitimate version for nearly a week". Fixes (beyond the book): scoped or namespaced internal packages, a single proxied registry with no public fallback for internal names, reserving your internal names publicly, and pins plus hashes. [SSCS ch. 5, p. 84]
- **Treat every update as possibly compromised.** "assume the artifact is compromised and perform the same due diligence as the first time". Phished PyPI maintainers led to ~700,000 downloads of compromised packages. → Apply: proportionate effort (see §10). [SSCS ch. 5, p. 84]
- **Never `curl | bash` an unpinned script in CI.** Codecov's Bash Uploader was modified for two months until a customer "noticed the hash of the Bash Uploader script did not match the hash listed on Codecov's GitHub", and CI secrets were exfiltrated. Pin by hash and verify. [SSCS ch. 5, p. 88]

## 4. CVE triage and patching

- **Prioritize by exploitation**: CISA KEV first, then critical/high CVSS, refined with SSVC and EPSS. "I encourage you to begin with remediating KEVs first, and then the critical and high CVSS vulnerabilities". Scanner volume isn't risk reduction: "most are ineffective in determining if the vulnerability can be exploited". [SSCS ch. 4, pp. 60–61]
- **Read the advisory's precondition against your usage.** "not all vulnerabilities have CVEs, nor are all CVEs actual vulnerabilities" *(digest)*. Backported distro patches keep the old version number, so don't judge by version string alone. [D0 ch. 0 §CVE Records; SSCS ch. 5, pp. 76–77; ch. 8, p. 136]
- **Patch fast; attackers diff patches.** "it's usually easier to patch diff a known vulnerability" *(digest)*. Equifax 2017: a Struts fix existed months earlier; 160M people affected, a $700M settlement. Akamai saw millions of Log4j attempts per hour within two weeks. Baselines: patch within 30 days ("Systems and applications must be patched to the latest available version within 30 days" *(digest)*); supplier norm 30 days critical / 90 days high; KEV beats the generic SLA. [D0 ch. 3; BM ch. 11 §Patching; SSCS ch. 3, p. 48; ch. 9, p. 161; SDO ch. 1]
- **Automate the update flow.** Fail CI when dependency updates are pending; use bot PRs (Dependabot/Renovate) for repos without regular commits; run vulnerability scanners in CI (npm audit, OWASP Dependency-Check, Snyk, GitHub scanning); "Any unexpected results from a test run should fail and cause the delivery pipeline to be stopped". [SDO ch. 3 §3.4; SMT ch. 9, pp. 256–257; SbD ch. 8, p. 212; BM ch. 11 §Patching]
- **Have a process before the next Log4j.** "Set up a process for how to prioritize and distribute work when vulnerabilities are discovered. Doing this beforehand will save you headaches". Aggregate across services (OWASP Dependency-Track). [SbD ch. 14, pp. 346–347]
- **Repair = rebuild, not patch in place.** Build a new known-good image and repave within hours. Containers unchanged for six months miss six months of OS patches, so rebuild regularly. [SbD ch. 10, p. 276; BM ch. 11 §Patching]
- **Don't ship with unaddressed critical or high vulnerabilities in third-party components.** [TM ch. 5, p. 154]

## 5. Build integrity and provenance

- **Build integrity comes before signing.** At SolarWinds a malicious library was injected during the build and then legitimately signed: "a sophisticated software supply chain compromise that Google's SLSA framework could not have prevented unless implemented at the highest security level". Signing a compromised build authenticates the malware. [SSCS ch. 5, p. 83]
- **Ephemeral, hermetic, reproducible builds.** "A build or CI/CD process cannot prove its integrity if it is not repeatable, reproducible, and has an attestation from the software publisher". Build environments exist only for the build; there is no network during build steps; per-step hashes are stored separately and compared; no MD5/SHA-1 for integrity. [SSCS ch. 5, pp. 84–86]
- **Provenance**: "the verifiable information of where, when, and how the software artifact was produced". SLSA Build track (provenance → signed provenance → hardened builder); in-toto layouts plus signed link metadata catch steps that were skipped or done by someone else; verify provenance at deploy or admission, not just generate it. For OSS, provenance "may not exist or it may be false", so still inspect. [SSCS ch. 5, pp. 81–83; ch. 8, pp. 143–144]
- **Lock down build access.** Least privilege and MFA, periodic review of accounts and keys, "severely limiting the capability to check in artifacts, access the build process, and execute the build or deployment". Log every event. [SSCS ch. 5, pp. 82, 85]
- **Separation of duties for release.** Developers write to the release repository, ops only read; no "cowboy" pushes. Separate dev from production (developers get no production data; ops get no write access to source). [DSS ch. 13 §Releasing the Product, §Maintaining a Secure Development Environment]
- **Everything as code except secrets, with no direct changes to production** (immutable infrastructure, drift detection). [SSCS ch. 6, pp. 102–106]
- **Threat-model the dev environment** (source code as the asset): update dev machines, secure build and release machines, guard code-signing keys, audit commits for anomalies. [DSS ch. 13 §Maintaining a Secure Development Environment; SSCS ch. 3, pp. 40–47]

## 6. Signing and verification

- **Sign code, scripts, images and firmware; protect the signing keys.** Stolen Nvidia keys signed Windows malware. Comm100's installer shipped malware while signed: "the signature only assures the integrity of the bits against tampering" *(digest)*, not trustworthiness. [SSCS ch. 5, pp. 86–87; ch. 3, pp. 49–50; DSS ch. 14 §Improving Software Authenticity]
- **Verify at every hop**, or spot-check and fully verify at the final location; authenticate code received from other teams too ("including internal code transfers between departments and workgroups"). [SSCS ch. 5, pp. 87–89; ch. 10, p. 173]
- **Enforce verification at deploy/admission.** Unenforced signing is theater: Docker Content Trust is "disabled on the Docker client side" by default. Sign after QA and verify with keys pre-configured in production. [MSiA ch. 10, p. 241; SDO ch. 6 §6.2.2; CSF]
- **Freshness and rollback protection** (TUF): the timestamp role rejects replay of old, validly signed but vulnerable images. Keep root keys offline. [MSiA ch. 10, pp. 238–244]
- **Tooling has moved on**: Docker Content Trust/Notary v1 are deprecated. Use Sigstore cosign (keyless OIDC certificates + Rekor transparency log) or Notation, with policy-controller/Kyverno verification. The books cover the principles, not these tools' mechanics. [SDO ch. 6; MSiA ch. 10; SSCS ch. 5 (source gap)]

## 7. CI/CD and source control hardening

- **Least-privilege integrations.** CI asked for the broad `repo` write scope when it needed webhooks and deploy keys; delegating users must not be org owners; allowlist third-party OAuth apps; split orgs to isolate sensitive repos. Use one push-only registry user per repository: "Limiting the scope of sensitive credentials will prove useful the day one of these accounts is leaked" *(digest)*. [SDO ch. 6 §6.1.2, §6.2.1]
- **Org hygiene**: minimal owners, org-wide MFA, regular removal of leavers, repo IAM tied to SSO ("I would not allow teams to self-manage the identity and access management (IAM) functions of the code repository"), and monitoring clones for exfiltration volume. [SDO ch. 6 §6.1.1; SSCS ch. 3, pp. 43–44]
- **Branch protection and required reviews**, plus signed commits or tags audited **outside** the pipeline (an admin attacker can disable webhooks). Signing every commit has costs (web editors, outside contributors), so sign tags after review as a fallback. [SDO ch. 6 §6.1.3; SSCS ch. 5, p. 80]
- **Fork PRs must not see secrets.** `print ENV["SUPER_SECRET_ENV_VAR"]` in a fork PR exfiltrates them; crypto-mining PRs abuse runners. Maintainers approve CI for outside contributors; CI platforms hide secret env vars from fork PRs, so keep it that way. Don't run untrusted PR code with write tokens (`pull_request_target`-style triggers) or on persistent self-hosted runners. (Workflow-token specifics are beyond the books.) [HtOS pp. 249–250; SDO ch. 2 §2.4]
- **CI vendors hold all your secrets.** At CircleCI, malware on one engineer's laptop led to theft of customer environment variables, tokens and keys. Prefer short-lived, OIDC-federated cloud credentials over stored keys, scope them per job, and plan mass rotation. [SSCS ch. 7, pp. 117–118]
- **Instance or workload roles instead of static cloud keys** for deployers; an internet-facing deployer gets a narrow custom policy. Authenticate webhooks. [SDO ch. 6 §6.3.1; ch. 4 §4.1.2]
- **Never mount `docker.sock` into CI jobs on production clusters.** Socket access = host root; build on separate machines with daemonless builders. [CSF ch. 9]
- **Secrets scanning** on repos and pre-commit; leaked repos (Toyota, 5 years public with DB credentials; Samsung, 6,695 secrets) mean rotate, then clean history. [SSCS ch. 7, p. 117; BM ch. 11 §Scanning for keys]
- **Feature toggles and pipeline config are security config**: test toggles, review config changes, and fail the build on security-test regressions. [SbD ch. 8, pp. 201–212]

## 8. SBOM and VEX

- **Generate an SBOM per build, at build time; retain production ones.** "The highest-quality SBOMs are generated during the build process when all the components are known". Post-build scanning misses in-house and commercial libraries. Formats: CycloneDX or SPDX. Require PURLs and hashes, not just names. [SSCS ch. 8, pp. 132–135]
- **The SBOM must match the deployed version**: a v9 SBOM for a camera running v5 gives "A false sense of security". Link SBOMs to the asset inventory by digest. [SSCS ch. 8, p. 136]
- **VEX makes SBOMs actionable** (affected / not affected / fixed / under investigation); without a vendor statement, "the organization should assume the product is impacted until confirmed by the vendor". Focus VEX effort on KEV CVEs. [SSCS ch. 8, pp. 129–130, 136]
- **Know what you run, so you can answer "are we affected?"** Log4j location cost was estimated at $33k–$90k per app without an inventory. [SSCS ch. 1, p. 5]

## 9. Vendors and commercial software

- **SOC 2 / ISO 27001 aren't secure-development evidence.** "Be cautious when the response to a request for secure development evidence is an SOC 2 report and ISO 27001 certification since those processes and reports do not assess secure development practices"; "it doesn't matter whether the vendor is ISO 27001 certified" *(digest)*. Ask about SDL, threat models, SCA/SAST/DAST, build evidence and SBOMs, and whether their pen tests cover the dev environment (usually not). [SSCS ch. 9, pp. 154–155; D0 ch. 10]
- **Assess what you buy, especially security products**: scoped assessments plus fuzzing of their parsers; easy findings are a warning sign. [D0 ch. 10 §Through Product Security Assessments]
- **Contracts**: SDL, SBOMs, remediation SLAs (30/90 days) with notification, disclosure, right to audit, breach notification, and **termination terms** (updates, escrow). [SSCS ch. 9, pp. 160–162]
- **Third-party hooks**: a vendor tunnel into the admin interface is an undetectable exfiltration path; limited auto-update hooks may be acceptable. Inventory remote-access tools in production. [DSS ch. 4 §Third-Party Hooks; SSCS ch. 3, p. 52]
- **Security components add attack surface** (antivirus hooks, superuser rights). [DSS ch. 13 §Dependencies]

## 10. Disagreements and gaps

| Debate | Positions | Apply |
|---|---|---|
| Update fast vs vet every update | SDO ch. 3: fail CI when updates are pending. SSCS ch. 5: quarantine and re-vet every update "as the first time". | Automate update PRs, gate them with lockfile diff review, Scorecard/provenance checks and a short cool-down. Full review only for new or high-risk dependencies. KEV fixes go fast-track. |
| Repo IAM ownership | SDO ch. 6: teams self-organize inside a guarded org. SSCS ch. 3: no team-managed repo IAM. | Org membership and roles from SSO; teams manage team membership only. |
| Signing as the control | SDO/MSiA: sign images. SSCS: SolarWinds shows signing a compromised build. | Hardened, ephemeral, provenance-producing builds first; then sign; then verify at admission. |
| Book coverage gaps | SSCS stays at program level: no hash-pinning mechanics, dependency-confusion fixes, workflow token permissions, `pull_request_target`, or cosign how-to. | State these as reviewer judgment backed by ecosystem docs, and say so in the finding. |
