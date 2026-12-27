---
title: "Open-source graph databases"
reviewed: 2026-12-25
description: "Compare Neo4j Community, Apache AGE, JanusGraph, FalkorDB, LadybugDB, OrientDB and ArcadeDB: graph workloads, open-source licenses, deployment and recovery."
tags:
  - Queries
  - AI
icon: material/graph-outline
---

<!-- markdownlint-disable MD013 -->

# :material-graph-outline: Open-source graph databases

> Choose for the relationships you need to traverse.
> [:material-arrow-down: Jump to the table](#at-a-glance){ .comparison-jump }

Tracing account ownership, exploring service dependencies and retrieving
connected evidence are graph-shaped problems. A graph database makes nodes,
relationships and traversal central to the data model. That warrants its
own comparison alongside [OLAP](olap-databases.md) and
[vector databases](vector-databases.md).

<figure class="architecture-diagram architecture-overview">
  <ol class="architecture-flow" role="list">
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">01</span>
      <strong class="architecture-stage__title">Nodes and typed edges</strong>
      <p>Entities, relationships and properties are modeled explicitly with direction, edge labels, temporal validity and provenance attributes.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">02</span>
      <strong class="architecture-stage__title">Adjacency and lookup indexes</strong>
      <p>Storage engines maintain adjacency lists and property indexes so starting vertices resolve quickly and hops avoid full-table joins.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">03</span>
      <strong class="architecture-stage__title">Bounded traversal</strong>
      <p>Cypher, Gremlin or SQL/PGQ queries expand variable-length paths with hop limits, cycle guards and supernode degree controls.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">04</span>
      <strong class="architecture-stage__title">Sync and consistency</strong>
      <p>Transactional writes, bulk graph loads, backups and projections from upstream relational stores keep topology and properties aligned.</p>
    </li>
  </ol>
  <figcaption>Four parts of a property-graph workload. Traversal depth, supernode fan-out and sync with transactional systems set the architectural boundary.</figcaption>
</figure>

## At a glance

**Sources reviewed in December 2026.**{ .review-date }
Each score reflects the use case in
its row. See the breakdown below and [how I rate tools](index.md#how-i-rate-tools).

| Project | Rating | License | Use case | Main constraint |
| :--- | :--- | :--- | :--- | :--- |
| [JanusGraph 1.2.0](https://github.com/JanusGraph/janusgraph/tree/v1.2.0) | <span class="tool-rating" data-rating="4.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4.5/5</span></span> | Apache-2.0 code | Distributed property graphs with TinkerPop/Gremlin | Storage and optional mixed-index backends add independent operating responsibilities. |
| [Neo4j Community 2026.11.0](https://github.com/neo4j/neo4j/tree/2026.11.0) | <span class="tool-rating" data-rating="4"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4/5</span></span> | GPLv3 | A dedicated property-graph server and Cypher application | Community is for a single instance; clustering and online backup belong to Enterprise. |
| [LadybugDB 0.24.1](https://github.com/LadybugDB/ladybug/tree/v0.24.1) | <span class="tool-rating" data-rating="4"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4/5</span></span> | MIT | Embedded graph analytics inside an application or local data workflow | Application ownership of concurrency, files and recovery differs from a managed graph server. |
| [OrientDB 3.2.59](https://github.com/orientechnologies/orientdb/tree/3.2.59) | <span class="tool-rating" data-rating="4"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4/5</span></span> | Apache-2.0 | Applications combining graph and document modeling | Its model, query language and deployment need a trial beyond a graph-only example. |
| [ArcadeDB 26.12.1](https://github.com/ArcadeData/arcadedb/tree/26.12.1) | <span class="tool-rating" data-rating="4"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4/5</span></span> | Apache-2.0 | One engine for graph, document and vector queries in Cypher, Gremlin or SQL | Smaller community; test your exact Cypher or Gremlin queries, not the protocol list. |
| [FalkorDB 6.4.0](https://github.com/FalkorDB/FalkorDB/tree/v6.4.0) | <span class="tool-rating" data-rating="4"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4/5</span></span> | AGPL-3.0-only (option) | In-memory traversals on a single Valkey instance | Budget RAM for the graph and indexes. Check openCypher coverage and the snapshot format. |
| [Apache AGE 1.8.0 for PostgreSQL 18](https://github.com/apache/age/releases/tag/PG18%2Fv1.8.0-rc0) | <span class="tool-rating" data-rating="4"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4/5</span></span> | Apache-2.0 | Graph queries alongside existing PostgreSQL data | PostgreSQL/extension compatibility and query semantics need an explicit matrix. |

??? info faq-item "How each rating was computed"
    Five criteria worth 0, 0.5 or 1 point each. Caps: archived upstream 1,
    no stable release in 18 months 2, no general-availability release 2.5.
    "Open edition" scores what the open-source edition includes without a
    paid tier. Scored in December 2026 from the official repository, releases
    and documentation; the method is on the
    [Blog index](index.md#how-i-rate-tools).

    | Project | Maintenance | Open edition | Maturity | Operations | Interoperability | Rating |
    | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
    | JanusGraph | 1 | 1 | 1 | 0.5 | 1 | 4.5 |
    | Neo4j Community | 1 | 0.5 | 1 | 0.5 | 1 | 4 |
    | LadybugDB | 1 | 1 | 0.5 | 1 | 0.5 | 4 |
    | OrientDB | 1 | 1 | 0.5 | 1 | 0.5 | 4 |
    | ArcadeDB | 1 | 1 | 0.5 | 0.5 | 1 | 4 |
    | FalkorDB | 1 | 1 | 0.5 | 1 | 0.5 | 4 |
    | Apache AGE | 0.5 | 1 | 1 | 1 | 0.5 | 4 |
    | NebulaGraph | 0 | 0.5 | 1 | 0.5 | 0.5 | 2 (capped from 2.5) |

**Neo4j Community uses GPLv3, not AGPLv3.** Its commercial editions and
separately distributed tools have their own boundaries. A permissive or
copyleft license does not itself establish scalability or availability.

## Start with the workload

- **An application built around Cypher traversals:** start with Neo4j
  Community for a single-instance trial. If availability requirements need
  clustering, compare the appropriate licensed edition and distributed alternatives.
- **A PostgreSQL application with graph-shaped queries:** evaluate AGE
  before adding another persistent service. Include contention with the
  existing transactional workload and the extension upgrade path.
- **Embedded analytical exploration:** try LadybugDB, already present in
  this site's [technology stack](../stack.md). Compare application integration
  and representative graph queries rather than server feature counts.
- **Distributed storage.** Start with JanusGraph and measure the cost of
  rebuilding its mixed indexes on the chosen storage backend.
- **In-memory traversals.** Try FalkorDB if the working set fits in RAM.
  Time a cold restore before committing to a recovery objective.
- **Documents and relationships belong in one application model:** include
  OrientDB. Verify that combining models simplifies the actual application.

For a small fixed hierarchy, first test a relational model and recursive
queries on the database already operated. Adding a graph service should
solve a demonstrated query or modeling problem.

## Version and operating notes

??? info faq-item "Neo4j — the edition changes the availability design"
    The [operations manual](https://neo4j.com/docs/operations-manual/current/introduction/)
    distinguishes single-instance Community from Enterprise clustering,
    failover and online backups. The [code license](https://github.com/neo4j/neo4j/blob/2026.11.0/LICENSE.txt)
    covers the reviewed Community source.

    Trial import, transactions, constraints and restoration with the actual
    edition. Check the Cypher version and driver combination. Including a
    capability from an Enterprise demonstration in a Community operating
    plan would leave a gap precisely when recovery is needed.

??? info faq-item "AGE — pin the extension to PostgreSQL"
    The [project overview](https://age.apache.org/overview/) describes graph
    querying integrated with PostgreSQL. The [download matrix](https://age.apache.org/download/)
    identifies different AGE releases for different PostgreSQL majors.
    This review uses the [1.8.0 release for PostgreSQL 18](https://github.com/apache/age/releases/tag/PG18%2Fv1.8.0-rc0),
    published on GitHub on 2026-07-09. The upstream tag retains the rc0 suffix.

    I count the 2021 [Apache Incubator releases](https://archive.apache.org/dist/incubator/age/)
    toward five years of public releases. AGE earns a full maturity point
    and half a maintenance point, with 20 commits in 90 days.

    Test SQL/Cypher composition, data types, permissions and query plans on
    that pairing. Recover both relational and graph data, then rehearse the
    extension and PostgreSQL upgrade. Cypher syntax support is not automatic
    compatibility with every Neo4j procedure or query.

??? info faq-item "JanusGraph — the backend is part of the choice"
    [JanusGraph](https://docs.janusgraph.org/) uses the property-graph model
    through TinkerPop and Gremlin, with configurable storage and indexing
    backends. Its [license file](https://github.com/JanusGraph/janusgraph/blob/v1.2.0/LICENSE.txt)
    distinguishes Apache-licensed code from documentation licensing.

    [Version 1.2.0](https://github.com/JanusGraph/janusgraph/releases/tag/v1.2.0)
    requires Java 11 or later and upgrades to TinkerPop 3.8.2. Run the same
    Gremlin traversals before and after the upgrade, since 3.8 changes query
    semantics. Restore the graph and verify results during reindexing.

??? info faq-item "FalkorDB — test the mix of indexes"
    The [license](https://github.com/FalkorDB/FalkorDB/blob/v6.4.0/LICENSE)
    offers a choice of AGPLv3 or SSPLv1. I evaluate the AGPLv3 option.
    [Version 6.4.0](https://github.com/FalkorDB/FalkorDB/releases/tag/v6.4.0)
    implements range indexes in the graph engine. Reads and writes can
    overlap when the graph has no full-text or vector indexes. Repeat
    the concurrency test with the same indexes as in production.

    When moving from Redis, follow the migration procedure for existing
    volumes. Restore a copy of the [snapshot](https://docs.falkordb.com/operations/persistence.html)
    in isolation, compare node and edge counts, then replay representative
    paths and check index readiness.

??? info faq-item "LadybugDB — embedded deployment changes responsibility"
    The [manual](https://docs.ladybugdb.com/) describes an embedded,
    columnar property-graph engine with Cypher and transactional support.
    Its process and data-file lifecycle belong to the application.

    Test concurrent application requests, memory pressure and a process
    interruption during a write. Restore the files and reconcile edges as
    well as nodes. Evaluate the documented Cypher differences before
    treating an existing Neo4j application as portable.

??? info faq-item "NebulaGraph — query, metadata and storage fail differently"
    [NebulaGraph 3.8.0](https://github.com/vesoft-inc/nebula/tree/v3.8.0) <span class="tool-rating" data-rating="2"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">2/5</span></span>
    (Apache-2.0) dates to May 2024. I would use it as a reference when
    migrating an existing deployment. The gap in stable releases caps
    its rating at 2.

    The [3.8 manual](https://docs.nebula-graph.io/3.8.0/1.introduction/1.what-is-nebula-graph/)
    describes a distributed graph with nGQL and separate service roles.
    Its openCypher-related syntax needs feature-level migration checks.

    Rehearse loss of a storage node and metadata service, and measure the
    effect of high-degree vertices. Verify the backup tooling for the
    exact deployment. Review release age and the dependency support path;
    an unarchived repository alone does not settle those questions.

??? info faq-item "OrientDB — validate the combined data model"
    The [project](https://github.com/orientechnologies/orientdb/tree/3.2.59)
    combines document and graph models. Its
    [3.2 documentation](https://orientdb.dev/docs/3.2.x/) covers the server
    and database operating model.

    Trial a document update that changes relationships and a traversal that
    crosses document classes. Confirm transaction boundaries and restore
    behavior. Compare the final application model, not an isolated traversal
    against a product configured for a different workload.

??? info faq-item "ArcadeDB — many query languages, one set of tests"
    **Reviewed: [26.12.1, released 2026-12-08](https://github.com/ArcadeData/arcadedb/tree/26.12.1).** A conceptual fork of
    OrientDB, ArcadeDB is a multi-model engine with graph, document,
    key/value, time-series and vector models, queried through SQL, OpenCypher,
    Gremlin and HTTP/JSON, with PostgreSQL, MongoDB and Redis wire protocols as
    optional modules ([documentation](https://docs.arcadedb.com/)). The
    repository is Apache-2.0 with monthly releases and no enterprise edition.

    Run the traversals you actually need through the language you will use,
    then restore a backup and repeat them. Protocol compatibility is a
    starting point, not proof that a Neo4j or MongoDB workload behaves the
    same.

## Other names need a license check

The [license file](https://github.com/memgraph/memgraph/blob/v3.15.0/LICENSE)
for [Memgraph 3.15.0](https://memgraph.com/docs/database/release-notes)
specifies BSL and enterprise terms. The [ArangoDB 4.0.0 license](https://github.com/arangodb/arangodb/blob/v4.0.0/LICENSE)
uses BSL. Check the terms and change date for the exact build before
including either product in an open-source selection.

## Graphs, vectors and Graph RAG

A graph traversal answers questions about explicit relationships. Vector
retrieval finds candidates by similarity. Some products offer both, but
the query semantics and evaluation targets remain different.

For Graph RAG, test whether relationships improve retrieval on judged
questions. Preserve the provenance of extracted facts, handle conflicting
claims, and enforce permissions while expanding paths. A plausible generated
relationship is not an authoritative fact. Compare against the same
[vector-retrieval baseline](vector-databases.md).

## A trial that can change the decision

Use accounts, transactions and ownership relationships with skewed degrees.

1. **Correctness:** include cycles, duplicate edges, deleted nodes and
   multi-step updates; check the expected paths and transaction outcomes.
2. **Queries:** test bounded traversals, high-degree vertices and the actual
   filters. Record tail latency with concurrent writes and representative indexes.
3. **Authorization:** prevent cross-tenant path expansion and inspect exports,
   procedures and direct query access.
4. **Recovery:** restore nodes, relationships, indexes, schema and access
   settings, then reconcile against the source data.
5. **Exit:** export identities and relationships, port representative queries
   and measure the effort required to preserve their meaning.

## Follow the data

[Orchestration](workflow-orchestrators.md) coordinates ingestion;
[transformation](data-transformation.md) normalizes entities and identifiers.
Use [observability](observability.md) to detect stale graph projections, and
keep [object storage](object-storage.md) for source and recovery artifacts.
