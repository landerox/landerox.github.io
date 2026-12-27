---
title: "Blog · Comparativas de tecnología"
description: "Comparaciones tecnológicas prácticas: una explicación breve, resultados y fuentes detrás de cada recomendación."
hide:
  - toc
icon: material/post-outline
---

<!-- markdownlint-disable MD003 MD013 MD033 -->

# :material-post-outline: Comparativas de tecnología

> Once decisiones de arquitectura, con versiones, licencias y límites de cada herramienta.
> [Cómo las califico](#como-califico-las-herramientas){ .comparison-jump }

## Almacenamiento y lakehouse {#almacenamiento-y-lakehouse .blog-group}

<div class="grid cards blog-grid" markdown>

* :material-database-outline: **Almacenamiento de objetos**

    ¿Garage, Silo o Ceph? Revisa la compatibilidad S3, la retención y la recuperación.

    [:octicons-arrow-right-24: Comparar almacenamiento](object-storage.md)

* :material-table-multiple: **Tablas de lakehouse**

    ¿Qué pasa cuando varios procesos escriben en Iceberg, Delta Lake o DuckLake?

    [:octicons-arrow-right-24: Comparar formatos](lakehouse-table-formats.md)

</div>

## Pipelines de datos {#pipelines-de-datos .blog-group}

<div class="grid cards blog-grid" markdown>

* :material-access-point-network: **Flujos de eventos**

    ¿Puedes volver a leer pedidos ya procesados en Kafka, JetStream, RabbitMQ o Pulsar?

    [:octicons-arrow-right-24: Comparar flujos de eventos](event-streaming.md)

* :material-source-branch: **Orquestación de flujos**

    ¿Qué se vuelve a ejecutar después de un fallo en Airflow, Dagster, Kestra o Flyte?

    [:octicons-arrow-right-24: Comparar orquestadores](workflow-orchestrators.md)

* :material-table-arrow-right: **Transformación de datos**

    Planifica un cambio de modelo y un backfill con dbt, SQLMesh, Dataform o Bruin.

    [:octicons-arrow-right-24: Comparar herramientas](data-transformation.md)

</div>

## Bases de datos {#bases-de-datos .blog-group}

<div class="grid cards blog-grid" markdown>

* :material-database-search-outline: **Bases de datos OLAP**

    ¿Qué consultas conviene ejecutar en DuckDB, ClickHouse, Trino o un warehouse compartido?

    [:octicons-arrow-right-24: Comparar motores OLAP](olap-databases.md)

* :material-vector-polyline: **Bases vectoriales**

    Prueba filtros, recall y consumo de memoria con pgvector, Qdrant y Valkey Search.

    [:octicons-arrow-right-24: Comparar búsqueda vectorial](vector-databases.md)

* :material-graph-outline: **Bases de grafos**

    Elige entre Neo4j, JanusGraph y FalkorDB según los recorridos y el despliegue.

    [:octicons-arrow-right-24: Comparar grafos](graph-databases.md)

</div>

## Visualización y observabilidad {#bi-y-observabilidad .blog-group}

<div class="grid cards blog-grid" markdown>

* :material-chart-box-outline: **BI y visualización**{ #inteligencia-de-negocio }

    ¿Quién puede consultar, compartir o exportar datos en Superset, Metabase y Lightdash?

    [:octicons-arrow-right-24: Comparar herramientas de BI](business-intelligence.md)

* :material-pulse: **Observabilidad**{ #observabilidad }

    Investiga un incidente con métricas, logs y perfiles de OpenTelemetry y Grafana.

    [:octicons-arrow-right-24: Comparar telemetría](observability.md)

</div>

## Infraestructura de IA {#infraestructura-de-ia .blog-group}

<div class="grid cards blog-grid" markdown>

* :material-expansion-card: **Servidores de inferencia LLM**

    ¿vLLM, SGLang, llama.cpp u Ollama para servir un modelo en tus propias GPU?

    [:octicons-arrow-right-24: Comparar servidores](llm-inference-servers.md)

</div>

## Cómo se conectan las herramientas

Un pedido puede pasar por las cuatro etapas. Si un informe muestra ventas
duplicadas, sigue el identificador del pedido desde el registro original
hasta la consulta que calcula los ingresos.

<figure class="architecture-diagram architecture-overview">
  <ol class="architecture-flow" role="list">
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">01</span>
      <strong class="architecture-stage__title">Almacenamiento y tablas abiertas</strong>
      <p>Guarda el pedido original. Comprueba qué versión de la tabla leyó el proceso que generó el informe.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">02</span>
      <strong class="architecture-stage__title">Eventos y procesos</strong>
      <p>Comprueba si el consumidor leyó el mismo evento dos veces o si un reintento volvió a insertar la fila.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">03</span>
      <strong class="architecture-stage__title">Consultas e informes</strong>
      <p>Revisa si una unión de pedidos y productos sumó el total del pedido una vez por producto.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">04</span>
      <strong class="architecture-stage__title">Telemetría transversal</strong>
      <p>Usa las trazas y los recuentos de cada etapa para localizar dónde aparece el primer duplicado.</p>
    </li>
  </ol>
  <figcaption>Sigue un pedido desde el origen hasta el informe y contrasta los totales antes de repetir el proceso.</figcaption>
</figure>

## Cómo califico las herramientas {#como-califico-las-herramientas}

Califico de 1 a 5 cada herramienta para el uso indicado en su fila. Cada
criterio aporta 0, 0,5 o 1 punto. En la fecha de revisión de cada artículo
consulto el repositorio, las versiones y la documentación oficiales. La
columna de licencia identifica la edición evaluada. Admito licencias
permisivas y copyleft aprobadas por la OSI. Puntúo lo que permite hacer
esa edición.

| Criterio | 1 punto | 0,5 puntos | 0 puntos |
| :--- | :--- | :--- | :--- |
| **1. Mantenimiento** | Versión estable en los últimos 6 meses y ~100 commits en 90 días. | Versión estable en los últimos 18 meses, o menos commits que eso. | Nada estable en 18 meses, o upstream archivado. |
| **2. Edición abierta** | Cubre el encaje de punta a punta, incluidas las operaciones de día 2 (reparación, replicación/HA, identidad y control de acceso, respaldo/restauración, administración) sin función de pago. | El núcleo funciona, pero funciones operativas o de gobierno (SSO, roles, auditoría, replicación, niveles de almacenamiento, scrub/reparación, consola, modo distribuido) están en una edición de pago o servicio gestionado. | Sin licencia open source, o la edición abierta no sirve para el encaje. |
| **3. Madurez y comunidad** | Comunidad amplia de varias organizaciones con historial de producción largo (~10 mil estrellas y 5 años, o proyecto de fundación con 5+ años de versiones públicas). | Establecido pero joven, pequeño, de un solo mantenedor, en modo mantenimiento, o proyecto de fundación con menos de 5 años de versiones públicas. | Sin historial de producción. |
| **4. Alcance operativo** | Un proceso, biblioteca o extensión con respaldo y restauración documentados. | Varios roles o una dependencia externa (base de metadatos, cola u object store), o respaldos que exigen detener el servicio. | Una plataforma completa con su propia disciplina operativa. |
| **5. Interoperabilidad** | Interfaces estándar completas para el encaje (S3, Iceberg REST, OTLP, SQL y drivers, Cypher o Gremlin). | Cobertura parcial o ecosistema centrado en un motor. | Solo una interfaz propietaria. |

**Límites de la calificación.** Un repositorio archivado recibe como
máximo 1 punto. Tras 18 meses sin una versión estable, el máximo es 2.
Antes de la disponibilidad general el tope es 2,5. Uso la declaración de
aptitud para producción del propio proyecto, incluso en versiones 0.x.
Conservo las herramientas archivadas o inactivas en notas de migración
para quienes ya las usan.

Las tablas se ordenan de mayor a menor puntuación. Media estrella equivale a
medio punto. La calificación expresa mi criterio sobre la preparación para
el uso indicado. Mide el rendimiento y la recuperación con tu propia carga.
Dejo sin nota las versiones beta, las herramientas exclusivas de desarrollo
y los candidatos pendientes de revisión.
