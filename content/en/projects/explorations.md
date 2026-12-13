---
description: "A dated technology radar for data, inference, agents and platforms: upstream changes, adoption conditions, trade-offs and the next evidence to collect."
hide:
  - toc
icon: material/microscope
---

<!-- markdownlint-disable MD013 -->

# :material-microscope: Tech Radar

> A technology radar with adoption conditions and a testable next step.

I track changes that can alter a platform decision: interoperability,
operational cost, recovery, security and developer effort. The recommendations
below are my architectural assessment of the linked upstream material.

<p class="research-meta">Sources reviewed · December 2026 · Revisit when a dependency, workload or protocol changes</p>

<div class="reading-panel" markdown="block">

## Decision radar

**Use** means a foundation for the stated scope. **Trial** means an isolated
pilot against a baseline. **Evaluate** means evidence is still needed before
it becomes a platform dependency.

A short recommendation first; the full reasoning and sources follow.

<div class="comparison-source" data-comparison="radar" markdown="block">

<div class="comparison-entry" data-group="data" data-category="Data" data-position="use" data-label="Use selectively" data-summary="Start with local files; share table formats only when every chosen tool preserves the data correctly." markdown="block">

<span id="data-portability-has-to-be-tested"></span>

### Local analytics, Iceberg v3 and DuckLake

[Iceberg v3](https://iceberg.apache.org/spec/) adds deletion vectors,
row lineage and new types. Check support in each reader and writer.
[DuckLake 1.1](https://ducklake.select/2026/10/21/ducklake-11/) coordinates
shared table metadata through SQL, including a PostgreSQL catalog.
Test the catalog migration separately from the DuckDB upgrade.

[DuckDB 2.0.1](https://duckdb.org/2026/11/20/announcing-duckdb-201) is in
the LTS series. Test remote clients with a pinned Quack protocol version.
[DuckDB Scales](https://duckdb.org/2026/12/01/duckdb-scales) is available
in Amazon Athena. The announced open-source release is still pending,
so I would evaluate it separately from the embedded engine.

**My position:** Start local development with DuckDB/Polars and Parquet.
Choose Iceberg when its engine ecosystem is the requirement; trial DuckLake
when its catalog model simplifies the intended deployment.

**Next test:** Run the same insert/delete/schema-change workload through
every intended engine, then restore from backup. Record decimal and timestamp
semantics, snapshot behavior, concurrent commits and permissions. Reject a
migration that requires silent data coercion or an unsupported writer.

</div>

<div class="comparison-entry" data-group="data" data-category="Data" data-position="trial" data-label="Trial migration" data-summary="Test an existing project first; check release maturity, integrations and a safe return to the previous version." markdown="block">

### dbt v2 and Fusion {#dbt-core-v2-and-fusion}

Two distributions share the Rust engine. The [licensing FAQ](https://www.getdbt.com/licenses-faq)
distinguishes the Apache-2.0 `dbt-oss` runtime from the product build
that includes static analysis, LSP features and `dbt lint`. The
[adapter matrix](https://docs.getdbt.com/docs/supported-data-platforms?version=2.0)
lists five generally available adapters, including DuckDB on the CLI.
Spark is in public preview on the CLI and ClickHouse is in beta.

**My position:** Trial against an existing project before changing its
production runner. Compare adapter support, custom materializations, Python
models, macros, artifact consumers and CI behavior. Keep the previous runtime
available until output equivalence and rollback are demonstrated.

</div>

<div class="comparison-entry" data-group="data" data-category="Data" data-position="evaluate" data-label="Evaluate" data-summary="Prove that fresher data and reliable recovery justify another service to operate." markdown="block">

### Streaming lakehouses

Fluss documents tiering into lake storage and a Flink-based service connecting
fresh data with historical Iceberg snapshots. Supported integrations and
constraints differ between the released and development documentation.
[Fluss lakehouse storage](https://fluss.apache.org/docs/maintenance/tiered-storage/lakehouse-storage/),
[Iceberg integration](https://fluss.apache.org/docs/streaming-lakehouse/datalake-formats/iceberg/).

**My position:** Evaluate against the simpler CDC → durable log → lakehouse
path. Require event-time correctness, backpressure, duplicate handling,
schema-change recovery and a measured freshness target. A new stateful tier
must earn its storage and operational cost.

</div>

<div class="comparison-entry" data-group="data" data-category="Data" data-position="trial" data-label="Trial" data-summary="Add a query engine for fresh data only when scheduled, file-based processing is not enough." markdown="block">

### Analytical serving and orchestration

ClickHouse 26.8 introduces [pipelined SQL](https://clickhouse.com/blog/pipelined-sql-26.8),
a way to express transformations in stages. This is a dialect extension,
not a guarantee of faster queries. Kafka/Flink process events; Airflow
coordinates tasks: they do not solve the same workload.

**My position:** Trial Kafka → Flink → ClickHouse when fresh queries justify
a serving engine. Keep batch over Parquet/DuckDB as the baseline. Measure late
events, duplicates, lag, replay and rebuilding the destination, including
on-call effort. The [medallion pattern](https://docs.databricks.com/aws/en/lakehouse/medallion)
separates received, validated and business-ready data; it does not require
three physical copies when they add no value.

</div>

<div class="comparison-entry" data-group="ai" data-category="Inference" data-position="trial" data-label="Trial" data-summary="Accept a speed-up only if answer quality, response times and total cost still meet the same goals." markdown="block">

### Inference: optimize useful work

Disaggregated prefill/decode, KV-aware routing, prefix reuse and speculative
decoding address different bottlenecks. Separating workers can isolate long
prefill from decode, but adds transfer and capacity coordination; speculative
decoding depends on draft acceptance and compatible execution.
[Dynamo performance tuning](https://docs.dynamo.nvidia.com/dynamo/kubernetes/operations/performance-tuning).

**My position:** Start with one well-instrumented server or an API baseline.
Evaluate one change at a time. Model selection comes from a versioned task set,
license requirements and hardware constraints, rather than a permanently
“best” model list.

**Next test:** Sweep arrival rate and concurrency using cold and warm caches.
Report quality, TTFT, inter-token latency, p95/p99, rejected requests, queueing
and cost per successful task. Check per-tenant cache isolation. A faster median
with worse tail latency or quality does not pass the same acceptance gate.

</div>

<div class="comparison-entry" data-group="ai" data-category="Agents" data-position="trial" data-label="Trial upgrades" data-summary="Upgrade only after testing permissions, compatibility and retries that might repeat an action." markdown="block">

<span id="agents-protocols-state-and-authority"></span>

### MCP 2026-07-28 and A2A 1.0

MCP’s July release moves to a stateless protocol core, changes discovery and
request handling, adds routing headers and hardens authorization. Application
state still needs an explicit home. A2A 1.0 defines cross-agent communication;
it serves a different boundary from tool access.
[MCP release notes](https://blog.modelcontextprotocol.io/posts/2026-07-28/),
[A2A 1.0 announcement](https://a2a-protocol.org/dev/blog/2026/03/12/a2a-protocol-ships-v10-production-ready-standard-for-agent-to-agent-communication/).

**My position:** Pin a tested client/server pair and migrate deliberately.
Do not carry an old transport-session design into a new protocol unchanged.
Add A2A when ownership spans runtimes, and keep permissions explicit per tool.

**Next test:** Expired or wrong-audience credentials, identity mix-ups,
tenant crossing, cancellation, duplicate requests and a restart around an
approved side effect. A protocol or output schema alone cannot make model
reasoning deterministic or prevent an execution loop.

</div>

<div class="comparison-entry" data-group="ai" data-category="Agents" data-position="evaluate" data-label="Evaluate" data-summary="Keep memory only if it finds useful information, respects deletion and stays within explicit permissions." markdown="block">

### Memory and assisted remediation

Persistent memory is useful only if it improves retrieval and remains
governable. A retained wrong fact can repeatedly contaminate later tasks.
For remediation, the first useful output is a bounded, reproducible diagnosis
and a reviewable patch.

**My position:** Begin with explicit session context and lexical/vector
retrieval. Trial graph memory when relationship queries justify extraction
cost. Keep provenance, validity dates, tenant filters and deletion propagation.
Test prompt injection through documents, tool results and memory.
[OWASP LLM application risks](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/tree/main/2026/final).

**Next test:** Compare with a memory-free baseline on held-out tasks, delete
a source and verify it cannot return, then replay an incident in an isolated
environment. Production remediation requires explicit permissions, validation
and review before writes.

</div>

<div class="comparison-entry" data-group="ai" data-category="Evaluation" data-position="use" data-label="Use" data-summary="Check real task outcomes and failure cases; compare AI scoring with human judgment." markdown="block">

### Evaluation: measure outcomes, calibrate judges

Agent evaluations need both task-level outcomes and operational failure tests.
Code assertions, model rubrics and human review serve different purposes;
model judges need calibration. The evaluation harness itself can introduce
shared state or grading errors.
[Agent evaluation methodology](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents).

**My position:** Use deterministic checks for permissions, schemas, data
integrity and known outcomes. Use model judges for subjective dimensions with
a documented rubric and human reference labels. Report failed trials and
variance; track capability improvements separately from regression protection.

**Next test:** Hold out data by source and time, replay representative failures,
and compare judges against human labels. Public benchmarks can supply task
ideas; a leaderboard score does not establish fitness for a private workflow.

</div>

<div class="comparison-entry" data-group="platform" data-category="Platforms" data-position="trial" data-label="Trial" data-summary="Add shared GPU scheduling and routing only when several teams need them and can recover from failures." markdown="block">

### Platforms: schedule, route and recover

Kubernetes DRA allocates devices through claims and drivers; an inference
gateway chooses endpoints using serving-specific information. These are
separate control layers, with their own compatibility requirements.
[Kubernetes DRA](https://kubernetes.io/docs/concepts/resource-management/dynamic-resource-allocation/),
[Gateway API Inference Extension](https://gateway-api-inference-extension.sigs.k8s.io/).

**My position:** Trial when several teams share a serving fleet. Start from
documented driver and gateway support, workload identity, admission controls,
image provenance and a restore procedure. A single service may need much less.

**Next test:** Driver failure, drained GPU nodes, lost capacity, model rollback,
noisy neighbors and denied admission. Policy checks on a Terraform/OpenTofu
plan complement runtime drift detection; neither observes the whole system.
See the [production gates](blueprints.md#production-readiness-gates).

</div>

<div class="comparison-entry" data-group="platform" data-category="Observability" data-position="use" data-label="Use" data-summary="Connect each request to its outcome and cost, without exposing sensitive content." markdown="block">

### Observability and cost: version the contract

Pin [OpenTelemetry GenAI conventions](https://github.com/open-telemetry/semantic-conventions-genai)
with the instrumentation and check stability per signal.
[FOCUS 1.5](https://focus.finops.org/docs/specification/v1-5/) adds details
for model pricing and request attribution. Check which fields the provider
exports and connect each charge to the outcome recorded by the application.

**My position:** Correlate request identity, model/route revision, tokens,
latency, outcome and allocated cost. Redact prompts and tool payloads by
default. Control metric cardinality, sampling, retention and telemetry expense.

**Next test:** Reconcile a representative bill with traces, including retries,
cache hits, idle GPUs and egress. Enforce request budgets in execution code,
and flag unattributed cost explicitly. Continue the experiments in
[Research Labs](labs.md#evidence-contract).

</div>

</div>

</div>

## Release channels to watch {#release-watch}

These release lines guide my next tests. I pin the exact build for each trial.

| Technology | Reviewed version | Next check |
| :--- | :--- | :--- |
| [DuckDB](https://duckdb.org/2026/11/20/announcing-duckdb-201) | 2.0.1 LTS | Check duplicate matches in updates and test remote clients separately. |
| [DuckLake](https://ducklake.select/2026/10/21/ducklake-11/) | 1.1 | Migrate a catalog copy and compare concurrent reads and writes. |
| [dbt](https://github.com/dbt-labs/dbt/releases/tag/v2.0.15) | 2.0.15 | Compare adapters, macros and artifacts with the 1.12 line. |
| [Apache Kafka](https://kafka.apache.org/blog/2026/10/22/apache-kafka-4.4.0-release-announcement/) | 4.4.0 | Rehearse broker and client upgrades, recovery and state compatibility. |
| [Apache Airflow](https://airflow.apache.org/docs/apache-airflow/3.4.1/release_notes.html) | 3.4.1 | Test providers and XCom serialization. Check Composer and MWAA release schedules separately. |
| [ClickHouse](https://presentations.clickhouse.com/2026-release-26.8/) | 26.8 LTS | Compare pipelined SQL with a batch baseline before trying the [26.11 stable line](https://github.com/ClickHouse/ClickHouse/releases/tag/v26.11.19.9-stable). |
| [Polars](https://github.com/pola-rs/polars/releases/tag/py-2.2.0) | 2.2.0 (Python) | Run the same local transformations and check output schemas and types. |
| [Apache Fluss](https://github.com/apache/fluss/releases/tag/v1.0.0) | 1.0.0 | Recover a stream while data is moving into lake storage. |
| [FOCUS](https://focus.finops.org/docs/specification/v1-5/) | 1.5 | Reconcile model charges with successful tasks and retries. |
