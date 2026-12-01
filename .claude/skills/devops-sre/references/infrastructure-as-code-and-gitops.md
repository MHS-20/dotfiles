# Infrastructure as code and GitOps

Everything in version control, choosing IaC tools, immutable infrastructure and drift, plan/apply workflows and state, environments and promotion, configuration design and validation, GitOps (pull model, reconciliation, repo layout, Helm vs Kustomize), and secrets in GitOps at the decision level. Secret storage, signing and repo-access hardening → **security-audit** `secrets-and-cryptography.md`, `supply-chain-and-dependencies.md`, `containers-and-kubernetes.md`. Rollout of config changes → `deployment-strategies-and-release-safety.md` §9.

Format: **Rule** → *Why* → [source]. Quotes are verbatim from the book.

Contents: 1. Version control for everything · 2. Choosing IaC tools · 3. Immutable infrastructure and drift · 4. Plan, apply and state · 5. Configuration design and validation · 6. Environments · 7. GitOps · 8. Repo and config layout · 9. Secrets and app config · 10. Disagreements and Apply lines

## 1. Version control for everything

- **Reproduce production (minus data) from version control alone.** "Our goal is to ensure that we can re-create the entire production environment based on what’s in version control." [DOH ch. 9; Acc ch. 4, 9]
- **Config in VCS predicts delivery performance more than code in VCS:** "keeping system and application configuration in version control was more highly correlated with software delivery performance than keeping application code in version control." [Acc ch. 4; DOH ch. 9]
- **Check in:** app code and deps, DB schema and reference data, environment build scripts and images, container definitions, tests, deploy/migration/provisioning scripts, cloud templates, shared infra config (DNS zones, firewall rules, load balancers), monitoring and alert config, on-call rotations. Binaries go in an artifact repo. [DOH ch. 9; FDSD ch. 2; SRW ch. 4]
- **Every change to environments goes through an automated process from VCS;** "once approved, all changes should be applied automatically". [Acc ch. 4]
- **Why it pays:** a client spent "over three months" rebuilding a past environment for a court case because config wasn't versioned; an EDW team waited eight weeks for environments that matched production only 50% of the time, then one day once automated. [BM ch. 8; DOH ch. 9]
- **Replace ClickOps:** manual infra is slow, inconsistent, and "Only one person knows how to deploy". [FDSD ch. 2]
- **COTS too:** diff a clean install, commit the files, move DB-stored config into versioned files. [DOH App. 7]
- **Policy as code:** "the actual compliance of an organization is in direct proportion to the degree to which its policies are expressed as code". [DOH ch. 20]
- **Don't adopt IaC by rote:** a tiny startup or throwaway prototype may rightly click; "Don’t adopt IaC (or any other practice) just because you read somewhere that it’s a “best practice.”" Adopt incrementally, starting with the most painful part, and stop manual changes or IaC loses its value. [FDSD ch. 2]

## 2. Choosing IaC tools

- **Judge tools by CRUD support, scale, deployment strategies, idempotency, consistency and verbosity.** [FDSD ch. 2]
- **Ad hoc scripts only for one-offs:** create-only, not idempotent, everyone writes them differently. [FDSD ch. 2]
- **Declarative provisioning (Terraform/OpenTofu, CloudFormation, Pulumi) is the default for infrastructure;** "Declarative systems are idempotent; imperative systems are not." [FDSD ch. 2; GOK ch. 1]
- **Configuration management (Ansible, Chef, Puppet) configures servers;** it doesn't provision cloud resources well (weak read/delete, no dependency tracking) and is moving down the stack. [FDSD ch. 2; BM ch. 8]
- **Bake images (Packer, Docker); keep boot scripts to starting the app.** [FDSD ch. 2; MP ch. 12]
- **Combine tools:** provisioning + templating + orchestration is common; each layer adds abstraction to learn. [FDSD ch. 2]
- **Make every task idempotent** ("safe to rerun multiple times"); `shell: nohup node app.js &` fails on the second run. [FDSD ch. 2] → `toil-and-automation.md` §5
- **Reusable modules, pinned by version** (`?ref=v1.2.0`), providers only in root modules; keep vendor-specific code thin. [FDSD ch. 2; ASDI ch. 1]
- **Manage non-infra as code too** (repos, dashboards, PagerDuty rotations) through providers. [FDSD ch. 2]
- **Express standard operations in config,** e.g. "update my service to the new version of the binary, but taking down no more than 5% of capacity at any given time". [SEG ch. 25]

## 3. Immutable infrastructure and drift

- **Rebuild rather than repair, even with one server:** "Once you’ve deployed a server, you never make changes to it again." Long-lived mutated servers "build up unique histories of changes, so each server is subtly different". "patching is an anti-pattern" — rebuild from images. [FDSD ch. 2; DOH ch. 9; CAAP ch. 9; MP ch. 12]
- **No manual production changes:** disable remote logins (or allow emergency access with the session logged to Ops), or routinely replace instances (Netflix average instance age 24 days). [DOH ch. 9; CDep ch. 1]
- **Never mix imperative edits with declarative management:** `kubectl edit/scale` changes aren't in `last-applied-configuration`, so a later apply won't remove them. If you must, undo them imperatively. [GOK ch. 2]
- **Detect drift and self-heal back to Git; never two-way-sync manual changes into Git** — that "allows and encourages manual changes to the cluster and bypasses the security and review process". [GOK ch. 8]
- **Compare running config with checked-in config** and report by version how far production lags. [SRE ch. 17]
- **Test environment config** (hardening, open ports) and diff against the previous run. [DOH ch. 10, 22]
- **Immutability helps security:** any change to `/sbin` or kernel modules on a never-modified host is a signal; eradication = rebuild from tagged releases ("easy. It’s just time-consuming"). [SDO ch. 9–10] → **security-audit**
- **Replicate every production change to all environments automatically.** [DOH ch. 9]

## 4. Plan, apply and state

- **Review the plan before applying** (+, −, ~, replace markers): "a great way to sanity-check your code before unleashing it onto the world." [FDSD ch. 2]
- **Infra pipeline:** on PR run tests and post `plan` as a comment; reviewers check code, tests and plan; `apply` on merge to main and post the output. Flags in CI: `-input=false`, plan `-lock=false`, apply `-lock-timeout=60m`. [FDSD ch. 5]
- **Plan role read-only from any branch; apply role write-only from main.** [FDSD ch. 5] → `ci-cd-pipelines.md` §7
- **Infra changes are binary** — "no gradual rollouts, no feature toggles, no canaries" — so rely on promotion through environments and plan review; for risky upgrades duplicate the infrastructure (new Elasticsearch/RDS beside the old). [FDSD ch. 5; CDep AutoScout24]
- **Remote state with locking and encryption** (e.g., S3 + DynamoDB lock, `encrypt = true`), separate state per environment; never commit state. [FDSD ch. 4–6]
- **"there’s no “undo” for the destroy command"** — rarely, if ever, run it in production; keep final snapshots on destroy for data stores. [FDSD ch. 2, 9]
- **Test IaC:** static analysis, policy as code (OPA, Sentinel) on plans, and E2E tests that deploy, assert and destroy with unique per-run names. [FDSD ch. 4–5]
- **Infra applied through Puppet became a "standard change" at Salesforce;** manual changes still needed approval. [DOH ch. 23] → `ci-cd-pipelines.md` §8

## 5. Configuration design and validation

- **Configuration is riskier than code:** "Unlike code, configuration often lives in an untested (or even untestable) environment"; config pushes are the second-largest outage trigger (31%). [SRW ch. 14; App. C]
- **Safe defaults, few mandatory questions, dynamic defaults** (threads = cores) with overrides; add knobs only for real needs. [SRW ch. 14]
- **Separate the human interface from the generated data;** infra consumes plain data (JSON/YAML/proto). Evaluate hermetically: "first evaluate the config, then make the resulting data available to the user to analyze, and only then allow for side effects". [SRW ch. 14–15]
- **Validate at commit:** schema plus domain checks (paths exist, ranges, units — catch 1000× RAM); "do not ignore unrecognized field names"; same checks in a pre-commit hook. "For every possible misconfiguration, we should ask ourselves if we could prevent it at the moment the user commits". [SRW ch. 14–15; SRE ch. 7]
- **Fail sanely on bad config at runtime:** "Sanitize and validate configuration inputs, and respond to implausible inputs by both continuing to operate in the previous state and alerting"; alert if a new config is N% smaller than the last. *Why:* an empty DNS file served NXDOMAIN for six minutes; "/" in a malware list matched every URL. [SRE App. B]
- **Use an existing config language (Jsonnet, Dhall, HOCON) when duplication grows;** YAML + Jinja becomes unmaintainable; you may not need one until complexity grows. [SRW ch. 15]
- **Keep data simple:** named collections as objects (`animals.cat`), group by function, no ad hoc interpolation. [SRW ch. 15]
- **Every config snippet has an owner; log both config commits and their application** so responders see every edit. [SRW ch. 14]
- **Unit-test production config (Prodtest):** dependencies exist, consistent with other deployments, every exception intended. [SRE ch. 7]
- **Validate collector/monitoring config before deploying** (`fluentd --dry-run`, `promtool check rules`). [LiA ch. 3, 8; SRW ch. 4]
- **Template rather than copy:** per-region or per-env copies are "guaranteed to lead to drift". [KBP ch. 1, 7; GOK ch. 3]

## 6. Environments

- **Isolated dev/stage/prod; stage ≈ prod architecture scaled down;** parameterize one module per environment with variable files (Lambda 128 MB pre-prod, 256 MB prod). [FDSD ch. 6; BM ch. 8]
- **Each environment gets its own backing services and credentials;** an app in dev must reach only dev. [CAAP ch. 3]
- **Environments on demand, self-service, "in minutes, without opening up a ticket".** [DOH ch. 9]
- **Keep preprod small:** "Staging doesn’t need to be an overly engineered behemoth that integrates with anything and everything." [CDep ch. 11]
- **Don't segregate test infra from production config** (duplicate tools, inconsistencies). [SRE ch. 17]
- **Ephemeral per-PR environments** for previews; durable ones only where other teams depend on them. [GOK ch. 3]

## 7. GitOps

- **Four principles (OpenGitOps):** declarative, versioned and immutable, pulled automatically, continuously reconciled. Many "GitOps" pipelines only react to Git events and never reconcile drift. [FDSD ch. 5; KBP ch. 18]
- **An operator, not humans, converges the system;** "In an ideal implementation of GitOps, manual changes to the system are not permitted". [GOK ch. 1]
- **A real operator prunes removed resources, shows sync status and a diff,** and handles credentials. A toy loop "cannot prune any resources that are no longer defined in Git". Flux example: `--prune=true`, `--interval=5m`. [GOK ch. 2, 8; KBP ch. 18]
- **Pull model: only the in-cluster operator holds cluster credentials;** CI pushes images and commits manifests, never `kubectl apply`. CIOps "significantly expands the attack surface". [GOK ch. 2, 6; N26]
- **Write access to the deploy repo is cluster-admin:** protect branches, lint manifests in PR CI, require signed commits verified by the operator. [GOK ch. 6, 11] → **security-audit**
- **Rollback = `git revert` via PR;** Git history is the audit trail. [GOK ch. 4; KBP ch. 18]
- **Instrument the GitOps system:** time to converge, deploy frequency, failed and out-of-sync apps, queue time. [GOK ch. 8] → `observability.md`
- **Manage the GitOps tool and cluster add-ons with GitOps** from one repo to avoid snowflake clusters. [GOK ch. 9; KBP ch. 12]
- **Run deploy-time steps as sync hooks** (PreSync migration, PostSync smoke) instead of CI scripts with prod access. [GOK ch. 9]
- **Registry-triggered auto-updates:** restrict with semver filters (auto patch/minor, manual major); a push becomes a deploy. [GOK ch. 11]
- **Start with one small app; GitOps is a process, not a tool;** having Flux doesn't mean you practice desired state. [KBP ch. 18; BM ch. 8]
- **Git doesn't restore data.** → `backups-and-disaster-recovery.md` §8

## 8. Repo and config layout

- **Config repo separate from app source once several services or environments share promotion:** config changes don't trigger builds, cleaner audit, separate prod access, no CI commit loops. [GOK ch. 3]
- **Repo per team is a good start;** monorepo for small companies; repo per app for tight access. "Avoid using branches for your repository layout, as this is the most complex and error-prone repository layout." [KBP ch. 18; GOK ch. 3]
- **Single branch, base + per-environment overlays** (replicas, requests/limits per env). [GOK ch. 3; KBP ch. 18]
- **Directory per application service, subfolders per component.** [KBP ch. 1]
- **Helm vs Kustomize vs Jsonnet:** GOK rates Helm flexible but less readable, Kustomize readable but less flexible. Never `helm --set` in deploys: "your deployment process is not declarative". [GOK ch. 3]
- **Split shared pipeline config per team with includes** so a fix to a shared destination propagates; textual includes in the wrong place break everything. [LiA ch. 5]

## 9. Secrets and app config

- **Never commit plaintext secrets;** "Base64 encoding is not the same thing as encryption." Pick a strategy: external store (Vault, cloud SM) fetched at deploy or runtime, encrypted in Git (SealedSecrets), or out-of-band. [GOK ch. 7] → **security-audit** `secrets-and-cryptography.md`
- **Build once; inject per-environment config at deploy or runtime** (env vars set by the platform, populated from a vault). Bundling all environments' settings gives developers prod credentials. [MP ch. 11; CAAP ch. 3] → `ci-cd-pipelines.md` §4
- **Push config (env vars) is simple; pull config (config server) allows live reconfiguration** at the cost of more infrastructure and platform lock-in. [MP ch. 11; CAAP ch. 3]
- **Kubernetes:** ConfigMap and Secret changes need a pod restart; version ConfigMaps by name or add a checksum annotation. [KBP ch. 4; GOK ch. 4]

## 10. Disagreements and Apply lines

| Debate | Positions | Apply |
|---|---|---|
| App and manifests in one repo | KBP ch. 5: same repo; GOK ch. 3: separate config repo | Same repo for one service and team; separate config repo when promotion spans services or prod access must be narrower. |
| Helm vs Kustomize | GOK: Kustomize more readable; KBP: Helm templating | Kustomize for in-house apps with few variants; Helm for packaging third-party software or many parameters; never `--set` in deploys. |
| Env branches vs folders | GOK: both viable; KBP: avoid branches | Folders per environment on one branch. |
| Config server vs env vars | MP: pull config server; CAAP: env vars to avoid lock-in | Env vars by default; a config service only when live reconfiguration (flags, discovery) is needed. |
| When to evaluate generated config | SRW: check in generated output / build time / runtime | Build time by default; commit generated output when reviewers need to see concrete diffs. |
| IaC for everyone | FDSD: not for prototypes | Anything that serves real users or holds data is code; prototypes may click but are rebuilt before production. |
| Shared central platform config | TT: SB&G "Chef all the things" created a coupled constraint | Share modules and templates by version; don't make every team change one shared repo in lockstep. |
