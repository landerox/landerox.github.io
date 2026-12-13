---
title: Blog
description: "Practical technology comparisons: a short explanation, results and sources behind each recommendation."
hide:
  - toc
icon: material/post-outline
---

<!-- markdownlint-disable MD003 MD013 MD033 -->

# :material-post-outline: Blog

> Nine comparisons of the tools that move, store and query data.
> [How I rate them](#how-i-rate-tools)

<div class="grid cards blog-grid" markdown>

* :material-database-outline: **Object storage**{ #storage-and-lakehouse }

    When do Garage, Silo or Ceph fit? Check S3 support, retention and recovery.

    [:octicons-arrow-right-24: Compare storage](object-storage.md)

* :material-table-multiple: **Lakehouse tables**

    How do Iceberg, Delta Lake and DuckLake handle changes from multiple writers?

    [:octicons-arrow-right-24: Compare formats](lakehouse-table-formats.md)

* :material-source-branch: **Workflow orchestration**{ #data-pipelines }

    What runs again after a failure in Airflow, Dagster, Kestra or Flyte?

    [:octicons-arrow-right-24: Compare orchestrators](workflow-orchestrators.md)

* :material-table-arrow-right: **Data transformation**

    Plan a model change and a backfill with dbt, SQLMesh, Dataform or Bruin.

    [:octicons-arrow-right-24: Compare tools](data-transformation.md)

* :material-database-search-outline: **OLAP databases**{ #databases }

    Which queries belong in DuckDB, ClickHouse, Trino or a shared warehouse?

    [:octicons-arrow-right-24: Compare OLAP engines](olap-databases.md)

* :material-vector-polyline: **Vector databases**

    Test filtered search, recall and memory with pgvector, Qdrant and Valkey Search.

    [:octicons-arrow-right-24: Compare vector search](vector-databases.md)

* :material-graph-outline: **Graph databases**

    Choose between Neo4j, JanusGraph and FalkorDB by traversal and deployment.

    [:octicons-arrow-right-24: Compare graph engines](graph-databases.md)

* :material-chart-box-outline: **BI and visualization**{ #business-intelligence }

    Who can query, share or export data in Superset, Metabase and Lightdash?

    [:octicons-arrow-right-24: Compare BI tools](business-intelligence.md)

* :material-pulse: **Observability**{ #observability }

    Trace an incident across metrics, logs and profiles with OpenTelemetry and Grafana.

    [:octicons-arrow-right-24: Compare telemetry tools](observability.md)

</div>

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

## Read across the platform

Storage preserves the inputs. Orchestration coordinates transformations.
Models feed analytical engines and BI; vector and graph retrieval answer
different questions. Observability helps investigate how the system behaves.
Follow the links between articles to choose the layers your application needs.

<figure class="architecture-diagram architecture-overview">
  <ol class="architecture-flow" role="list">
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">01</span>
      <strong class="architecture-stage__title">Storage and open tables</strong>
      <p>Object storage preserves immutable raw payloads while table formats and catalogs track snapshots, schema evolution and compaction.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">02</span>
      <strong class="architecture-stage__title">Orchestration and models</strong>
      <p>Schedulers coordinate retries and backfills while transformation frameworks test contracts and publish reproducible datasets.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">03</span>
      <strong class="architecture-stage__title">Serving and decision</strong>
      <p>OLAP engines and BI serve governed metrics; vector indexes and graph databases answer filtered similarity and multi-hop queries.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">04</span>
      <strong class="architecture-stage__title">Cross-cutting telemetry</strong>
      <p>Collectors, metrics, logs, traces and profiles expose saturation, errors and latency across every storage, pipeline and serving layer.</p>
    </li>
  </ol>
  <figcaption>How the nine comparisons connect across a platform. Each layer hands durable state or telemetry to the next so failures can be isolated and replayed.</figcaption>
</figure>
