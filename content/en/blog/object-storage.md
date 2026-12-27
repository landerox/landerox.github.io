---
title: "Open-source object storage"
reviewed: 2026-12-27
description: "Compare open-source object stores for small deployments, private cloud and data platforms: fit, maintenance, S3 limits and recovery gates."
tags:
  - Storage
  - Operations
icon: material/database-outline
---

<!-- markdownlint-disable MD013 -->

# :material-database-outline: Open-source object storage

> Choose the system your team can recover, upgrade and afford to operate.
> [:material-arrow-down: Jump to the table](#comparison-at-a-glance){ .comparison-jump }

Backups, application files, datasets and models can share an S3 interface
without sharing the same operational needs. Here is where I would start,
and what would rule each option out.

<figure class="architecture-diagram architecture-overview">
  <ol class="architecture-flow" role="list">
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">01</span>
      <strong class="architecture-stage__title">S3 API and access</strong>
      <p>Clients authenticate and issue multipart uploads, list calls and conditional writes against native endpoints or protocol gateways.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">02</span>
      <strong class="architecture-stage__title">Placement and durability</strong>
      <p>Data is split across failure domains using replication or erasure coding while metadata tracks bucket keys and object versions.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">03</span>
      <strong class="architecture-stage__title">Scrubbing and healing</strong>
      <p>Background scrubbers detect bitrot and rebuild degraded shards or lost disks within bounded network and I/O budgets.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">04</span>
      <strong class="architecture-stage__title">Retention and recovery</strong>
      <p>Versioning, Object Lock, lifecycle rules and off-cluster backups protect against accidental deletion, key compromise and site loss.</p>
    </li>
  </ol>
  <figcaption>Four operational layers behind an S3 endpoint. A compatible API does not imply identical durability, healing or retention behavior.</figcaption>
</figure>

## Comparison at a glance

**Sources reviewed in December 2026.**{ .review-date }
Each score reflects the use case in
its row. See the breakdown below and [how I rate tools](index.md#how-i-rate-tools).

| Project | Rating | License | Use case | Main constraint |
| :--- | :--- | :--- | :--- | :--- |
| [Silo (PGSTY)](https://github.com/pgsty/silo/releases/tag/RELEASE.2026-12-26T00-00-00Z) | <span class="tool-rating" data-rating="4.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4.5/5</span></span> | AGPLv3 | A migration path for existing MinIO installations | Independent fork. Rehearse the disk format, key management and rollback with your source version. |
| [Garage 2.6.0](https://github.com/deuxfleurs-org/garage/tree/v2.6.0) | <span class="tool-rating" data-rating="4"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4/5</span></span> | AGPLv3 | Small distributed application storage | No S3 versioning or Object Lock; its own access model. |
| [Ceph RGW 21.2.2](https://github.com/ceph/ceph/tree/v21.2.2) | <span class="tool-rating" data-rating="4"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4/5</span></span> | LGPL 2.1/3, with exceptions | Private cloud with a storage operations team | A Ceph cluster to operate, not just an S3 endpoint. |
| [Apache Ozone 2.2.2](https://github.com/apache/ozone/tree/ozone-2.2.2) | <span class="tool-rating" data-rating="4"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4/5</span></span> | Apache-2.0 | Hadoop-oriented data platforms needing object access | Separate S3 gateway with documented API gaps. |
| [OpenStack Swift 2.38.3](https://github.com/openstack/swift/tree/2.38.3) | <span class="tool-rating" data-rating="3.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">3.5/5</span></span> | Apache-2.0 | Existing Swift/OpenStack operations | S3 runs through middleware; validate that path specifically. |
| [SeaweedFS 4.59](https://github.com/seaweedfs/seaweedfs/tree/4.59) | <span class="tool-rating" data-rating="3.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">3.5/5</span></span> | Apache-2.0 | Small objects and shared file/object workloads | Bucket notifications are available. S3 bucket replication is missing and some recovery tools require Enterprise. |
| [RustFS 1.1.0](https://github.com/rustfs/rustfs/tree/1.1.0) | <span class="tool-rating" data-rating="3.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">3.5/5</span></span> | Apache-2.0 | Isolated evaluation of a newer S3 server | Pools with different numbers of drives per erasure set prevent startup. |

??? info faq-item "How each rating was computed"
    Five criteria worth 0, 0.5 or 1 point each. Caps: archived upstream 1,
    no stable release in 18 months 2, no general-availability release 2.5.
    "Open edition" scores what the open-source edition includes without a
    paid tier. Scored in December 2026 from the official repository, releases
    and documentation; the method is on the
    [Blog index](index.md#how-i-rate-tools).

    | Project | Maintenance | Open edition | Maturity | Operations | Interoperability | Rating |
    | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
    | Silo (PGSTY) | 1 | 1 | 0.5 | 1 | 1 | 4.5 |
    | Garage | 1 | 1 | 0.5 | 1 | 0.5 | 4 |
    | Ceph RGW | 1 | 1 | 1 | 0 | 1 | 4 |
    | Versity Gateway | 1 | 1 | 0.5 | 1 | 0.5 | 4 |
    | CloudServer | 1 | 1 | 0.5 | 0.5 | 1 | 4 |
    | S3Proxy | 1 | 1 | 0.5 | 1 | 0.5 | 4 |
    | Apache Ozone | 1 | 1 | 1 | 0.5 | 0.5 | 4 |
    | OpenStack Swift | 0.5 | 1 | 1 | 0.5 | 0.5 | 3.5 |
    | SeaweedFS | 1 | 0.5 | 1 | 0.5 | 0.5 | 3.5 |
    | NVIDIA AIStore | 1 | 1 | 0.5 | 0.5 | 0.5 | 3.5 |
    | RustFS | 1 | 1 | 0.5 | 0.5 | 0.5 | 3.5 |
    | CubeFS | 0.5 | 1 | 1 | 0 | 0.5 | 3 |
    | MinIO community | 0 | 0 | 1 | 0.5 | 1 | 1 (capped from 2.5) |

The license names identify the reviewed server code. They do not describe
every dependency, packaged component or commercial offering. Ceph's
[COPYING file](https://github.com/ceph/ceph/blob/v21.2.2/COPYING) lists its
LGPL choice and file-specific exceptions. Review the exact distribution's
terms as part of adoption; free of charge and open source are not synonyms.

## Start with the workload

For a small installation, I would start with **Garage** for a distributed
store and **Versity Gateway** for a filesystem with tested backups. If a
client requires S3 versioning or Object Lock, I would try **Silo** with
that client and verify retention after restoring a copy. **SeaweedFS**
is worth testing when files and objects share a backend.

- **A small application or a few independent sites:** start with Garage
  if its simpler bucket/key permissions and lack of versioning fit. Compare
  SeaweedFS when a file interface or its filer model is useful. One process
  on one disk can be convenient; it is not high availability.
- **Backups that must resist deletion:** do not choose from a successful
  upload test. Require the backup client's supported Object Lock semantics,
  retention enforcement and a restore rehearsal. Garage is not a fit when
  S3 Object Lock is mandatory; Ozone's documented S3 gaps also exclude it.
- **An existing MinIO installation:** evaluate Silo on a recoverable copy
  with the exact source version, topology, encryption and client set.
  Retain a verified recovery path before changing any production binary.
- **A private-cloud storage platform:** start with Ceph RGW if the team
  already operates Ceph or needs its wider storage services. Keep Swift
  where the organization already owns Swift's operational model. Neither
  justifies a new storage team for one small bucket.
- **A data lake or AI workload:** compare SeaweedFS and Ceph against the
  actual readers, writers and catalog. Add Ozone for a Hadoop-centered
  environment. An S3 endpoint alone does not implement Iceberg transactions,
  catalog authorization or a complete training data pipeline.

## Other layers and candidates to watch

A gateway can reuse existing storage. A data platform can add caching or a
second access path. First identify which component owns the durable copy.

| Project | Rating | License | Use case | Main constraint |
| :--- | :--- | :--- | :--- | :--- |
| [Versity Gateway 1.12.0](https://github.com/versity/versitygw/tree/v1.12.0) | <span class="tool-rating" data-rating="4"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4/5</span></span> | Apache-2.0 | Expose an existing POSIX filesystem over S3 | Protect the version directory and the files together. Redundancy belongs to the backend. |
| [CloudServer 9.7.2](https://github.com/scality/cloudserver/tree/9.7.2) | <span class="tool-rating" data-rating="4"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4/5</span></span> | Apache-2.0 | An S3 interface over a configured storage backend | Pull Replication blocks Object Lock operations and suspending versioning. |
| [S3Proxy 4.4.0](https://github.com/gaul/s3proxy/tree/s3proxy-4.4.0) | <span class="tool-rating" data-rating="4"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4/5</span></span> | Apache-2.0 | Translate S3 requests to an existing object API | Check conditional writes and multipart behavior on the target provider. |
| [NVIDIA AIStore 1.5.2](https://github.com/NVIDIA/aistore/tree/v1.5.2) | <span class="tool-rating" data-rating="3.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">3.5/5</span></span> | MIT | Cache remote datasets near training jobs | Separate cached objects from the authoritative copy in recovery tests. |
| [CubeFS 3.6.0](https://github.com/cubefs/cubefs/tree/v3.6.0) | <span class="tool-rating" data-rating="3"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">3/5</span></span> | Apache-2.0 | Distributed storage with file and object interfaces | Include cluster metadata and both access paths in the restore. |

- **Disposable development and CI:** [local-s3 0.2.0](https://github.com/shyim/local-s3/tree/v0.2.0)
  (MIT) deliberately targets quick local tests. That can be the simplest
  option for this purpose, not for production durability or replication.
- **Early candidates:** [Alarik](https://github.com/achtungsoftware/alarik)
  and [FractalBits](https://github.com/fractalbits-labs/fractalbits)
  (Apache-2.0) identify themselves as beta. Keep them on an evaluation list;
  claimed performance or feature counts do not replace recovery, security
  and upgrade evidence. They are not promoted above maintained alternatives
  solely because they are newer.

## Version and operational notes

Expand a project for the source boundary behind its recommendation. A recent
release is evidence of activity, not proof of reliability for your workload.

??? info faq-item "Garage — small distributed storage, narrower S3 surface"
    **Reviewed: [v2.6.0](https://github.com/deuxfleurs-org/garage/tree/v2.6.0),
    [announced 2026-11-25](https://garagehq.deuxfleurs.fr/blog/2026-11-webadmin-release/).**
    This release adds a web interface for administration. The 1.x line
    has reached end of life. Plan a supported upgrade before expanding it.
    Garage targets small-to-medium self-hosted deployments and can spread
    replicas across physical locations without an external database service.
    That is useful when operational scope matters more than matching AWS's
    entire control plane.

    Its [S3 compatibility reference](https://garagehq.deuxfleurs.fr/documentation/reference-manual/s3-compatibility/)
    documents missing bucket versioning, Object Lock and S3 bucket policies;
    permissions use its bucket/access-key model instead. Do not inherit that
    page's comparisons of other products: check each upstream independently.
    Test the chosen replication mode, lost-site recovery and replacement-node
    repair using the [recovery guidance](https://garagehq.deuxfleurs.fr/documentation/operations/recovering/).

??? info faq-item "SeaweedFS — include the metadata layer in the design"
    **Reviewed: [4.59, released 2026-12-21](https://github.com/seaweedfs/seaweedfs/releases/tag/4.59).**
    The [S3 gateway](https://github.com/seaweedfs/seaweedfs/wiki/Amazon-S3-API)
    sits over a filer and volume servers. A compact startup command does not
    remove those responsibilities once they are deployed separately.

    Protect the filer metadata as well as object bytes; restoring one without
    the other is not a complete service recovery. The project documents
    [metadata backup](https://github.com/seaweedfs/seaweedfs/wiki/Async-Filer-Metadata-Backup)
    separately. Validate the selected metadata backend, replication/erasure
    coding, authenticated internal traffic and the exact client's S3 calls.
    Keep development configurations that allow anonymous access off shared
    networks. The [Enterprise edition](https://seaweedfs.com/) includes
    recovery of deleted files and automated repair options. The open S3
    gateway supports bucket notifications. Test delivery and retries
    with the configured target. S3 bucket replication remains unsupported,
    independently of storage-level replication.

??? info faq-item "Silo (PGSTY) — continuity is a bounded promise"
    **Reviewed: [RELEASE.2026-12-26T00-00-00Z](https://github.com/pgsty/silo/releases/tag/RELEASE.2026-12-26T00-00-00Z),
    published on GitHub on 2026-12-26.** It restores notification rules after
    transient startup failures, rejects unsupported bucket subresources and
    speeds up prefix listings in wide versioned buckets. If you purge delete
    markers by exact version across replicas, the release notes advise
    deferring the upgrade: [one site can hide the current object](https://github.com/pgsty/silo/issues/217).
    From a release older than 20261216, first follow its
    [upgrade checklist](https://silo.pgsty.com/release/silo/20261216/#upgrade):
    listings can return objects that earlier scans missed, so check expiry
    rules and quotas, then rebuild both inventories before resuming mirrors.
    The [compatibility notes](https://silo.pgsty.com/compatibility/)
    describe which MinIO protocols and disk formats it retains.

    Review the exact release's coordinated-upgrade instructions, artifacts
    and known limitations. Rehearse rollback with versions, encryption keys,
    replication and retention rules intact. The
    [maintenance manifesto](https://silo.pgsty.com/about/manifesto/) limits the
    promise to a maintained release line, security and focused fixes; it does
    not promise the entire upstream roadmap or a fix-time SLA.

??? info faq-item "Ceph RGW — a platform decision, not a container choice"
    **Reviewed: [Umbrella 21.2.2, released 2026-12-21](https://docs.ceph.com/en/latest/releases/).**
    RGW exposes object APIs on Ceph's storage cluster. That makes sense when
    storage placement, capacity, failure domains and operations are already
    owned as a platform. Check the selected
    [RGW deployment model](https://docs.ceph.com/en/umbrella/cephadm/services/rgw/)
    and [S3 API](https://docs.ceph.com/en/umbrella/radosgw/s3/), not a generic
    compatibility badge.

    Exercise bucket-index growth, degraded reads/writes and recovery traffic.
    Multi-site adds separate clusters and synchronization to operate; measure
    lag and failover rather than treating it as an instantaneous backup.
    See the [multi-site model](https://docs.ceph.com/en/umbrella/radosgw/multisite/).
    A Kubernetes operator can automate deployment without replacing the
    expertise needed to restore the underlying storage.

??? info faq-item "Apache Ozone — distinguish native capabilities from S3"
    **Reviewed: [2.2.2, released 2026-10-30](https://github.com/apache/ozone/releases/tag/ozone-2.2.2).**
    The [Apache archive](https://archive.apache.org/dist/ozone/1.2.0/)
    documents public releases as far back as November 2021. That record
    under foundation governance earns a full maturity point.

    Ozone combines a distributed object store with Hadoop file-system access.
    Its S3 gateway is an additional service, not the whole platform.

    The [S3 reference](https://ozone.apache.org/docs/user-guide/client-interfaces/s3/s3-api/)
    lists unsupported bucket versioning and Object Lock, incomplete policy/ACL
    behavior and other deviations. Native snapshots or encryption do not
    establish support for the corresponding S3 operations. Include Ozone
    Manager, Storage Container Manager and their metadata in failure and
    recovery drills; do not size only the data nodes.

??? info faq-item "OpenStack Swift — validate the middleware path"
    **Reviewed: [2.38.3](https://github.com/openstack/swift/tree/2.38.3),
    tagged 2026-10-21.**
    I give Swift half a maintenance point. Its default branch recorded
    87 commits in the 90 days before this review, below the 100 I look for.
    The [s3api middleware](https://github.com/openstack/swift/blob/2.38.3/swift/common/middleware/s3api/__init__.py)
    maps S3 requests onto Swift; enabled middleware and the authentication
    pipeline affect the resulting contract. This source is pinned to the
    reviewed tag rather than development documentation.

    Existing Swift teams should evaluate this path before adding a second
    object platform. Test multipart uploads, version handling, credentials
    and policy behavior using the production client. Ring placement, repair
    and proxy operations remain part of ownership. Swift does not require
    deploying every OpenStack service just to store objects.

??? info faq-item "RustFS — a first GA release is not yet a track record"
    **Reviewed: [1.1.0, released 2026-12-18](https://github.com/rustfs/rustfs/releases/tag/1.1.0).**
    The first generally available release, 1.0.0, shipped on 2026-09-16.
    I give the project half a point for maturity. Check the number of
    drives per erasure set across pools before upgrading. If the counts
    differ, this release refuses to start.

    Use replaceable test data. Verify the precise release's authorization,
    checksums, multipart behavior, degraded operation and upgrade boundaries.
    Review [security advisories](https://github.com/rustfs/rustfs/security/advisories)
    and the scope of its compatibility tests. Between June and August 2026
    the project published high and critical advisories, including an Object
    Lock bypass, IAM condition flaws and a console XSS. I would not make it the sole
    copy of important data on the strength of an installation demo.

??? info faq-item "MinIO community — archived upstream is a material constraint"
    [MinIO community](https://github.com/minio/minio) <span class="tool-rating" data-rating="1"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">1/5</span></span> (AGPLv3)

    has been read-only since 2026-04-25. Its README states that the project is no
    longer maintained. The last published GitHub release is
    [RELEASE.2025-10-15T17-29-55Z](https://github.com/minio/minio/releases/tag/RELEASE.2025-10-15T17-29-55Z).

    The existing AGPL source does not disappear, but an archived upstream is
    not an ongoing patch channel. Inventory deployed builds, exposed services
    and a support or migration path. AIStor is a separate offering with its
    own terms; the availability of a free edition does not make that edition
    the same open-source project. For a new deployment, compare maintained
    candidates instead of treating old MinIO tutorials as the default.

## Before using private-cloud data

Use a disposable environment with the intended topology and client versions.
Write acceptance criteria before measuring anything:

1. **Compatibility:** upload, list, range-read, copy and delete; interrupted
   multipart uploads; presigned URLs; checksums and conditional writes.
   Exercise Unicode keys, metadata and the backup or lakehouse client itself.
   A successful `PutObject` is not an S3 conformance test.
2. **Security:** deny anonymous and cross-tenant access, rotate credentials,
   isolate admin/internal endpoints and test TLS and key recovery. If required,
   test retention and legal hold with both application and privileged roles.
   Private hosting alone establishes neither isolation nor compliance.
3. **Recovery:** lose a disk, node and metadata service; fill capacity; break
   a network link; then restore to a clean deployment from an independent copy.
   Compare bytes, versions, metadata and permissions. Record tolerated data
   loss and restore time; replication alone is not that evidence.
4. **Upgrade and exit:** pin server/client versions and artifact digests.
   Exercise the supported upgrade path and a recovery route if downgrade is
   unsupported. A copy job may omit versions, retention or policy metadata.
   Do not mount a different engine on live disks without explicit support.
5. **Cost under failure:** measure the real object-size distribution, request
   mix, concurrency and tail latency during repair, not only steady state.
   Count usable capacity after replicas/parity, spare space, RAM, network,
   power, independent backups and the people handling incidents.

If no one owns those checks and the recovery procedure, a managed object
service is a valid baseline even when self-hosting initially looks cheaper.
Revisit this comparison when a release, maintenance policy, S3 requirement or
failure test changes the shortlist.

For the layers above stored objects, compare
[lakehouse table formats and catalogs](lakehouse-table-formats.md) and
[workflow orchestrators](workflow-orchestrators.md). The
[observability comparison](observability.md) explains metrics, logs and traces
for investigating their behavior.
