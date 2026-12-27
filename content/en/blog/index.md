---
title: "Blog · Technology comparisons"
description: "Practical technology comparisons: a short explanation, results and sources behind each recommendation."
hide:
  - toc
icon: material/post-outline
---

<!-- markdownlint-disable MD003 MD013 MD033 -->

# :material-post-outline: Technology comparisons

> Eleven architecture decisions, with versions, licenses and trade-offs for each tool.
> [How I rate tools](#how-i-rate-tools){ .comparison-jump }

## Storage and lakehouse {#storage-and-lakehouse .blog-group}

<div class="grid cards blog-grid" markdown>

* :material-database-outline: **Object storage**

    When do Garage, Silo or Ceph fit? Check S3 support, retention and recovery.

    [:octicons-arrow-right-24: Compare storage](object-storage.md)

* :material-table-multiple: **Lakehouse tables**

    How do Iceberg, Delta Lake and DuckLake handle changes from multiple writers?

    [:octicons-arrow-right-24: Compare formats](lakehouse-table-formats.md)

</div>

## Data pipelines {#data-pipelines .blog-group}

<div class="grid cards blog-grid" markdown>

* :material-access-point-network: **Event streaming**

    Can you replay orders that Kafka, JetStream, RabbitMQ or Pulsar consumers already processed?

    [:octicons-arrow-right-24: Compare event streams](event-streaming.md)

* :material-source-branch: **Workflow orchestration**

    What runs again after a failure in Airflow, Dagster, Kestra or Flyte?

    [:octicons-arrow-right-24: Compare orchestrators](workflow-orchestrators.md)

* :material-table-arrow-right: **Data transformation**

    Plan a model change and a backfill with dbt, SQLMesh, Dataform or Bruin.

    [:octicons-arrow-right-24: Compare tools](data-transformation.md)

</div>

## Databases {#databases .blog-group}

<div class="grid cards blog-grid" markdown>

* :material-database-search-outline: **OLAP databases**

    Which queries belong in DuckDB, ClickHouse, Trino or a shared warehouse?

    [:octicons-arrow-right-24: Compare OLAP engines](olap-databases.md)

* :material-vector-polyline: **Vector databases**

    Test filtered search, recall and memory with pgvector, Qdrant and Valkey Search.

    [:octicons-arrow-right-24: Compare vector search](vector-databases.md)

* :material-graph-outline: **Graph databases**

    Choose between Neo4j, JanusGraph and FalkorDB by traversal and deployment.

    [:octicons-arrow-right-24: Compare graph engines](graph-databases.md)

</div>

## Visualization and observability {#visualization-and-observability .blog-group}

<div class="grid cards blog-grid" markdown>

* :material-chart-box-outline: **BI and visualization**{ #business-intelligence }

    Who can query, share or export data in Superset, Metabase and Lightdash?

    [:octicons-arrow-right-24: Compare BI tools](business-intelligence.md)

* :material-pulse: **Observability**{ #observability }

    Trace an incident across metrics, logs and profiles with OpenTelemetry and Grafana.

    [:octicons-arrow-right-24: Compare telemetry tools](observability.md)

</div>

## AI infrastructure {#ai-infrastructure .blog-group}

<div class="grid cards blog-grid" markdown>

* :material-expansion-card: **LLM inference servers**

    Which of vLLM, SGLang, llama.cpp or Ollama should serve your model on your own GPUs?

    [:octicons-arrow-right-24: Compare inference servers](llm-inference-servers.md)

</div>

## How the tools fit together

A single order can pass through all four stages. If a report shows duplicate
sales, trace the order ID from the original record to the query that totals
revenue.

<figure class="architecture-diagram architecture-overview">
  <ol class="architecture-flow" role="list">
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">01</span>
      <strong class="architecture-stage__title">Storage and open tables</strong>
      <p>Keep the original order. Check which snapshot of the table the reporting job read.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">02</span>
      <strong class="architecture-stage__title">Events and jobs</strong>
      <p>Check whether a consumer read the same event twice or a retried job inserted the order again.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">03</span>
      <strong class="architecture-stage__title">Queries and reports</strong>
      <p>Check whether joining orders to line items counted the full order value once per item.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">04</span>
      <strong class="architecture-stage__title">Cross-cutting telemetry</strong>
      <p>Use traces and row counts from each stage to locate the first duplicate in the pipeline.</p>
    </li>
  </ol>
  <figcaption>Follow one order from source to report and reconcile the totals before rerunning the job.</figcaption>
</figure>

## How I rate tools

I score the fit described in each row on a scale of 1 to 5. Each criterion
contributes 0, 0.5 or 1 point. I check the upstream repository, releases and
documentation on the date shown in the article. The license column
identifies the edition I evaluated. Both permissive and copyleft licenses
qualify when approved by the OSI. I score what that edition lets the
operator do.

| Criterion | 1 point | 0.5 points | 0 points |
| :--- | :--- | :--- | :--- |
| **1. Maintenance** | Stable release in the last 6 months and ~100 commits in 90 days. | Stable release in the last 18 months, or fewer commits than that. | Nothing stable in 18 months, or an archived upstream. |
| **2. Open edition** | Covers the fit end to end, including day-two operations (healing, replication/HA, identity and access control, backup/restore, administration) with no paid gate. | Core works, but operational or governance features (SSO, RBAC, audit, replication, tiering, scrubbing/repair, admin console, distributed mode) sit in a paid edition or managed service. | No open-source license, or the open edition cannot serve the fit. |
| **3. Maturity and community** | Broad multi-organization community with a long production record (~10k stars and 5 years, or foundation governance with 5+ years of public releases). | Established but young, small, single-maintainer, in maintenance mode, or a foundation project with under 5 years of public releases. | No production record. |
| **4. Operating scope** | One process, library or extension with documented backup and restore. | Several roles or an external dependency (metadata DB, queue or object store), or backups that require taking the service offline. | A full platform with its own operating discipline. |
| **5. Interoperability** | Complete standard interfaces for the fit (S3, Iceberg REST, OTLP, SQL and drivers, Cypher or Gremlin). | Partial coverage or an ecosystem centered on one engine. | A proprietary interface only. |

**Score limits.** An archived repository caps the score at 1. A gap of
18 months without a stable release caps it at 2. The cap before general
availability is 2.5. I use the project's own production readiness statement,
including for 0.x releases. Archived or dormant tools appear in migration
notes so existing installations still have a reference.

Tables are sorted by score. Half a star represents half a point. The score
is an editorial judgment about readiness for the stated use case. Measure
performance and recovery with your own workload. I leave beta releases,
development-only tools and candidates still under review unscored.
