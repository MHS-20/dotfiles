# Observability

What to measure, golden signals and RED/USE, metrics design (counters, histograms, labels, cardinality), structured logging and log pipelines, tracing and correlation IDs, black-box probing and synthetic transactions, dashboards, change annotations, retention and cost, and running the monitoring stack itself. Alert rules and paging → `alerting-and-on-call.md`. SLI choice → `slos-and-error-budgets.md`. Percentile math, latency budgets and profiling → **performance** `measuring-and-percentiles.md`, `benchmarking-and-profiling.md`. Security detection content and PII in logs → **security-audit** `data-privacy-and-logging.md`.

Format: **Rule** → *Why* → [source]. Quotes are verbatim from the book.

Contents: 1. Purpose and scope · 2. What to measure · 3. Metrics design · 4. Logging · 5. Log pipelines · 6. Tracing and correlation · 7. Black-box probing and synthetics · 8. Dashboards and change annotations · 9. Retention and cost · 10. Running the monitoring stack · 11. Kubernetes specifics · 12. Disagreements and Apply lines

## 1. Purpose and scope

- **Notice problems before users do.** "Your monitoring, logs, and alerting are valuable only insofar as they help you notice problems before your customers do." [SRW ch. 19; DDS ch. 14]
- **Observability is designed in, not bolted on:** "Observability is a system capability, like reliability, scalability, or security, that must be designed and implemented into the system". Instrument every increment from its first deploy; added later it "can require a redesign of the code". [GOK ch. 8; CDep ch. 4; KBP ch. 3]
- **Instrument every feature:** "If it was important enough for an engineer to implement, then it is important enough to generate enough production telemetry". [DOH ch. 14]
- **Signals say something is wrong; logs and traces say why** — "signals showing a highly saturated system won’t tell you why the system is saturated". Match pillar to failure: metrics catch saturation, traces localize a slow hop, logs catch data-driven exceptions. [LiA ch. 1; MSiA App. D; EG ch. 6]
- **Proactive monitoring predicts performance:** "Proactive monitoring was strongly related to performance and job satisfaction"; MTTR correlates with version control and monitoring. [Acc ch. 11, App. B]
- **Every metric needs a purpose.** "Resist the temptation of exporting a handful of metrics just because they are easy to generate." Remove rules and signals not used by any dashboard or alert ("rarely exercised (e.g., less than once a quarter ...)"). [SRW ch. 4; SRE ch. 6]
- **Start small, grow:** basic logging, availability and golden signals first; tracing later (sooner if managed). "I’ve rarely felt like I had too much monitoring data". [FDSD ch. 10; BM ch. 10]
- **Better observability doesn't replace pre-deploy testing:** production incidents stay costly "even with excellent instrumentation and tooling". [DOH ch. 10]

## 2. What to measure

- **Four golden signals for services: latency, traffic, errors, saturation.** Track error latency separately ("a slow error is even worse than a fast error!"); count implicit errors ("HTTP 200 success response, but coupled with the wrong content") and policy errors (slower than 1 s). [SRE ch. 6; FDSD ch. 10]
- **RED for services, USE for infrastructure;** complementary. [KBP ch. 3; GOK ch. 8]
- **Saturation of every constrained resource** — hard limits (RAM, disk, CPU quota) and soft (file descriptors, thread pools, queue wait, heap, goroutines); "many systems degrade in performance before they achieve 100% utilization". [SRW ch. 4; SRE ch. 6]
- **Every direct dependency:** latency, response codes and bytes per peer and method, instrumented once in the RPC client library. [SRW ch. 4]
- **All status codes and quota/rate-limit denials;** errors as 4xx/5xx, never an error inside a 2xx body. [SRW ch. 3–4]
- **Intended changes:** binary version, flags, dynamic config version; tag all telemetry with the deployed version. [SRW ch. 4; CDep Maze; SRE ch. 8]
- **Five levels:** business (sign-ups, orders, revenue), application, infrastructure, client (JS/mobile errors, Core Web Vitals, crash rate), and the delivery pipeline. *Why:* infra can look fine while the product is broken; LinkedIn spotted a webmail provider's outage before the provider did. [DOH ch. 14; SWEG ch. 24; CDep ch. 4]
- **Business metrics with alerts on drops:** e.g. `placed_orders_total` rate below threshold; Tuesday-afternoon orders at 50% of weekly norm; a backdoored ATM entering maintenance mode at unscheduled times was caught by telemetry, not code review. Display only actionable metrics; store vanity ones. [MP ch. 11; DOH ch. 14–15, 23]
- **Measure close to the client:** server logs miss requests that never arrive; Pokémon GO's refused proxy connections "wasn’t surfaced in the monitoring for inbound requests". Measure latency at both the load balancer and the service. [SRE ch. 4; SRW ch. 2, 11; BM ch. 10]
- **Localize slowness:** total latency, queue time (high → scale out) and processing time (high → optimize); not per-function. [DDS ch. 14]
- **Retry rates and per-reason drop counts** reveal bad retry behavior (but can be confused for a symptom). [SRE ch. 22]
- **Batch and pipeline jobs export in-flight progress,** not only end-of-run stats; data-freshness metrics via a shared library. [SRE ch. 25; SRW ch. 13]
- **Consensus/stateful systems:** leader exists, leader changes, lagging replicas, proposal latency. [SRE ch. 23]
- **Security telemetry in the same tools:** failed vs successful logins, config and security-group changes, cloud audit trails. [DOH ch. 22; SDO ch. 7] → **security-audit**
- **Postmortems ask which metric would have sped detection** and add it. [DOH ch. 14; SRW ch. 4] → `incident-response-and-postmortems.md` §6

## 3. Metrics design

- **Distributions, not averages:** "Most metrics are better thought of as distributions rather than averages." Avg 100 ms at 1,000 rps can hide "1% of requests might easily take 5 seconds"; "the 99th percentile of one backend can easily become the median response of your frontend". Watch bimodal latency. [SRE ch. 4, 6, 22] → **performance** `measuring-and-percentiles.md`
- **Histograms with exponential buckets** (×3: 0–10, 10–30, 30–100, 100–300 ms; or 0.001…100 s with the top ≈ your timeout), in base units, labelled by a bounded error type. [SRE ch. 6; EG ch. 6]
- **Counters over gauges; sum of rates, not rate of sums.** "Computing the sum of rates instead of the rate of sums defends the result against counter resets or missing data"; never `rate()` a gauge. [SRE ch. 10; SRW ch. 4; EG ch. 6]
- **Low-cardinality labels only:** "The key is to make sure each label is of low cardinality (having a small set of possible values)." Status code as a label, user IDs in logs/events; never latency as a label. Budget cardinality with recording rules and relabel allow-lists. Sizing: ~1 million series for 12 h at 1-minute resolution in under 17 GB RAM. [SDI2 ch. 5; SRW ch. 4; DDS ch. 14; EG ch. 6; SRE ch. 10]
- **High-cardinality questions go to an event store** (Honeycomb-style) or scripted log queries linked from the alert. [BM ch. 10; FDSD ch. 10; SRW ch. 4]
- **Decide "user-impacting error" once, at request time, in a shared library** that writes both log and metric; SRW's per-service log scripts had many false positives. [SRW ch. 4]
- **Naming:** `level:metric:operation` recording rules (`dc:http_errors:ratio_rate10m`), standard names across services (not `ResponseTime` vs `RspTimeSecs`). [SRE ch. 10; BM ch. 10]
- **Resolution per purpose:** for 99.9%, probing "more than once or twice a minute is probably unnecessarily frequent"; scrape every 15–30 s; sample CPU per second into buckets if spikes matter. [SRE ch. 6; EG ch. 6]
- **Freshness:** "Data more than four to five minutes stale might significantly impact how quickly you can respond to an incident." Precompute heavy queries with recording rules. [SRW ch. 4]
- **Pull vs push:** pull keeps clients thin and makes scrape failure a health signal; push suits short-lived jobs (push gateway), firewalled or serverless targets. "can scale equally well, just with different solutions, tools, and best practices". [EG ch. 6; SDI2 ch. 5; DDS ch. 14]
- **Make adding a metric one line of code on a shared dashboard;** "adding production telemetry didn’t feel as difficult as doing a database schema change" (Etsy: 800,000+ metrics). [DOH ch. 14]
- **Prefer OpenTelemetry** over proprietary agents. [FDSD ch. 10; BM ch. 10; MSiA App. D]

## 4. Logging

- **Structured (JSON) logs with key-value context** (timestamp in UTC/RFC3339, service, host, level, request/correlation ID, version) in fixed fields; change the format at the source, not in the forwarder (agent-side reformatting caused "real production issues"). [FDSD ch. 10; BM ch. 10; SDO ch. 7; LiA ch. 10]
- **Use a logging framework driven by configuration,** per-package levels raisable during incidents; never print statements, never a debugger on production. [LiA ch. 1, 11; FDSD ch. 10; SRE ch. 12]
- **Agree level definitions team-wide:** "imagine being woken up at 4 AM. Low printer toner is not an ERROR." Run at Info/Warn; Debug only conditionally and carefully — "Nothing is worse than causing a worse incident or outage in the process of investigating an outage." [DOH ch. 14; LiA ch. 10; DDS ch. 14]
- **Log what you'd need for the hardest bug:** every error, the unexpected-but-handled path (retries, fallbacks), the values that chose the path; "Generally, too little information is a lot worse than too much." Not play-by-play. [LiA ch. 1, 10; DDS ch. 14]
- **Log significant events (Chuvakin/OWASP list):** auth decisions, access, privileged changes, data changes, invalid input, resource limits, start/stop, faults, circuit-breaker trips, backup success/failure. [DOH ch. 14; SWEG ch. 24; SDO ch. 7]
- **Attach error codes linked to resolution guidance;** enforce allocation in CI. [LiA ch. 1, App. D] → `alerting-and-on-call.md` (playbooks)
- **No whole objects, PII, passwords or connection strings;** log a record ID instead. [LiA ch. 10; ASDI ch. 2] → **security-audit**
- **Don't catch-log-rethrow** (duplicate events, notification storms); send exceptions to an exception tracker that de-duplicates ("A service should rarely log an exception"). [LiA ch. 10; MP ch. 11]
- **Single-line events;** stack traces in one event or a separate file. [LiA ch. 3]
- **Audit events (compliance records) are separate from technical logs** and routed to audit-suited storage. [LiA ch. 10; MP ch. 11]
- **Write a short team logging guide** and enforce it with a thin wrapper. [SWEG ch. 24]
- **Common clock:** NTP, UTC, no DST; still don't order cross-machine events by timestamp — use tracing. [LiA ch. 2; BM ch. 10]

## 5. Log pipelines

- **Aggregate logs centrally before anything else;** "you should view implementing a log aggregation tool as a prerequisite for implementing a microservice architecture." Unify all layers so cross-component cause and effect is visible. [BM ch. 10; LiA ch. 1; FDSD ch. 10]
- **Layers:** collection → broker (Kafka for durability) → small single-purpose consumers → storage (hot index, cold archive) → access. Start small. [SDO ch. 7; LiA ch. 7]
- **Light agent at the edge, heavy processing on aggregators;** agents push outward rather than exposing host filesystems. [LiA ch. 7]
- **Durability settings, not defaults:** persist tail position (`pos_file`), file buffers for events that must survive crashes, `flush_at_shutdown true`, time-based flush with size limits, bounded retries with exponential backoff (avoid retry forever), a deliberate overflow policy (default throws away events), and a secondary local output for every forwarder. [LiA ch. 3–4, 7]
- **Auto-restart collectors and keep log files filling slower than the collector's recovery time,** or rotated lines are lost. [LiA ch. 3]
- **Don't ship over UDP syslog** for events you can't lose (size limits, loss, no ordering). [LiA ch. 1; SDO ch. 7]
- **Order routing rules deliberately;** "Catch-all directives should be late in the configuration." Deep-copy before branches mutate records (mask PII for most stores, raw for security). [LiA ch. 2, 5]
- **Validate pipeline config before deploying** (`--dry-run`) and give every config a standard error pipeline so failures aren't silently dropped. [LiA ch. 3, 5]
- **Don't build a separate security log pipeline;** co-own the central one. Buy before building: nobody builds a reliable high-scale pipeline in under six months. [SDO ch. 13; SDI2 ch. 5]
- **Search index isn't the source of truth;** keep originals so you can re-index. [BM ch. 10]
- **Derive metrics in the pipeline** (counts per pattern, segfaults per hour) instead of querying raw events later. [DOH ch. 14; LiA ch. 6]

## 6. Tracing and correlation

- **Generate a correlation ID at the edge from day one,** propagate it on every call, log it in a fixed field: "Easy to do at the start and hard to retrofit later". [BM ch. 10; DDS ch. 14; SRE ch. 12]
- **Distributed tracing with propagated context (W3C/B3) and trace IDs in every log line;** instrument via interceptors, not business code; OpenTelemetry SDKs. [MP ch. 11; FDSD ch. 10; MSiA App. D]
- **Plan tracing early:** gaps make traces unusable; a mesh sidecar can emit spans for code you can't change. [MSiA App. D]
- **Sample, and know its cost:** 100 QPS already means >1,000 spans; Jaeger default 1 in 1,000; keep all errors, sample successes; shorter retention than logs. [EG ch. 6; BM ch. 10; GOK ch. 8]
- **Debug unknown-unknowns by iterating on high-cardinality events:** latency heatmap → spike → correlated route → user → trace → slow query. [FDSD ch. 10]

## 7. Black-box probing and synthetics

- **Black-box for paging, white-box for debugging and imminent problems.** White-box alone: "the queries that never make it due to a DNS error are invisible ... You can only alert on the failures that you expected." [SRE ch. 6, 10]
- **Probe from outside, from several regions, with a second-location confirmation** (not only in-house tooling the outage could break). [SRW ch. 3; FDSD ch. 10]
- **Probers validate payload, record what they got on failure, and probe both the load-balanced frontend and each backend** to localize. [SRE ch. 10, 12]
- **Synthetic transactions for key journeys** (insert a fake event every minute, alert if not processed) using known fake users; guard side effects — production test orders once delivered "a large number of washing machines". [BM ch. 10; SEG ch. 14]
- **Reuse the release test suite as production probers** to tell your regressions from upstream ones. [SEG ch. 23; OTTO]
- **Read-only probers;** write-probers alter production. [SEG ch. 14]
- **Synthetics can be unnecessary when real traffic is high and steady.** [CDep REA]

## 8. Dashboards and change annotations

- **Overlay deploys, config pushes, flag flips, maintenance and backup windows on every graph:** "a working computer system tends to remain in motion until acted upon by an external force". Log changes "at all layers of the stack". [SRE ch. 12; DOH ch. 14, 16]
- **SLIs on the landing page;** dashboards per audience; drill-down by version, machine, request type. [SRW ch. 4]
- **Avoid the wall of graphs;** design for time to resolution; normal-or-not "shouldn’t take more than a glance". [KBP ch. 3; CDep ch. 4]
- **Build a new graph in minutes during an incident;** keep raw grep access. "If it takes you 12 hours of development to create one new graph, chances are you won’t be able to use this solution while firefighting". [SDO ch. 7]
- **Self-service access without tickets or production credentials;** radiate dashboards on office screens; LinkedIn's CPU graph once took a ticket and 30 minutes. [DOH ch. 14]
- **Every new service ships with a dashboard and tests that confirm it works.** [DOH ch. 14]
- **Dashboards and monitors as code** in the service repo (rebuildable after disaster). [CDep N26; SRW ch. 4] → `infrastructure-as-code-and-gitops.md`

## 9. Retention and cost

- **Tiered retention:** raw metrics 7 days, 1-minute 30 days, 1-hour 1 year; searchable logs 30–45 days; archives for compliance in cold storage. Downsampling loses information you must choose in advance. [SDI2 ch. 5; KBP ch. 3; BM ch. 10; DDS ch. 14]
- **Keep raw security-relevant logs far longer than feels necessary:** a compromise older than the 90-day access-log retention was scoped only from a colleague's private copy; Glacier stored 10 TB for under $100/month. [SDO ch. 7]
- **Log processing should cost less than the app:** filter heartbeats at the edge, but "we don’t want to cut off that one event in a hundred that is important"; compress cross-WAN transfers; pre-aggregated metrics are cheapest. [LiA ch. 1–2, 6; EG ch. 6]
- **CI/CD evidence retention** (SOC 2/PCI: 14 months to 7 years) in cheap external storage. [GOK ch. 4]

## 10. Running the monitoring stack

- **Monitoring must outlive what it monitors:** "Monitoring is so important that our monitoring systems need to be more available and scalable than the systems being monitored." Run it from a separate utility cluster or HA (Thanos), ≥2 global replicas. [DOH ch. 14; KBP ch. 3; SRE ch. 10]
- **Monitor the monitors:** collector health endpoints and metrics, scrape-failure (`up`) alerts, alert pipeline end-to-end tests. [LiA ch. 3, 6; SRE ch. 10] → `alerting-and-on-call.md` §8
- **Converge on one framework with default instrumentation** so "any new component you launch automatically has basic monitoring"; loosely coupled components ease migrations. [SRW ch. 4; BM ch. 10]
- **Monitoring and alert config as code, reviewed and tested.** [SRE ch. 10; SRW ch. 4]
- **Buy alerting and visualization** ("a tough call to justify building your own alerting system"); prefer managed log and metric stores at scale. [SDI2 ch. 5; KBP ch. 3; DDS ch. 14]
- **Monitoring tools are production systems and attack targets** (SolarWinds). [BM ch. 10] → **security-audit**
- **Developers make services observable; the platform runs collection infrastructure.** [MP ch. 11; BM ch. 10]

## 11. Kubernetes specifics

- **Monitor in layers and troubleshoot top-down:** nodes → control plane (etcd latency) → add-ons (autoscaler, ingress) → apps. Sources: cAdvisor, metrics-server, kube-state-metrics, custom metrics API. [KBP ch. 3]
- **Collect node, control-plane, audit and app logs;** ship API-server audit logs off-cluster so an attacker can't erase them. [KBP ch. 3, 19; HK ch. 9]
- **GitOps apps have two statuses: sync and health.** [GOK ch. 9]
- **Logs:** stdout to a DaemonSet collector is the default; sidecars for file-logging apps or richer context. See §12. [KBP ch. 3; LiA ch. 7–8]
- **Enrich container logs with pod, namespace and labels.** [LiA ch. 8]

## 12. Disagreements and Apply lines

| Debate | Positions | Apply |
|---|---|---|
| Three pillars | LiA/GOK/MSiA: logs, metrics, traces; BM: events from which the rest are projected | Use the pillars as a checklist; design around questions you'll need to answer, not tools. |
| stdout logging | KBP/MP/SDO: stdout + DaemonSet; LiA: worst case for context | stdout + node agent with Kubernetes metadata by default; direct appender or sidecar when app context or delivery guarantees matter. |
| Log-derived metrics | DOH/LiA: count events into metrics; GOK: expensive, expose metrics directly | Instrument metrics in code; derive from logs only for legacy or third-party apps. |
| Pull vs push | EG/SDI2: both scale; DDS: pull + push gateway for batch | Pull by default; push for short-lived or unreachable jobs. |
| Anomaly detection | DOH: smoothing, K-S tests; BM/ASDI: be dubious, costly | Static SLO-based alerts first; anomaly detection only for seasonal business metrics with someone who owns the statistics. |
| Log retention | SDO: keep raw logs for years; KBP: 30–45 days searchable | Short hot retention, long cheap archive for security and audit logs. |
| Health checks that test dependencies | MP: health checks dependencies; KBP: not in liveness | Dependency checks belong in readiness or a separate status endpoint, never liveness. → `platform-and-cluster-operations.md` §3 |
