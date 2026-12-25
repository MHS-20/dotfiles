# Observability

What to measure, golden signals and RED/USE, metrics design (counters, histograms, labels, cardinality), structured logging and log pipelines, tracing and correlation IDs, black-box probing and synthetic transactions, dashboards, change annotations, retention and cost, and running the monitoring stack itself. Alert rules and paging → `alerting-and-on-call.md`. SLI choice → `slos-and-error-budgets.md`. Percentile math, latency budgets and profiling → **performance** `measuring-and-percentiles.md`, `benchmarking-and-profiling.md`. Security detection content and PII in logs → **security-audit** `data-privacy-and-logging.md`.

Format: **Rule** → *Why* →. Quotes are verbatim from the book.

Contents: 1. Purpose and scope · 2. What to measure · 3. Metrics design · 4. Logging · 5. Log pipelines · 6. Tracing and correlation · 7. Black-box probing and synthetics · 8. Dashboards and change annotations · 9. Retention and cost · 10. Running the monitoring stack · 11. Kubernetes specifics · 12. Disagreements and Apply lines

## 1. Purpose and scope

- **Notice problems before users do.** "Your monitoring, logs, and alerting are valuable only insofar as they help you notice problems before your customers do."
- **Observability is designed in, not bolted on:** "Observability is a system capability, like reliability, scalability, or security, that must be designed and implemented into the system". Instrument every increment from its first deploy; added later it "can require a redesign of the code".
- **Instrument every feature:** "If it was important enough for an engineer to implement, then it is important enough to generate enough production telemetry".
- **Signals say something is wrong; logs and traces say why** — "signals showing a highly saturated system won’t tell you why the system is saturated". Match pillar to failure: metrics catch saturation, traces localize a slow hop, logs catch data-driven exceptions.
- **Proactive monitoring predicts performance:** "Proactive monitoring was strongly related to performance and job satisfaction"; MTTR correlates with version control and monitoring.
- **Every metric needs a purpose.** "Resist the temptation of exporting a handful of metrics just because they are easy to generate." Remove rules and signals not used by any dashboard or alert ("rarely exercised (e.g., less than once a quarter...)").
- **Start small, grow:** basic logging, availability and golden signals first; tracing later (sooner if managed). "I’ve rarely felt like I had too much monitoring data".
- **Better observability doesn't replace pre-deploy testing:** production incidents stay costly "even with excellent instrumentation and tooling".

## 2. What to measure

- **Four golden signals for services: latency, traffic, errors, saturation.** Track error latency separately ("a slow error is even worse than a fast error!"); count implicit errors ("HTTP 200 success response, but coupled with the wrong content") and policy errors (slower than 1 s).
- **RED for services, USE for infrastructure;** complementary.
- **Saturation of every constrained resource** — hard limits (RAM, disk, CPU quota) and soft (file descriptors, thread pools, queue wait, heap, goroutines); "many systems degrade in performance before they achieve 100% utilization".
- **Every direct dependency:** latency, response codes and bytes per peer and method, instrumented once in the RPC client library.
- **All status codes and quota/rate-limit denials;** errors as 4xx/5xx, never an error inside a 2xx body.
- **Intended changes:** binary version, flags, dynamic config version; tag all telemetry with the deployed version.
- **Five levels:** business (sign-ups, orders, revenue), application, infrastructure, client (JS/mobile errors, Core Web Vitals, crash rate), and the delivery pipeline. *Why:* infra can look fine while the product is broken; LinkedIn spotted a webmail provider's outage before the provider did.
- **Business metrics with alerts on drops:** e.g. `placed_orders_total` rate below threshold; Tuesday-afternoon orders at 50% of weekly norm; a backdoored ATM entering maintenance mode at unscheduled times was caught by telemetry, not code review. Display only actionable metrics; store vanity ones.
- **Measure close to the client:** server logs miss requests that never arrive; Pokémon GO's refused proxy connections "wasn’t surfaced in the monitoring for inbound requests". Measure latency at both the load balancer and the service.
- **Localize slowness:** total latency, queue time (high → scale out) and processing time (high → optimize); not per-function.
- **Retry rates and per-reason drop counts** reveal bad retry behavior (but can be confused for a symptom).
- **Batch and pipeline jobs export in-flight progress,** not only end-of-run stats; data-freshness metrics via a shared library.
- **Consensus/stateful systems:** leader exists, leader changes, lagging replicas, proposal latency.
- **Security telemetry in the same tools:** failed vs successful logins, config and security-group changes, cloud audit trails. → **security-audit**
- **Postmortems ask which metric would have sped detection** and add it. → `incident-response-and-postmortems.md` §6

## 3. Metrics design

- **Distributions, not averages:** "Most metrics are better thought of as distributions rather than averages." Avg 100 ms at 1,000 rps can hide "1% of requests might easily take 5 seconds"; "the 99th percentile of one backend can easily become the median response of your frontend". Watch bimodal latency. → **performance** `measuring-and-percentiles.md`
- **Histograms with exponential buckets** (×3: 0–10, 10–30, 30–100, 100–300 ms; or 0.001…100 s with the top ≈ your timeout), in base units, labelled by a bounded error type.
- **Counters over gauges; sum of rates, not rate of sums.** "Computing the sum of rates instead of the rate of sums defends the result against counter resets or missing data"; never `rate()` a gauge.
- **Low-cardinality labels only:** "The key is to make sure each label is of low cardinality (having a small set of possible values)." Status code as a label, user IDs in logs/events; never latency as a label. Budget cardinality with recording rules and relabel allow-lists. Sizing: ~1 million series for 12 h at 1-minute resolution in under 17 GB RAM.
- **High-cardinality questions go to an event store** (Honeycomb-style) or scripted log queries linked from the alert.
- **Decide "user-impacting error" once, at request time, in a shared library** that writes both log and metric; SRW's per-service log scripts had many false positives.
- **Naming:** `level:metric:operation` recording rules (`dc:http_errors:ratio_rate10m`), standard names across services (not `ResponseTime` vs `RspTimeSecs`).
- **Resolution per purpose:** for 99.9%, probing "more than once or twice a minute is probably unnecessarily frequent"; scrape every 15–30 s; sample CPU per second into buckets if spikes matter.
- **Freshness:** "Data more than four to five minutes stale might significantly impact how quickly you can respond to an incident." Precompute heavy queries with recording rules.
- **Pull vs push:** pull keeps clients thin and makes scrape failure a health signal; push suits short-lived jobs (push gateway), firewalled or serverless targets. "can scale equally well, just with different solutions, tools, and best practices".
- **Make adding a metric one line of code on a shared dashboard;** "adding production telemetry didn’t feel as difficult as doing a database schema change" (Etsy: 800,000+ metrics).
- **Prefer OpenTelemetry** over proprietary agents.

## 4. Logging

- **Structured (JSON) logs with key-value context** (timestamp in UTC/RFC3339, service, host, level, request/correlation ID, version) in fixed fields; change the format at the source, not in the forwarder (agent-side reformatting caused "real production issues").
- **Use a logging framework driven by configuration,** per-package levels raisable during incidents; never print statements, never a debugger on production.
- **Agree level definitions team-wide:** "imagine being woken up at 4 AM. Low printer toner is not an ERROR." Run at Info/Warn; Debug only conditionally and carefully — "Nothing is worse than causing a worse incident or outage in the process of investigating an outage."
- **Log what you'd need for the hardest bug:** every error, the unexpected-but-handled path (retries, fallbacks), the values that chose the path; "Generally, too little information is a lot worse than too much." Not play-by-play.
- **Log significant events (Chuvakin/OWASP list):** auth decisions, access, privileged changes, data changes, invalid input, resource limits, start/stop, faults, circuit-breaker trips, backup success/failure.
- **Attach error codes linked to resolution guidance;** enforce allocation in CI. → `alerting-and-on-call.md` (playbooks)
- **No whole objects, PII, passwords or connection strings;** log a record ID instead. → **security-audit**
- **Don't catch-log-rethrow** (duplicate events, notification storms); send exceptions to an exception tracker that de-duplicates ("A service should rarely log an exception").
- **Single-line events;** stack traces in one event or a separate file.
- **Audit events (compliance records) are separate from technical logs** and routed to audit-suited storage.
- **Write a short team logging guide** and enforce it with a thin wrapper.
- **Common clock:** NTP, UTC, no DST; still don't order cross-machine events by timestamp — use tracing.

## 5. Log pipelines

- **Aggregate logs centrally before anything else;** "you should view implementing a log aggregation tool as a prerequisite for implementing a microservice architecture." Unify all layers so cross-component cause and effect is visible.
- **Layers:** collection → broker (Kafka for durability) → small single-purpose consumers → storage (hot index, cold archive) → access. Start small.
- **Light agent at the edge, heavy processing on aggregators;** agents push outward rather than exposing host filesystems.
- **Durability settings, not defaults:** persist tail position (`pos_file`), file buffers for events that must survive crashes, `flush_at_shutdown true`, time-based flush with size limits, bounded retries with exponential backoff (avoid retry forever), a deliberate overflow policy (default throws away events), and a secondary local output for every forwarder.
- **Auto-restart collectors and keep log files filling slower than the collector's recovery time,** or rotated lines are lost.
- **Don't ship over UDP syslog** for events you can't lose (size limits, loss, no ordering).
- **Order routing rules deliberately;** "Catch-all directives should be late in the configuration." Deep-copy before branches mutate records (mask PII for most stores, raw for security).
- **Validate pipeline config before deploying** (`--dry-run`) and give every config a standard error pipeline so failures aren't silently dropped.
- **Don't build a separate security log pipeline;** co-own the central one. Buy before building: nobody builds a reliable high-scale pipeline in under six months.
- **Search index isn't the source of truth;** keep originals so you can re-index.
- **Derive metrics in the pipeline** (counts per pattern, segfaults per hour) instead of querying raw events later.

## 6. Tracing and correlation

- **Generate a correlation ID at the edge from day one,** propagate it on every call, log it in a fixed field: "Easy to do at the start and hard to retrofit later".
- **Distributed tracing with propagated context (W3C/B3) and trace IDs in every log line;** instrument via interceptors, not business code; OpenTelemetry SDKs.
- **Plan tracing early:** gaps make traces unusable; a mesh sidecar can emit spans for code you can't change.
- **Sample, and know its cost:** 100 QPS already means >1,000 spans; Jaeger default 1 in 1,000; keep all errors, sample successes; shorter retention than logs.
- **Debug unknown-unknowns by iterating on high-cardinality events:** latency heatmap → spike → correlated route → user → trace → slow query.

## 7. Black-box probing and synthetics

- **Black-box for paging, white-box for debugging and imminent problems.** White-box alone: "the queries that never make it due to a DNS error are invisible... You can only alert on the failures that you expected."
- **Probe from outside, from several regions, with a second-location confirmation** (not only in-house tooling the outage could break).
- **Probers validate payload, record what they got on failure, and probe both the load-balanced frontend and each backend** to localize.
- **Synthetic transactions for key journeys** (insert a fake event every minute, alert if not processed) using known fake users; guard side effects — production test orders once delivered "a large number of washing machines".
- **Reuse the release test suite as production probers** to tell your regressions from upstream ones.
- **Read-only probers;** write-probers alter production.
- **Synthetics can be unnecessary when real traffic is high and steady.**

## 8. Dashboards and change annotations

- **Overlay deploys, config pushes, flag flips, maintenance and backup windows on every graph:** "a working computer system tends to remain in motion until acted upon by an external force". Log changes "at all layers of the stack".
- **SLIs on the landing page;** dashboards per audience; drill-down by version, machine, request type.
- **Avoid the wall of graphs;** design for time to resolution; normal-or-not "shouldn’t take more than a glance".
- **Build a new graph in minutes during an incident;** keep raw grep access. "If it takes you 12 hours of development to create one new graph, chances are you won’t be able to use this solution while firefighting".
- **Self-service access without tickets or production credentials;** radiate dashboards on office screens; LinkedIn's CPU graph once took a ticket and 30 minutes.
- **Every new service ships with a dashboard and tests that confirm it works.**
- **Dashboards and monitors as code** in the service repo (rebuildable after disaster). → `infrastructure-as-code-and-gitops.md`

## 9. Retention and cost

- **Tiered retention:** raw metrics 7 days, 1-minute 30 days, 1-hour 1 year; searchable logs 30–45 days; archives for compliance in cold storage. Downsampling loses information you must choose in advance.
- **Keep raw security-relevant logs far longer than feels necessary:** a compromise older than the 90-day access-log retention was scoped only from a colleague's private copy; Glacier stored 10 TB for under $100/month.
- **Log processing should cost less than the app:** filter heartbeats at the edge, but "we don’t want to cut off that one event in a hundred that is important"; compress cross-WAN transfers; pre-aggregated metrics are cheapest.
- **CI/CD evidence retention** (SOC 2/PCI: 14 months to 7 years) in cheap external storage.

## 10. Running the monitoring stack

- **Monitoring must outlive what it monitors:** "Monitoring is so important that our monitoring systems need to be more available and scalable than the systems being monitored." Run it from a separate utility cluster or HA (Thanos), ≥2 global replicas.
- **Monitor the monitors:** collector health endpoints and metrics, scrape-failure (`up`) alerts, alert pipeline end-to-end tests. → `alerting-and-on-call.md` §8
- **Converge on one framework with default instrumentation** so "any new component you launch automatically has basic monitoring"; loosely coupled components ease migrations.
- **Monitoring and alert config as code, reviewed and tested.**
- **Buy alerting and visualization** ("a tough call to justify building your own alerting system"); prefer managed log and metric stores at scale.
- **Monitoring tools are production systems and attack targets** (SolarWinds). → **security-audit**
- **Developers make services observable; the platform runs collection infrastructure.**

## 11. Kubernetes specifics

- **Monitor in layers and troubleshoot top-down:** nodes → control plane (etcd latency) → add-ons (autoscaler, ingress) → apps. Sources: cAdvisor, metrics-server, kube-state-metrics, custom metrics API.
- **Collect node, control-plane, audit and app logs;** ship API-server audit logs off-cluster so an attacker can't erase them.
- **GitOps apps have two statuses: sync and health.**
- **Logs:** stdout to a DaemonSet collector is the default; sidecars for file-logging apps or richer context. See §12.
- **Enrich container logs with pod, namespace and labels.**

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
