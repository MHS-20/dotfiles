# CI/CD pipelines

Trunk-based development, CI discipline, pipeline stages and gates, build once and promote, hermetic builds, flaky tests, pipeline speed, repo layout, change approval and compliance through the pipeline. What happens at deploy time (rollout strategies, flags, migrations) → `deployment-strategies-and-release-safety.md`. Test design → **testing**. Pipeline *hardening* (secrets, signing, untrusted PRs, CI isolation) → **security-audit** `supply-chain-and-dependencies.md` §6–7. PR process → **code-review**.

Format: **Rule** → *Why* → [source]. Quotes are verbatim from the book.

Contents: 1. Continuous integration · 2. Trunk and branches · 3. Pipeline stages and gates · 4. Build once, promote · 5. Speed · 6. Flaky tests and red builds · 7. Repos, dependencies, ownership · 8. Change approval and compliance · 9. Continuous delivery vs deployment · 10. Disagreements and Apply lines

## 1. Continuous integration

- **CI is a practice, not a tool: merge to main at least daily, every change verified by automated tests, broken build fixed first.** "There is no continuous integration without automated tests."; "CI without some verification that our code behaves as expected isn’t CI." [BM ch. 7; LTDD ch. 13; Acc ch. 4; DOH ch. 10]
- **Run a self-testing build on every commit and PR; block merges on failure.** [FDSD ch. 5; DOH ch. 11; KBP ch. 2, 5]
- **Nightly builds are too slow:** a break found next morning has ten changes on top; "slow and periodic feedback kills" integration. [DOH ch. 10]
- **Keep main always deployable; treat every commit as a release candidate.** *Why:* an incident fix then contains only the fix, so MTTR ≈ lead time. [CDep ch. 1–2; DOH Preface; Acc App. A]
- **Use the same monitoring, logging and deployment tools before production as in production;** "done" means built, deployed and confirmed running in a production-like environment. [DOH ch. 9, 11]
- **Developers own and run the tests; quality isn't a later phase.** Tests "primarily created and maintained either by QA or an outsourced party" don't correlate with performance; testers move to exploratory work. Testing depth → **testing**. [Acc ch. 4; CDep ch. 2, 7]
- **Every story is production-ready from its first commit:** add deployability, testability, observability, security and performance notes (or "not relevant") to each story. [CDep ch. 7]

## 2. Trunk and branches

- **Default to trunk-based development:** fewer than three active branches, branches living less than a day, no code freezes or stabilization phases. [Acc ch. 4; DOH ch. 11; BM ch. 7; CDep ch. 4]
- **Hide unfinished work in execution branches (feature flags, branch by abstraction, expand–contract), not version-control branches.** [CDep ch. 3; FDSD ch. 5] → `deployment-strategies-and-release-safety.md` §4
- **Branch by abstraction for big refactors:** add an abstraction over the old library, migrate callers, optionally add a test that fails on direct use, switch, remove the old. [FDSD ch. 5]
- **Merge often so conflicts stay small.** *Why:* in a 10,000-file repo, a day's work touches ~10 files each, three months ~500 with heavy overlap; LinkedIn's release trains made integration take weeks. "If it hurts, do it more often." [FDSD ch. 5; DOH ch. 11]
- **A long-lived branch is a suspension of continuous deployment** (e.g., a framework upgrade): stop other work on that codebase while it exists. [CDep ch. 7]
- **Gitflow suits open source with part-time, untrusted contributors, not co-located product teams.** [Acc ch. 4; BM ch. 7]
- **Release branches** — see §10.

## 3. Pipeline stages and gates

- **Order stages fast to slow, fail fast:** commit stage (build, unit tests, static analysis, lint, ~10 min) → package once → acceptance tests in a production-like environment → parallel performance and security tests → staged deploys. Every change, whatever its kind (code, config, infra, pipeline), goes through it. [DOH ch. 10; BM ch. 7; GOK ch. 4]
- **Find each bug with the fastest test that can find it;** when a slow test catches a bug, add a fast one. [DOH ch. 10]
- **Presubmit only fast, reliable tests; run slower and less hermetic tests post-submit with culprit finding and rollback.** *Why:* changes that pass presubmit pass everything else 95%+ of the time; running everything presubmit costs too much engineer time. [SEG ch. 23]
- **Gated commits:** the pipeline proves the change merges, builds and passes before it lands. Merge queues batch and re-test for busy repos. [DOH ch. 11; CDep Maze, TravelPerk]
- **Smoke-test every deploy:** connect to every dependency and run one test transaction; "If any of these tests fail, we should fail the deployment." [DOH ch. 12]
- **Make CI catch configuration errors:** start each server with its real config in a sandbox on presubmit (prevented 95% of broken servers in Takeout); validate generated config semantically at commit time. [SEG ch. 23; SRW ch. 14–15] → `infrastructure-as-code-and-gitops.md` §5
- **Automated performance regression tests,** failing on a defined delta (e.g., > 2% from the previous run). [DOH ch. 10; SRE ch. 17] → `capacity-and-load-testing.md` §6
- **Put static analysis and security scanning early (IDE, pre-commit, commit stage) and tune it** so permanently red steps don't create blindness; only break the build on serious findings. Scanner strategy → **security-audit**. [CDep ch. 4, OTTO; Acc ch. 6; DOH ch. 22]
- **Gate post-deploy tests on rollout completion** ("synced and healthy"), not on the commit; asynchronous GitOps deploys otherwise test the old version. [GOK ch. 4, 9]
- **Collect pipeline telemetry** (build/test durations, pass rates, deploys per environment) and alert when a stage takes twice its normal time. [DOH ch. 14; SRW ch. 16]
- **Notify on failure only, immediately.** [GOK ch. 4]

## 4. Build once, promote

- **Build the artifact once, early; store it; deploy that same artifact to every environment, including production.** "the artifact you verify should be the artifact you deploy!" Rebuilding per environment means production runs something nobody tested. [BM ch. 7; DOH ch. 10; CAAP ch. 3; MP ch. 11; SEG ch. 23]
- **Keep the artifact environment-agnostic; inject config at deploy or runtime;** secrets from a secret store. [BM ch. 7; MP ch. 11; KBP ch. 4]
- **Tag images immutably and uniquely (semver + commit SHA, e.g., `v1.0.1-bfeda01f`); never `latest` in production.** *Why:* an identical manifest is a no-op so nothing redeploys, you lose traceability, and "rollback to the older version becomes impossible". [GOK ch. 2, 4; KBP ch. 1, 5; FDSD ch. 3]
- **Hermetic, reproducible builds:** same revision → "identical results" on any machine; no dependence on the build host or external services; version the toolchain with the project; commit lock files and use clean installs (`npm ci`). [SRE ch. 8; DOH ch. 9; FDSD ch. 4]
- **Hash artifacts at build and verify at deploy;** sign packages. Signing policy → **security-audit**. [DOH ch. 9; SRE ch. 8]
- **Binaries report build date, revision and build ID; archive a change report per release.** [SRE ch. 8]
- **Build for every target CPU architecture** (amd64 and arm64). [FDSD ch. 3]
- **Replicate images to every region and protect the registry,** or a registry outage stops CI/CD and node recovery. [KBP ch. 7]
- **Version app, deployment spec and image independently and consistently** (one scheme, e.g., semver, everywhere). [KBP ch. 6]

## 5. Speed

- **Commit stage ≤ ~10 minutes; commit to production ≤ ~30 minutes is a good target, under 1 hour a precondition for continuous deployment.** *Why:* slow pipelines create inattention and big batches; DORA asks tests to finish in ten minutes or less. [DOH ch. 10; CDep ch. 1, 5; N26 runs 20–40 min end to end]
- **Run only tests affected by the change (dependency graph), in parallel; cache dependencies.** [SEG ch. 23; SRE ch. 17; GOK ch. 4; DOH ch. 12]
- **Let developers run the fast suite locally** (4,500 unit tests in under a minute at Etsy) and stub what they don't own. [DOH ch. 12; BM ch. 9; OTTO]
- **Use ephemeral per-PR or per-service test environments, not a shared long-lived staging with reservations** ("does not scale"). [SEG ch. 14; BEDM ch. 16; GOK ch. 3]

## 6. Flaky tests and red builds

- **A red build stops the line:** no new work until fixed; anyone may revert the breaking commit; prefer rollback over fix-forward; automate the revert when culprit confidence is high. "Every member of the team should be empowered to roll back the commit to get back into a green state." [DOH ch. 3, 10; FDSD ch. 5; SEG ch. 23; SRE ch. 17]
- **Flaky tests are false pages:** quarantine or delete them. "a small number of reliable, automated tests are almost always preferable over a large number of manual or unreliable automated tests"; "Or, of course, you could just delete them." [DOH ch. 10; Acc ch. 4; SEG ch. 23]
- **Budget flakiness:** keep it under 1 failure per 1,000 runs per test (at 21,000 tests, each must be right > 99.9999% of the time to reject < 1 in 100 good changes). [KBP ch. 2; SRE ch. 17]
- **Fix flakiness at the root:** event-driven waits instead of sleeps, tunable timeouts, known-good peer binaries, check the CI cluster itself for resource exhaustion. [SEG ch. 14; KBP ch. 2]
- **Disable a test only with an attached bug and an owner; track time to clean up.** [SEG ch. 23]
- **Make failures self-diagnosing** (what failed, trace artifact, owner); this cut one team's debugging time by 35%. [SEG ch. 14, 23]
- **Don't chase a coverage number;** track trends. Failing on a coverage drop works only where teams already value tests. [GOK ch. 4; DOH ch. 10; SRE ch. 17]

## 7. Repos, dependencies, ownership

- **Everything needed to build and deploy lives in version control** (code, app and system config, build and pipeline scripts) — config even more than code correlates with performance. State files, secrets and build artifacts never do. [Acc ch. 4; FDSD ch. 4; LTDD ch. 13]
- **Pipeline definitions are code** under review. *Why:* REA lost every build pipeline in an incident. [CDep REA; DOH ch. 10; LTDD ch. 13]
- **One repo, one build per service; avoid a single repo with one giant build for many services** (rebuild everything, lockstep deploys, one break blocks all). [BM ch. 7]
- **Monorepo needs per-folder independent builds and graph-based tooling;** "Being able to make an atomic commit across multiple services doesn’t give you atomic rollout." Don't adopt one because Google does. See §10. [BM ch. 7; SEG; DOH ch. 20]
- **Path ownership** (CODEOWNERS) once teams grow past ~20 developers. [BM ch. 7]
- **Use a dependency manager, lock files, and automated update PRs (Dependabot/Renovate) through the normal pipeline;** one owner per shared library migrates dependents; draw dependencies from internal repositories. CVE triage → **security-audit**. [FDSD ch. 4, 6; DOH ch. 20, 22]
- **Libraries batch commits into versioned releases** instead of releasing every commit. [CDep ch. 5]
- **Capture project operations (build, test, image build) in the build system** so humans and automation run the same commands. [FDSD ch. 4]
- **Deploy only from a dedicated deployment system, never a laptop;** CI uses machine identities or short-lived credentials, never a person's. Split plan (read-only, any branch) from apply (write, main only). Hardening detail → **security-audit**. [FDSD ch. 5]

## 8. Change approval and compliance

- **Replace external change approval (CAB) with peer review plus an automated pipeline.** *Why:* external approval correlates negatively with lead time, deploy frequency and restore time and not at all with change fail rate — "It is, in fact, worse than having no change approval process at all." [Acc ch. 7; DOH ch. 3, 18, 23; SRW ch. 1]
- **Humans review risky or unvalidatable changes; automation validates the rest.** Batching all changes for human review is "more or less the opposite of best practice". [SRW ch. 1; DOH ch. 18]
- **Meet segregation of duties without a CAB:** a second person reviews before or right after commit, approval recorded in a system of record (PR approval or a pipeline stage), and production changes only through the automated pipeline — giving auditors a full record. Regulated banks (N26) use PRs as proof of four-eyes review even when pairing. [Acc ch. 7; CDep N26; FDSD ch. 5]
- **Earn "standard change" status for pipeline deploys with change-success and MTTR history; auto-generate RFCs for normal changes; let the pipeline record changes in the change system** and link tickets via commit messages instead of one ticket per commit. [DOH ch. 23]
- **Encode compliance controls as pipeline gates** (Capital One blocks releases when regulatory controls fail; a common pipeline logs all scan results centrally for audit). [DOH ch. 23; CAAP ch. 9]
- **Record who deployed what, where, when, with which artifact hash and output.** [DOH ch. 12; GOK ch. 4]
- **Publish how many meetings and tickets a release needs, and cut it relentlessly.** [DOH ch. 18]

## 9. Continuous delivery vs deployment

- **Continuous delivery:** trunk always releasable; push-button release on demand in business hours. **Continuous deployment:** every good build goes to production automatically. CD is a prerequisite and fits almost everything (embedded, mobile, COTS); continuous deployment fits online services. "The key with CD is not how often you deploy, but to ensure that the frequency of deployment is purely a business decision and not limited by your technology." [DOH ch. 12; FDSD ch. 5; BM ch. 7]
- **Preconditions for continuous deployment:** version control, solid automated tests, a pipeline that owns the path to production, trunk deployed to preprod and prod, < 1 h pipeline, reliable rollback. Then switching is "deleting a “pause” instruction". [CDep ch. 1, 4]
- **Don't continuously deploy poorly tested code.** "With immediate production deployments, writing good tests might even be more important than writing good code." [CDep ch. 4; KBP ch. 5]
- **High-volume monoliths:** merge queue plus scheduled deploys (every 20–30 minutes) instead of per-commit deploys; or split the monolith. [CDep ch. 5, TravelPerk]
- **Stateful event-driven services are harder:** a deploy may need state rebuild or reprocessing. → `deployment-strategies-and-release-safety.md` §7 [BEDM ch. 16]
- **Adopt stepwise:** Gitflow → trunk with a manual button → continuous deployment once flaky tests are fixed; run the new pipeline alongside the old. [CDep Maze]
- **Measure the pipeline:** time to production, release success rate, deploys/commit ratio. → `delivery-metrics-and-culture.md` [SRW ch. 16; CDep ch. 2]

## 10. Disagreements and Apply lines

| Debate | Positions | Apply |
|---|---|---|
| Release branches | SRE ch. 8: branch at a green revision, cherry-pick fixes, never merge back; Acc/DOH: trunk only, no stabilization | Release branches are fine as immutable snapshots for slow rollouts or supported versions (mobile, on-prem); no development or stabilization on them; fixes land on trunk first. |
| Red-build policy | DOH/BM: stop all check-ins; SEG: "probably misguided" when the cause is understood | Revert first; allow unrelated commits only when the breakage is understood, harmless and owned. |
| Monorepo | SEG/DOH: one-version monorepo; BM: multirepo as you scale | Monorepo with graph-based builds if you can staff the tooling; otherwise one repo per service. |
| Manifests repo | KBP: app and manifests together; GOK: separate config repo | Separate config repo once several services or environments share promotion; same repo for one small service. |
| Pre-deploy E2E tests | BM: "training wheels" to reduce as monitoring matures; DOH: observability doesn't replace testing | Keep a small E2E smoke set; move breadth to contract tests and production verification. |
| Pairing vs PR review | OTTO/ClimatePartner: pairing, no PRs; N26: PRs required | Pairing satisfies review technically; keep a PR record where audit requires it. |
| Approval for high-risk changes | Acc: neither helps nor hurts; DOH: define high-risk categories for extra review | Extra peer review for named high-risk categories (schema, auth, infra), never an external board. |
