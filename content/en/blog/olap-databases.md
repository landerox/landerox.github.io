---
title: "Open-source OLAP databases"
reviewed: 2026-12-27
description: "Compare ClickHouse, Doris, StarRocks, Trino, Druid, Pinot and DuckDB, plus AGPL alternatives: SQL workloads, deployment, licensing and recovery."
tags:
  - Storage
  - Queries
icon: material/database-search-outline
---

<!-- markdownlint-disable MD013 -->

# :material-database-search-outline: Open-source OLAP databases

> Start with the queries and the freshness target.
> [:material-arrow-down: Jump to the table](#comparison-at-a-glance){ .comparison-jump }

Scanning Parquet on a laptop and serving concurrent customer dashboards are
both analytical workloads. They justify different architectures. I would
compare query shape, updates, ingestion lag and recovery before comparing
headline throughput.

<figure class="architecture-diagram architecture-overview">
  <ol class="architecture-flow" role="list">
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">01</span>
      <strong class="architecture-stage__title">Ingestion and batching</strong>
      <p>Streams, CDC logs or object-storage files land in bounded batches so writes do not overwhelm background merges or segment creation.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">02</span>
      <strong class="architecture-stage__title">Columnar layout and indexes</strong>
      <p>Data is sorted, compressed and partitioned into columnar parts, segments or external Parquet files with zone maps and skipping indexes.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">03</span>
      <strong class="architecture-stage__title">Vectorized execution</strong>
      <p>Single-process or distributed MPP coordinators prune partitions, push down predicates and execute vectorized scans, aggregations and joins.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">04</span>
      <strong class="architecture-stage__title">Concurrency and recovery</strong>
      <p>Materialized views, replicas, snapshots and deep storage govern how many concurrent readers the system serves and how fast a node recovers.</p>
    </li>
  </ol>
  <figcaption>Analytical query path from ingestion to serving. Embedded engines, federated SQL and distributed columnar stores trade off different stages.</figcaption>
</figure>

## Comparison at a glance

**Sources reviewed in December 2026.**{ .review-date }
Each score reflects the use case in
its row. See the breakdown below and [how I rate tools](index.md#how-i-rate-tools).

| Project | Rating | License | Use case | Main constraint |
| :--- | :--- | :--- | :--- | :--- |
| [DuckDB 2.0.1](https://github.com/duckdb/duckdb/tree/v2.0.1) | <span class="tool-rating" data-rating="5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">5/5</span></span> | MIT | Embedded analytics, Parquet exploration and bounded batch jobs | The native in-process database has a single writer process; shared service designs need a separate plan. |
| [ClickHouse 26.12.9.19](https://github.com/ClickHouse/ClickHouse/tree/v26.12.9.19-stable) | <span class="tool-rating" data-rating="4.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4.5/5</span></span> | Apache-2.0 | Columnar SQL over events and analytical datasets | Table layout, ingestion batches, merges and replication need deliberate design. |
| [Apache Doris 4.2.0](https://github.com/apache/doris/tree/4.2.0) | <span class="tool-rating" data-rating="4.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4.5/5</span></span> | Apache-2.0; dependency exceptions | Shared SQL analytics, reporting and lake queries | Own frontend metadata and backend data; deployment mode changes the components. |
| [StarRocks 4.2.1](https://github.com/StarRocks/starrocks/tree/4.2.1) | <span class="tool-rating" data-rating="4.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4.5/5</span></span> | Apache-2.0 | BI, joins, materialized views and lake analytics | Storage/compute topology and refresh behavior are part of the design. |
| [Trino 484](https://github.com/trinodb/trino/tree/484) | <span class="tool-rating" data-rating="4.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4.5/5</span></span> | Apache-2.0 | Federated SQL over lakehouse tables and existing databases, without loading the data first | It stores no data: file layout, the catalog and each connector set its performance. |
| [ParadeDB 0.28.4](https://github.com/paradedb/paradedb/tree/v0.28.4) | <span class="tool-rating" data-rating="4.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4.5/5</span></span> | AGPLv3 | Search and analytical aggregations inside PostgreSQL | An extension sharing PostgreSQL resources, not a standalone distributed warehouse. |
| [Apache Druid 39.0.0](https://github.com/apache/druid/tree/druid-39.0.0) | <span class="tool-rating" data-rating="4"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4/5</span></span> | Apache-2.0 | Time-oriented event analytics with continuous ingestion | Segments, deep storage and metadata add distinct recovery responsibilities. |
| [Apache Pinot 1.6.1](https://github.com/apache/pinot/tree/release-1.6.1) | <span class="tool-rating" data-rating="3.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">3.5/5</span></span> | Apache-2.0 | Analytics exposed inside an application | Index selection and real-time/offline table design shape the result. |

??? info faq-item "How each rating was computed"
    Five criteria worth 0, 0.5 or 1 point each. Caps: archived upstream 1,
    no stable release in 18 months 2, no general-availability release 2.5.
    "Open edition" scores what the open-source edition includes without a
    paid tier. Scored in December 2026 from the official repository, releases
    and documentation; the method is on the
    [Blog index](index.md#how-i-rate-tools).

    | Project | Maintenance | Open edition | Maturity | Operations | Interoperability | Rating |
    | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
    | DuckDB | 1 | 1 | 1 | 1 | 1 | 5 |
    | ClickHouse | 1 | 1 | 1 | 0.5 | 1 | 4.5 |
    | Apache Doris | 1 | 1 | 1 | 0.5 | 1 | 4.5 |
    | StarRocks | 1 | 1 | 1 | 0.5 | 1 | 4.5 |
    | Trino | 1 | 1 | 1 | 0.5 | 1 | 4.5 |
    | ParadeDB | 1 | 1 | 0.5 | 1 | 1 | 4.5 |
    | Apache Druid | 1 | 1 | 1 | 0 | 1 | 4 |
    | OpenObserve | 1 | 0.5 | 0.5 | 1 | 1 | 4 |
    | Apache Pinot | 1 | 1 | 1 | 0 | 0.5 | 3.5 |

[AGPLv3 is open source](https://spdx.org/licenses/AGPL-3.0-only.html); Apache, MIT
and AGPL make different licensing choices. Identify the exact build and
extensions being adopted. Doris explicitly documents
[third-party licensing exceptions](https://github.com/apache/doris/blob/4.2.0/thirdparty/LICENSE.txt).
Commercial cloud editions are outside these core-license labels.

## Start with the workload

- **Local files or an analytical step inside an application:** start with
  DuckDB. Measure memory and temporary-disk use before introducing a cluster.
  A daily report does not automatically require a permanent database service.
- **A shared BI platform with joins and changing dimensions:** compare
  Doris and StarRocks with representative SQL and the actual BI client.
  Include ClickHouse when its ingestion and table model fit. Protocol
  compatibility alone does not establish identical SQL semantics.
- **Event-heavy dashboards and operational analytics:** compare ClickHouse,
  Druid and Pinot. Reproduce time ranges, filter selectivity, concurrent users
  and ingestion while queries run.
- **SQL over lakehouse tables that stay in object storage:** start with Trino
  when Iceberg, Delta or Hudi tables remain the source of truth and several
  engines must read them. Choose ClickHouse, Doris or StarRocks when
  low-latency serving justifies loading the data into their own storage.
- **Application search and aggregates over existing PostgreSQL data:**
  evaluate ParadeDB before creating another ingestion pipeline. The decision
  must include transactional workload contention and extension upgrades.

I would not rank these by a single published latency number. A pre-aggregated
dataset, a warm cache and an exact join over raw data are different tests.

## Version and operational notes

??? info faq-item "Trino — a query engine, not a store"
    **Reviewed: [484, released 2026-10-15](https://trino.io/docs/current/release/release-484.html).** A coordinator plans each
    query and workers read the data in place through
    [connectors](https://trino.io/docs/current/connector.html) for Iceberg,
    Delta Lake, Hudi and relational databases. Nothing is loaded or stored,
    so the catalog, file sizes and partitioning decide most of the result.
    Commercial distributions add features that are not scored here.

    Query a partitioned Iceberg table while its snapshots change, measure
    planning time on a large metadata tree, and stop a worker mid-query with
    [fault-tolerant execution](https://trino.io/docs/current/admin/fault-tolerant-execution.html)
    enabled. Verify access control through the plugin you will actually run.

??? info faq-item "ClickHouse — table design is an operating decision"
    The [introduction](https://clickhouse.com/docs/get-started/about/intro)
    describes columnar SQL, joins and asynchronous replication. Its
    [MergeTree family](https://clickhouse.com/docs/reference/engines/table-engines/mergetree-family/mergetree)
    makes ordering, partitions and background merges relevant to ingestion
    and query behavior. The table covers the monthly stable release.
    For a longer support window, compare it with 26.8.78.4 LTS in the
    [release list](https://github.com/ClickHouse/ClickHouse/releases).

    I would test the real insert batch size, late corrections and deletes
    alongside queries. Measure merge pressure and replica lag. Replication
    provides additional copies; an independently restorable backup still
    needs its own rehearsal.

??? info faq-item "Doris — include metadata and the deployment mode"
    The [reviewed architecture](https://github.com/apache/doris/tree/4.2.0#overall-architecture)
    describes frontend and backend responsibilities and distinguishes
    integrated from separated storage/compute deployments.

    I would replay representative joins and updates with the production
    client's SQL, then recover frontend metadata and data together.
    A shorter component list is useful only if the team understands its
    failure domains. Validate dependency licenses in the chosen binary.

??? info faq-item "StarRocks — test views and lake access with changing data"
    The [project overview](https://docs.starrocks.io/docs/introduction/StarRocks_intro/)
    describes MPP execution, a columnar engine, materialized views, streaming
    and batch ingestion, and access to data lakes.

    I would compare direct queries with materialized views after a late
    dimension update. Record refresh lag and extra storage, not only query
    speed. For lake access, include catalog availability, object-store
    requests and the cost of cold reads. In [4.2.1](https://github.com/StarRocks/starrocks/releases/tag/4.2.1),
    shared-data nodes with Data Cache and StarCache enabled now use the
    remote I/O scheduler by default. Measure read latency and requests
    to object storage under concurrent scans.

??? info faq-item "Druid — protect the segments and their catalog"
    [Druid 39.0.0](https://github.com/apache/druid/releases/tag/druid-39.0.0)
    requires Java 25. Check service images and task runtimes before upgrading.

    Druid's [deep storage](https://druid.apache.org/docs/latest/design/deep-storage/)
    holds durable segments outside the query processes. Its
    [architecture](https://druid.apache.org/docs/latest/design/architecture/)
    separates ingestion and serving responsibilities.

    I would verify ingestion lag, late-event handling and recovery after
    losing serving nodes. Protect metadata as well as deep storage. If rollup
    is used, document the detail discarded at ingestion and whether the raw
    source can reconstruct it.

??? info faq-item "Pinot — application traffic should drive the trial"
    [Pinot 1.6](https://docs.pinot.apache.org/reference/release-notes/releases/1.6.0)
    requires Java 25 or newer for its services. Java and JDBC clients
    still target Java 11 bytecode. Check both environments independently.

    [Pinot 1.6.1](https://github.com/apache/pinot/releases/tag/release-1.6.1)
    updates how access policies apply to logical tables, time-series
    queries and managed materialized views. Run each query as two tenants
    and check which rows each can see.

    I would reproduce skewed tenants, selective filters and concurrent
    requests while ingestion continues. Test the transition between offline
    and real-time data for gaps or double counting. Include segment
    management and cluster recovery in the trial, not just one SQL endpoint.

??? info faq-item "DuckDB — be precise about concurrency"
    The [concurrency reference](https://duckdb.org/docs/2.0/connect/concurrency.html)
    distinguishes the native in-process model from other architectures:
    one process can read and write, or multiple processes can open read-only.
    Multiple writer threads within that process are supported.

    Quack supports remote writers through a server. DuckLake with a
    PostgreSQL catalog is another route to concurrent writes. Test the
    failure boundary of the chosen deployment. For [2.0.1 LTS](https://duckdb.org/2026/11/20/announcing-duckdb-201),
    include updates where several source rows match one target. Deduplicate
    the input when the final value must be deterministic.

??? info faq-item "ParadeDB — an AGPL option within PostgreSQL"
    The [reviewed source](https://github.com/paradedb/paradedb/tree/v0.28.4)
    adds full-text search and aggregations through the `pg_search` extension,
    using Tantivy and DataFusion. Its deployment boundary remains PostgreSQL.

    I would test the supported PostgreSQL/extension combination, index
    maintenance and mixed transaction/search traffic. Keep a recovery plan
    for both the database and extension. Treat this as a search-and-analytics
    alternative for existing data, not evidence of distributed warehouse parity.

## A specialized AGPL candidate

[OpenObserve](https://github.com/openobserve/openobserve) <span class="tool-rating" data-rating="4"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4/5</span></span> is an AGPLv3
observability platform for [logs, metrics and traces](https://openobserve.ai/docs/)
with analytical querying. I would evaluate it when the requirement is
telemetry search, retention and dashboards.

For [1.3.0](https://github.com/openobserve/openobserve/releases/tag/v1.3.0)
(2026-12-23), check which controls ship in the open edition. Replay a log
search during sustained ingestion and measure what retention costs on
the chosen backend.

## A trial that can change the decision

Use the same event dataset and customer dimension for every candidate.
Document partitioning, indexes, replication, hardware and all preprocessing.

1. **Correctness:** reconcile counts and sums after duplicate ingestion,
   a late event, an updated dimension and a deletion. Distinguish exact from
   approximate aggregates.
2. **Freshness:** measure source-event-to-query visibility as well as query
   p50/p95/p99. A quick query over stale data may miss the business objective.
3. **Concurrency:** run the real query mix during ingestion and maintenance;
   report cold and warm caches separately.
4. **Recovery:** restore data, catalog, permissions and ingestion offsets
   into a clean environment. Compare recovered results with the source.
5. **Cost:** include replicas, indexes, temporary disk, object-store traffic,
   compaction and operator time. Fix acceptable thresholds before testing.

## Complete the data path

An [object store](object-storage.md) can hold raw inputs and backups.
An [orchestrator](workflow-orchestrators.md) coordinates loads and rebuilds.
[Vector databases](vector-databases.md) address another retrieval workload.
Keep those responsibilities visible when deciding whether another service
is justified.

[Transformation](data-transformation.md) defines the models that feed these
engines; [BI](business-intelligence.md) presents their results. Compare
[lakehouse formats](lakehouse-table-formats.md) when table state spans engines,
and [graph databases](graph-databases.md) when traversing relationships is central.
