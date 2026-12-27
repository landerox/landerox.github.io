---
title: "Flujos de eventos"
reviewed: 2026-12-25
description: "Compara Apache Kafka, NATS JetStream, RabbitMQ Streams y Apache Pulsar para conservar eventos, volver a leerlos y recuperarte tras una caída del consumidor."
tags:
  - Pipelines
  - Operación
icon: material/access-point-network
---

<!-- markdownlint-disable MD013 -->

# :material-access-point-network: Flujos de eventos

> ¿Puede un consumidor nuevo volver a leer los pedidos que los demás ya confirmaron?
> [:material-arrow-down: Ir a la tabla](#comparacion-de-un-vistazo){ .comparison-jump }

Imagina que durante 90 minutos un proceso de informes contabilizó los
reembolsos como ventas. El proceso siguió activo y confirmó cada evento.
Para corregir el informe, volvería a procesar los datos del intervalo
afectado con otro consumidor. Guardaría el resultado en una tabla temporal
y conciliaría los totales antes de publicarlos. Primero hay que averiguar
si el broker aún conserva esos eventos.

<figure class="architecture-diagram architecture-overview">
  <ol class="architecture-flow" role="list">
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">01</span>
      <strong class="architecture-stage__title">Identidad del evento</strong>
      <p>Asigna a cada reembolso un identificador de evento único. Si el productor repite la escritura, debe usar el mismo identificador.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">02</span>
      <strong class="architecture-stage__title">Retención</strong>
      <p>Conserva los eventos originales el tiempo suficiente para detectar el error y empezar a corregirlo, incluso en horas pico.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">03</span>
      <strong class="architecture-stage__title">Posición del consumidor</strong>
      <p>Inicia un segundo lector justo antes del error. Mantén intacta la posición del consumidor en producción.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">04</span>
      <strong class="architecture-stage__title">Conciliación</strong>
      <p>Contrasta el identificador y el monto de cada reembolso con el registro contable antes de publicar los totales corregidos.</p>
    </li>
  </ol>
  <figcaption>Un informe puede ser incorrecto aunque el consumidor esté al día. Un lector independiente permite reconstruirlo mientras siguen llegando pedidos.</figcaption>
</figure>

## Comparación de un vistazo {#comparacion-de-un-vistazo}

**Fuentes revisadas en diciembre de 2026.**{ .review-date }
Evalúo brokers autogestionados y sus clientes nativos para volver a leer
eventos almacenados. Consulta el [método de evaluación](index.md#como-califico-las-herramientas).

| Proyecto | Calificación | Licencia | Uso recomendado | Límite principal |
| :--- | :--- | :--- | :--- | :--- |
| [Apache Kafka 4.4.0](https://github.com/apache/kafka/tree/4.4.0) | <span class="tool-rating" data-rating="4.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4,5/5</span></span> | [Apache-2.0](https://github.com/apache/kafka/blob/4.4.0/LICENSE) | Grupos de consumidores independientes que comparten un registro particionado | Una partición con mucho tráfico puede alcanzar su límite de bytes antes de cumplir el plazo de retención previsto. |
| [NATS JetStream 2.15.4](https://github.com/nats-io/nats-server/releases/tag/v2.15.4) | <span class="tool-rating" data-rating="4.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4,5/5</span></span> | [Apache-2.0](https://github.com/nats-io/nats-server/blob/v2.15.4/LICENSE) | Conservar el historial de ciertos canales de NATS | La política WorkQueue elimina el mensaje cuando un worker lo confirma. |
| [RabbitMQ Streams 4.4.2](https://github.com/rabbitmq/rabbitmq-server/releases/tag/v4.4.2) | <span class="tool-rating" data-rating="4"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4/5</span></span> | [MPL-2.0](https://github.com/rabbitmq/rabbitmq-server/blob/v4.4.2/LICENSE) | Conservar un historial de eventos junto a las colas existentes de RabbitMQ | Guardar las posiciones de lectura en el broker requiere el plugin Stream. |
| [Apache Pulsar 5.0.2](https://github.com/apache/pulsar/releases/tag/v5.0.2) | <span class="tool-rating" data-rating="3.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">3,5/5</span></span> | [Apache-2.0](https://github.com/apache/pulsar/blob/v5.0.2/LICENSE) | Definir la retención por separado en los espacios de nombres de cada cliente | Por defecto, el broker puede eliminar un mensaje cuando todas las suscripciones lo han confirmado. |

??? info faq-item "Cómo se calculó cada calificación"
    Cada criterio aporta 0, 0,5 o 1 punto según el
    [método del Blog](index.md#como-califico-las-herramientas). Los cuatro
    proyectos publicaron una versión estable en los últimos seis meses,
    superaron los 100 commits en 90 días y llevan más de cinco años con
    versiones públicas. Sus ediciones abiertas incluyen replicación, controles
    de acceso y las funciones de lectura que evalúo aquí.

    | Proyecto | Mantenimiento | Edición abierta | Madurez | Operación | Interoperabilidad | Calificación |
    | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
    | Apache Kafka | 1 | 1 | 1 | 0,5 | 1 | 4,5 |
    | NATS JetStream | 1 | 1 | 1 | 1 | 0,5 | 4,5 |
    | RabbitMQ Streams | 1 | 1 | 1 | 0,5 | 0,5 | 4 |
    | Apache Pulsar | 1 | 1 | 1 | 0 | 0,5 | 3,5 |

    Asigno a Kafka un punto de interoperabilidad porque
    [otros brokers](https://docs.redpanda.com/streaming/current/develop/kafka-clients/)
    también admiten su protocolo y su interfaz de grupos de consumidores.
    Los otros tres dependen de sus propias API para cubrir todo el proceso
    de relectura. La nota de operación refleja los roles y procedimientos
    de respaldo que detallo a continuación.

## ¿Qué se conserva después de confirmar un mensaje?

**Kafka.** Lo elegiría si el *pipeline* ya usa clientes de Kafka y varios
grupos necesitan posiciones independientes. Para conservar cada reembolso,
define límites de tiempo y tamaño con `cleanup.policy=delete`. La
compactación puede descartar registros anteriores con la misma clave.
Comprueba la [retención por partición](https://kafka.apache.org/44/configuration/topic-configs/)
en la partición con más tráfico. En producción, reserva recursos separados
para los [roles de broker y controlador](https://kafka.apache.org/44/operations/kraft/).
Apache publica las [fechas de lanzamiento](https://kafka.apache.org/community/downloads/).

**NATS JetStream.** En una instalación de NATS, guardaría solo los canales
(*subjects*) que necesita el informe. Usa la
[política Limits](https://docs.nats.io/learn/jetstream/retention-policies)
para que un worker pueda confirmar el evento sin eliminarlo. Dimensiona
en conjunto los límites de antigüedad, cantidad de mensajes y bytes.
JetStream se ejecuta dentro del servidor NATS y el
[respaldo de un flujo](https://docs.nats.io/learn/backup-recovery/stream-backup-restore)
puede incluir las posiciones de los consumidores persistentes.

**RabbitMQ Streams.** Si una cola ya distribuye los reembolsos entre
workers, envía una copia a un flujo al publicar cada evento. Así conservas
un historial independiente para los informes. RabbitMQ evalúa la
[retención del flujo](https://www.rabbitmq.com/docs/streams) por segmento.
Verifica la posición más antigua disponible después de un pico de tráfico.
Para [respaldar los mensajes en disco](https://www.rabbitmq.com/docs/backup)
hay que detener el nodo que se va a respaldar.

**Pulsar.** Lo consideraría si cada cliente necesita una política distinta
de retención y el equipo puede operar
[brokers, BookKeeper y un almacén de metadatos](https://pulsar.apache.org/docs/5.0.x/concepts-architecture-overview/).
Configura la [retención de mensajes confirmados](https://pulsar.apache.org/docs/5.0.x/cookbooks-retention-expiry/)
antes de publicar. El tiempo de vida de un mensaje determina cuánto puede
permanecer sin confirmar. Aumentarlo por sí solo no conservaría los
reembolsos del ejemplo.

## ¿Cuánto tarda el lector en ponerse al día?

Supón que llegan **100 eventos por segundo**. Al volver a leer los últimos
90 minutos, el proceso empieza con 540 000 eventos pendientes. Si procesa
250 eventos por segundo mientras siguen llegando pedidos, reduce el atraso
en 150 eventos por segundo. A ese ritmo constante, tardaría **una hora**
en ponerse al día. Con 100 eventos por segundo, el atraso seguiría igual.

Son cifras ilustrativas. Mide el recorrido completo hasta la escritura en
el destino. Después, repite la prueba con una partición lenta y una
interrupción entre la escritura y la confirmación.

1. Registra el evento más antiguo disponible y la última posición válida
   de cada partición o flujo. Si el historial caducó, recupera lo que falta
   del registro contable o de un [archivo independiente](object-storage.md).
2. Guarda el reembolso y su identificador de evento en la misma transacción
   de base de datos, con una restricción de unicidad para el identificador.
   Reinicia el consumidor antes de que confirme el mensaje. Una segunda
   entrega debe dejar el total intacto.
3. Concilia el monto por moneda y cuenta los identificadores distintos
   antes de dirigir las consultas a la [tabla corregida](lakehouse-table-formats.md).
   Excluye del reprocesamiento los servicios de pagos y notificaciones.

Pausa y reinicia los workers en [Failure Lab](../projects/tools.md#failure-lab)
para ver cómo se vacía una cola pequeña mientras llegan nuevos eventos.
Para la [observabilidad](observability.md) en producción, mide la antigüedad
del evento pendiente más antiguo y la diferencia entre los reembolsos del
informe y los del registro contable. Solo la segunda señal habría detectado
el error original.
