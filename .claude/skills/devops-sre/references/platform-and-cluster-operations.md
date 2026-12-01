# Platform and cluster operations

Internal platforms as products (paved road, thinnest viable platform), choosing where to run (PaaS, FaaS, VMs, containers, Kubernetes), workload hygiene (replicas, probes, graceful shutdown, resources, disruption budgets), environments and multi-tenancy, policy and access, cluster lifecycle and state, networking and discovery, developer experience, and cluster fire drills. Autoscaling and capacity → `capacity-and-load-testing.md` §4. Pod security, RBAC design, network policy design, secrets and admission policy content → **security-audit** `containers-and-kubernetes.md`. Mesh resilience patterns → **distributed-systems** `resilience-patterns.md`. Team topology → **design-decisions** `team-and-architecture.md`.

Format: **Rule** → *Why* → [source]. Quotes are verbatim from the book.

Contents: 1. Platform as a product · 2. Where to run · 3. Workload hygiene · 4. Environments, namespaces and clusters · 5. Access, policy and governance · 6. Cluster lifecycle and state · 7. Networking and discovery · 8. Developer experience · 9. Cluster fire drills and security operations · 10. Disagreements and Apply lines

## 1. Platform as a product

- **The platform is a product developers use to ship and run safely without tickets:** "the product is the platform that developers use to safely, quickly, and securely test, deploy, and run their IT services in production"; "Without these self-service Operations platforms, the cloud is just Expensive Hosting 2.0." [DOH Preface, ch. 8; TT ch. 5]
- **Stream-aligned teams keep "full ownership of building, running, and fixing their application in production";** the platform lowers their cognitive load. Platform teams take requirements, not work: "It’s okay for people to be dependent on our tools, but it’s important that they don’t become dependent on us." [TT ch. 5; DOH ch. 8]
- **Thinnest viable platform:** sometimes a wiki page listing reliable services; "software developers love building platforms and, without strong product management input, will create a bigger platform than needed". Pave only where teams already forged trails ("Build it and they will come" fails). [TT ch. 5; CAAP ch. 9]
- **Earn adoption, don't mandate:** "In almost all cases, we will not mandate that internal teams use these platforms and services"; "When the tools provided actually make life easier for the engineers who use them, they will adopt them of their own free will." Make migration cost "nearly zero", give white-glove onboarding, don't chase 100%. [DOH ch. 8; Acc ch. 5; SRW ch. 21; SRE ch. 18]
- **Opinionated paved road:** HMRC's fixed language/framework/datastore platform hosts ~1,200 microservices with ~100 production deploys a day; cloud.gov inherited 269 of 325 compliance controls, cutting launch to "weeks, not months". [DOH ch. 5, 22; Acc ch. 6]
- **Run the platform as a production service:** published hours, support response times, on-call, managed downtime, status page, roadmap, usage metrics, planned deprecations. [TT ch. 5; SRW ch. 19]
- **Fewer services of acceptable quality beat many flaky ones;** tier service levels and price premium demand (zero downtime, autoscaling) via cost tracking per team. [TT ch. 5; SRE ch. 3]
- **Composite availability caps your users:** their 99% on your 99.999% gives "98.99901%"; customer pain becomes your toil. [SRW ch. 19] → `slos-and-error-budgets.md` §8
- **Platform changes must not break users:** infrastructure teams may not ship backward-incompatible features "until they also automate the migration of their clients". Every small detail becomes API (Hyrum's Law): switching Borg's wrapper shell from bash to ash raised memory and forced a rollback. [SRE ch. 27; SEG ch. 25]
- **Centralize by default, customize sparingly;** gate power-user features and track their use. [SEG ch. 25]
- **Pay the platform tax centrally** (broker, orchestrator, pipelines, monitoring, logging), not per team; small orgs prefer a modular monolith. [BEDM ch. 2; CAAP ch. 9]
- **Standardize to cut complexity:** one way to copy data, one monitoring framework, shared templates; Etsy cut to one stack after MongoDB's ops costs negated its benefits; inventory tech that generates disproportionate unplanned work and retire it. Use guidance, not governance (Target's recommended/limited/do-not-use list). Teams that pick unsupported tools own the toil. [SRW ch. 6–7; DOH ch. 20]
- **Keep non-stream-aligned teams to about 1 in 7–10.** [TT ch. 5] → **tech-lead-coach**

## 2. Where to run

- **Spend as little effort on delivery infrastructure as requirements allow:** "Go with PaaS whenever you can; go with IaaS when you have to." Cloud is the default for new work; on-prem for existing estates, steady high bandwidth, compliance or pricing control. [FDSD ch. 1; HK ch. 10]
- **Ladder:** PaaS/FaaS if it fits → containers → Kubernetes when needed ("Expect Kubernetes in your future"); MP evaluates serverless → containers → VMs → packages. "If it ain’t broke, don’t fix it." [BM ch. 8; MP ch. 12]
- **Kubernetes for a handful of developers and services is "huge overkill";** use a managed control plane ("Kubernetes is a complicated system that’s more or less a cloud in and of itself"); it isn't a developer platform out of the box. [BM ch. 8; FDSD ch. 3]
- **Don't avoid proprietary services just to dodge lock-in** — "In most cases, this is a waste of time"; open-source-based managed services reduce but don't remove lock-in. [FDSD ch. 1; SEG ch. 25]
- **Check any orchestrator against:** zero-downtime deploys, scheduling, rollback, autoscaling, auto-healing, load balancing, config, secrets, service communication, disks. Build-deploy cycle: servers 5–60 min, VMs 5–30, containers 1–5, serverless < 1. [FDSD ch. 3]
- **FaaS limits:** time limits (15 min Lambda), cold starts (JVM/.NET worst), memory as the only knob, concurrency caps, and scaling that overwhelms non-scaling dependencies (Bustle's functions overloaded Redis). [FDSD ch. 3; BM ch. 8; SEG ch. 25]
- **Containers share a kernel;** untrusted code needs VM-grade isolation (gVisor, Firecracker). [FDSD ch. 2; BEDM ch. 2] → **security-audit**
- **One isolated process per instance;** no app servers hosting many services, no many services per host (Gilt: one hot service hurt its neighbours). [BM ch. 8; MP ch. 12]
- **Prefer managed data stores over databases in containers** unless you're all-in on Kubernetes with real operational experience; files go in object storage, not the DB. [FDSD ch. 9; KBP ch. 1, 16]
- **Lift-and-shift is a start, not a destination;** packaging (VM → container) is a separate modernization axis. [CAAP ch. 9]
- **On-prem Kubernetes means owning everything the cloud gives you:** hardware, IaaS, SDN, load balancers, storage, certificates, DNS, DR, capacity planning. [HK ch. 10]

## 3. Workload hygiene

- **At least two replicas, spread across nodes and zones** (pod anti-affinity or topology spread); "a single copy of your app is a single point of failure". Deployments, never bare ReplicaSets. [KBP ch. 1, 8; FDSD ch. 3; GOK ch. 5]
- **Readiness gates traffic; liveness restarts deadlocks; keep liveness shallow.** Dependency checks belong in readiness or a status endpoint (see §10). Give slow-starting apps a start delay or startup allowance. [GOK ch. 8; MP ch. 12; KBP ch. 5]
- **Wire auto-healing to load-balancer health checks, not just instance status;** otherwise app crashes on running hosts go unnoticed. [FDSD ch. 3]
- **Graceful shutdown:** preStop hook and lame-duck drain (10–150 s); clustered data systems hand off leadership and confirm replication first. [SRE ch. 20; KBP ch. 5, 16]
- **Requests and limits on every container;** start with requests == limits for predictability and tune from monitoring; a request larger than any node's free capacity stays Pending. Know your QoS class and which memory metric evicts you (working set). [KBP ch. 1, 8; MP ch. 12; EG ch. 6]
- **PodDisruptionBudget per app** (`minAvailable` or `maxUnavailable: 20%`) so drains, scale-down and upgrades keep it up. [KBP ch. 8]
- **Leave HPA-owned fields (`replicas`) out of Git** or a sync scales you to one replica. [GOK ch. 2]
- **Know what triggers a rollout:** only `spec.template` changes; metadata labels don't; selectors are immutable. [KBP ch. 6]
- **Stateless instances:** in-memory session state "should be considered a bug" under continuous deployment. [CDep ch. 5; FDSD ch. 9]
- **Containers run in the foreground, log to stdout/stderr, as non-root, with no supervisor inside;** on servers, a supervisor (systemd) and a non-root user. [FDSD ch. 1, 3]
- **Crash-looping is better than wedged:** "a slowly crashlooping task is usually preferable to a task that hasn’t been restarted at all". [SRE ch. 2]
- **After each deploy, check pod phase, conditions and events** (e.g., `FailedScheduling: Insufficient cpu`). [GOK ch. 8]
- **Design for routine preemption:** small work chunks, honor termination notice, make the load balancer understand "not accepting". [SEG ch. 25]
- **Base services with wide impact (cron, DNS) have very few dependencies.** [SRE ch. 24; SRW ch. 7]

## 4. Environments, namespaces and clusters

- **At least separate preprod and prod clusters** (and accounts) "to protect your production environment from accidental outages"; operate preprod with the same rigor. [GOK ch. 3]
- **Namespace ≈ environment or team,** each with RBAC, ResourceQuota plus LimitRange defaults, and network policy; never deploy apps to `default` or `kube-system`. [GOK ch. 3; KBP ch. 2, 8]
- **Block cross-environment traffic;** a QA misconfig can otherwise send traffic to prod. [GOK ch. 3] → **security-audit**
- **Multicluster for blast radius, compliance, hard multitenancy, regions or special hardware:** 500 apps on one cluster puts 100% at risk; five clusters cap it at 20%. Hostile tenants need dedicated clusters. [KBP ch. 12]
- **One cloud account per environment** rather than IAM-only separation; "Many teams have gotten IAM permissions wrong". Isolate compliance scope (a PCI-only environment). [FDSD ch. 6]
- **Shared dev cluster with namespace per developer** costs about a third of cluster-per-developer; annotate owners and reap TTL namespaces automatically — "Developers will have bad hygiene about deleting unused things." [KBP ch. 2]
- **Know which objects cost money** (Service type LoadBalancer) before letting users self-serve them. [GOK ch. 6]
- **Shared compute pools let batch soak up serving slack;** cap accidents with quotas (an 8,000-worker debug run, 1,000 VMs left over vacation). [SEG ch. 25] → `capacity-and-load-testing.md` §8
- **Dedicated tainted node pools for GPUs and batch,** autoscaled so costly hardware isn't idle. [KBP ch. 8, 14]

## 5. Access, policy and governance

- **Once changes flow through Git, close direct write access to clusters.** Ops shifts from making changes to building automation and reviewing PRs; a ticket-taking infra team "will quickly become a bottleneck, no matter how many members it has". [GOK ch. 1, 6] → `infrastructure-as-code-and-gitops.md` §7
- **Scope the GitOps operator to the team's namespaces and resource kinds,** not cluster-admin; multi-tenant via projects or per-team operators; teams self-onboard by PR. [GOK ch. 6, 9, 11]
- **Policy at admission as a paved-road linter** (no public Services, trusted registries only, limits required, HTTPS-only ingress), rolled out in warn/dry-run/audit before deny, with an opt-out for advanced users. [KBP ch. 11, 15]
- **Admission webhooks fast and dependency-free, scoped by namespace selector, never on system namespaces;** choose `failurePolicy` deliberately and alert when fail-open skips policy. "As a tenet, you should never have any rules that apply to all resources in the cluster." [KBP ch. 17]
- **Avoid mutating policies where a declarative fix exists** ("a cloud native antipattern"). [KBP ch. 11]
- **RBAC over ABAC or authorization webhooks** — an unreachable authz webhook "would be devastating for a cluster". Check with `kubectl auth can-i`. [KBP ch. 17]
- **Review third-party operators' RBAC before installing;** run posture scanners periodically. [KBP ch. 19] → **security-audit**
- **Replace SSH with audited, ACL'd admin APIs.** [SRE ch. 7]
- **Tag resources by owner so incidents can escalate fast.** [HK ch. 10; BEDM ch. 14]

## 6. Cluster lifecycle and state

- **Stay on supported Kubernetes versions;** old ones get no patches. Know the shared-responsibility line: on EKS AWS publishes fixed images, you roll them out; your controllers and CNI are yours to patch. [KBP ch. 10; HK ch. 10]
- **Upgrade by moving services to a freshly upgraded cluster** where in-place upgrades are risky. [BM ch. 8]
- **Provision clusters with IaC and add-ons via GitOps** so no cluster is a snowflake. [KBP ch. 12] → `infrastructure-as-code-and-gitops.md`
- **Consensus stores (etcd) run five replicas where maintenance overlaps failures,** never six; spread across failure domains; back up snapshots elsewhere — "two failure domains that you can never escape: the software itself, and human error". Monitor leader existence, leader changes and lagging members. [SRE ch. 23] → `backups-and-disaster-recovery.md` §8
- **Default StorageClass; keep volumes and pods in the same zone; set reclaim policy deliberately.** StatefulSets only when identity or ordering is needed; PVCs outlive them. [KBP ch. 16]
- **Operators:** vendor ones first; yours clean up via owner references and finalizers, publish status and SLIs, and don't install other operators. [KBP ch. 21] → `toil-and-automation.md` §6
- **Plan IP space up front** (pod CIDR for max nodes × 110 pods; reserve surge for upgrades); private subnets across AZs. [KBP ch. 9; FDSD ch. 7]
- **Node health:** Node Problem Detector, taint-based eviction of degraded nodes, collect kubelet/control-plane logs, own node log rotation. [LiA ch. 8; KBP ch. 8]

## 7. Networking and discovery

- **Never hardcode IPs or hostnames:** "Every place I’ve worked that hardcoded IP addresses ... had frequent bugs and outages". Use service discovery; ExternalName or selector-less Services for external dependencies. [FDSD ch. 7; SEG ch. 25; KBP ch. 9, 13]
- **Private networks by default;** expose only locked-down load balancers and bastions; no default VPC in production. [FDSD ch. 7] → **security-audit**
- **ClusterIP by default; one standardized, HA ingress controller with headroom;** consider the Gateway API for multi-tenant routing. [KBP ch. 9; MP ch. 12]
- **Service mesh only at scale and for features you need** ("if you’re a tiny startup, it’ll only slow you down"); prefer a CNI if you only need mTLS; check observability survives the CNI choice. [FDSD ch. 7; KBP ch. 9]
- **Roll out network policies gradually** (ingress first, then egress, default-deny per protected namespace). [KBP ch. 9]
- **Prefer managed load balancers.** [FDSD ch. 3]

## 8. Developer experience

- **Developer workflow KPIs:** onboarding from nothing to the app at HEAD "running in less than half an hour", PR-to-running time, test time, flakiness. [KBP ch. 2]
- **Standard bootstrap per repo** (setup script, devcontainer) instead of stale instructions; templates or generators for new services (repo, CI, ownership, permissions). [KBP ch. 2; BEDM ch. 14]
- **Self-service tools over admin-run CLIs;** an ownership registry first. [BEDM ch. 14]
- **Extend Kubernetes (CRDs, admission, plug-ins) for general platforms; hide it only for narrow domains;** let users export to a plain container image; "You will always regret the decision to build a walled garden." [KBP ch. 15]
- **Configuration UX:** "our ideal configuration is no configuration at all"; safe and dynamic defaults; escape hatches. [SRW ch. 14]
- **Provide central logging and monitoring** — `kubectl logs` is "limited in length and is not particularly searchable". [KBP ch. 2]
- **A reusable "path to prod" library** owned by a DevX team commoditizes continuous deployment. [CDep Motability]
- **Self-service provisioning multiplies output** (REA: 2 services in 3 months → 70+ in 18 months). [BM ch. 8]

## 9. Cluster fire drills and security operations

- **Measure, don't assume:** monitor every cluster component; use quiet periods for hands-on fire drills (contain, observe, capture). [HK ch. 10] → `capacity-and-load-testing.md` §7
- **Ship API-server audit logs off-cluster** so an attacker can't erase them; enabling audit alone isn't enough. [HK ch. 9; KBP ch. 19] → `observability.md` §11
- **Runtime detection is an operated system** (Falco/eBPF agents need maintenance and signature updates); run agents on hosts, not inside lean app containers. [HK ch. 9; SDO ch. 9] → **security-audit**
- **Rebuild compromised nodes from images; never patch in place.** [SDO ch. 10] → `incident-response-and-postmortems.md` §8

## 10. Disagreements and Apply lines

| Debate | Positions | Apply |
|---|---|---|
| Health check depth | MP: health endpoint checks DB/broker; KBP: shallow liveness | Liveness = process can make progress; readiness may check critical dependencies; never restart pods because a shared dependency is down. |
| Kubernetes by default? | BM: overkill for small teams; FDSD: PaaS first; GOK/KBP assume it | Managed PaaS/FaaS or a managed container service first; Kubernetes once several teams need a shared substrate and you can staff it. |
| Requests == limits | KBP: start Guaranteed for predictability; SEG: bin-pack, batch soaks slack | Guaranteed for latency-critical serving; burstable for batch and dev. |
| One cluster vs many | SEG: shared pools per region; KBP: multicluster for blast radius | One or few shared clusters per region and environment; split for compliance, hostile tenants or blast-radius limits. |
| Mandate vs earn the platform | SRW: mandatory managed platform for new services; DOH: don't mandate | Mandate only security and compliance baselines; win the rest on usability. |
| Central vs per-team GitOps operator | GOK: Argo central at scale; Flux per team | Central multi-tenant operator in large orgs; per-team when teams own clusters. |
| Serverless vs containers | FDSD/MP: serverless first; SEG: Borg for most, serverless for small teams | Serverless for spiky or low-traffic stateless work; containers when you need control over latency, connections or runtime. |
