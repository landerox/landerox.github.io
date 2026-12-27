---
title: "Event streaming"
reviewed: 2026-12-25
description: "Compare Apache Kafka, NATS JetStream, RabbitMQ Streams and Apache Pulsar for event replay, retention and recovery after a consumer outage."
tags:
  - Pipelines
  - Operations
icon: material/access-point-network
---

<!-- markdownlint-disable MD013 -->

# :material-access-point-network: Event streaming

> Can a new consumer replay orders that all the others have already acknowledged?
> [:material-arrow-down: Jump to the table](#at-a-glance){ .comparison-jump }

Imagine a reporting job counted refunds as sales for 90 minutes. The job
stayed healthy and acknowledged every event. I would start the repair
with a separate consumer, replay the affected interval into a temporary
table and reconcile the totals before replacing the report. First I need
to know whether the broker still has those events.

<figure class="architecture-diagram architecture-overview">
  <ol class="architecture-flow" role="list">
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">01</span>
      <strong class="architecture-stage__title">Event identity</strong>
      <p>Assign each refund a unique event ID. Preserve that ID when the producer retries a write.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">02</span>
      <strong class="architecture-stage__title">Retention</strong>
      <p>Keep the original events long enough to detect a bad report and start the repair, even at peak volume.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">03</span>
      <strong class="architecture-stage__title">Consumer position</strong>
      <p>Start a second reader just before the error. Leave the live consumer's position untouched.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">04</span>
      <strong class="architecture-stage__title">Reconciliation</strong>
      <p>Match each refund ID and amount to the source ledger before publishing the corrected totals.</p>
    </li>
  </ol>
  <figcaption>A report can be wrong even when the consumer has caught up. An independent reader lets you rebuild it while new orders keep arriving.</figcaption>
</figure>

## At a glance

**Sources reviewed in December 2026.**{ .review-date }
The scores cover self-hosted brokers and their native clients for replaying
retained events. See [how I rate tools](index.md#how-i-rate-tools).

| Project | Rating | License | Use case | Main constraint |
| :--- | :--- | :--- | :--- | :--- |
| [Apache Kafka 4.4.0](https://github.com/apache/kafka/tree/4.4.0) | <span class="tool-rating" data-rating="4.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4.5/5</span></span> | [Apache-2.0](https://github.com/apache/kafka/blob/4.4.0/LICENSE) | Independent consumer groups sharing a partitioned log | A busy partition can reach its byte limit before the intended replay window ends. |
| [NATS JetStream 2.15.4](https://github.com/nats-io/nats-server/releases/tag/v2.15.4) | <span class="tool-rating" data-rating="4.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4.5/5</span></span> | [Apache-2.0](https://github.com/nats-io/nats-server/blob/v2.15.4/LICENSE) | Adding replay to selected NATS subjects | WorkQueue retention removes a message when a worker acknowledges it. |
| [RabbitMQ Streams 4.4.2](https://github.com/rabbitmq/rabbitmq-server/releases/tag/v4.4.2) | <span class="tool-rating" data-rating="4"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4/5</span></span> | [MPL-2.0](https://github.com/rabbitmq/rabbitmq-server/blob/v4.4.2/LICENSE) | Keeping an event history alongside existing RabbitMQ queues | Storing offsets in the broker requires the Stream plugin. |
| [Apache Pulsar 5.0.2](https://github.com/apache/pulsar/releases/tag/v5.0.2) | <span class="tool-rating" data-rating="3.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">3.5/5</span></span> | [Apache-2.0](https://github.com/apache/pulsar/blob/v5.0.2/LICENSE) | Setting retention separately for each tenant's namespaces | By default, a message becomes eligible for deletion once every subscription acknowledges it. |

??? info faq-item "How each rating was computed"
    Each criterion contributes 0, 0.5 or 1 point under the
    [Blog rubric](index.md#how-i-rate-tools). All four projects published a
    stable version in the last six months, exceeded 100 commits in 90 days
    and have over five years of public releases. Their open editions include
    replication, access controls and the replay functions evaluated here.

    | Project | Maintenance | Open edition | Maturity | Operations | Interoperability | Rating |
    | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
    | Apache Kafka | 1 | 1 | 1 | 0.5 | 1 | 4.5 |
    | NATS JetStream | 1 | 1 | 1 | 1 | 0.5 | 4.5 |
    | RabbitMQ Streams | 1 | 1 | 1 | 0.5 | 0.5 | 4 |
    | Apache Pulsar | 1 | 1 | 1 | 0 | 0.5 | 3.5 |

    I give Kafka full interoperability credit for the Kafka protocol and
    consumer group interface available on [other brokers](https://docs.redpanda.com/streaming/current/develop/kafka-clients/).
    The other three rely on their own client APIs for the full replay
    workflow. The operating scores reflect the roles and backup
    procedures below.

## What survives an acknowledgment?

**Kafka.** I would choose it when the pipeline already uses Kafka clients
and several groups need independent positions. For a complete refund
history, use a time and size policy with `cleanup.policy=delete`. Compaction
can discard earlier records with the same key. Check
[retention per partition](https://kafka.apache.org/44/configuration/topic-configs/)
against the busiest partition. Budget for separate broker and
[controller roles](https://kafka.apache.org/44/operations/kraft/) in production.
Apache publishes the [release dates](https://kafka.apache.org/community/downloads/).

**NATS JetStream.** For an existing NATS deployment, I would capture just
the subjects needed for reporting. Use
[Limits retention](https://docs.nats.io/learn/jetstream/retention-policies)
so a worker can acknowledge an event without removing it. Size the age,
message count and byte limits together. JetStream runs inside the NATS
server and a [stream backup](https://docs.nats.io/learn/backup-recovery/stream-backup-restore)
can include the positions of durable consumers.

**RabbitMQ Streams.** If a queue already dispatches refunds to workers,
route a copy to a stream at publication time. This preserves an independent
history for reporting. RabbitMQ evaluates
[stream retention](https://www.rabbitmq.com/docs/streams) by segment. Check
the oldest available offset after a burst. A
[filesystem backup of messages](https://www.rabbitmq.com/docs/backup)
requires stopping the node being backed up.

**Pulsar.** I would consider it for tenants with different retention
requirements and a team ready to manage
[brokers, BookKeeper and a metadata store](https://pulsar.apache.org/docs/5.0.x/concepts-architecture-overview/).
Configure [retention for acknowledged messages](https://pulsar.apache.org/docs/5.0.x/cookbooks-retention-expiry/)
before publishing. A message's time to live governs how long it can
remain unacknowledged. Increasing it alone cannot preserve the refunds
in this example.

## How fast can the reader catch up?

Suppose the pipeline receives **100 events per second**. A 90-minute
replay starts 540,000 events behind. If the corrected job processes
250 events per second while traffic continues, it closes the gap by
150 events per second. Catching up takes **one hour** at those constant
rates. At 100 events per second the gap would stay the same.

These are illustrative rates. Measure the whole path through the
destination write. Then repeat the exercise with a slow partition
and an interruption between the write and the acknowledgment.

1. Record the oldest event still available and the last good position
   for each partition or stream. If history has expired, recover the gap
   from the source ledger or an independent [archive](object-storage.md).
2. Write the refund and its event ID in the same database transaction
   with a unique constraint on the ID. Restart the consumer before it
   acknowledges the message. A second delivery must leave the total unchanged.
3. Reconcile amounts by currency and count distinct IDs before switching
   readers to the corrected [table](lakehouse-table-formats.md). Keep
   payment and notification handlers out of the replay.

Pause and restart workers in [Failure Lab](../projects/tools.md#failure-lab)
to watch a small queue drain while new events arrive.
For production [observability](observability.md), track both the age of
the oldest unprocessed event and the difference between reported refunds
and the ledger. Only the second signal would have caught the original error.
