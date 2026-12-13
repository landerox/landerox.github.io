---
title: Blog
description: "Comparaciones tecnológicas prácticas: una explicación breve, resultados y fuentes detrás de cada recomendación."
hide:
  - toc
icon: material/post-outline
---

<!-- markdownlint-disable MD003 MD013 MD033 -->

# :material-post-outline: Blog

> Nueve comparativas de herramientas para mover, almacenar y consultar datos.
> [Cómo las califico](#como-califico-las-herramientas)

<div class="grid cards blog-grid" markdown>

* :material-database-outline: **Almacenamiento de objetos**{ #almacenamiento-y-lakehouse }

    ¿Garage, Silo o Ceph? Revisa la compatibilidad S3, la retención y la recuperación.

    [:octicons-arrow-right-24: Comparar almacenamiento](object-storage.md)

* :material-table-multiple: **Tablas de lakehouse**

    ¿Qué pasa cuando varios procesos escriben en Iceberg, Delta Lake o DuckLake?

    [:octicons-arrow-right-24: Comparar formatos](lakehouse-table-formats.md)

* :material-source-branch: **Orquestación de flujos**{ #pipelines-de-datos }

    ¿Qué se vuelve a ejecutar después de un fallo en Airflow, Dagster, Kestra o Flyte?

    [:octicons-arrow-right-24: Comparar orquestadores](workflow-orchestrators.md)

* :material-table-arrow-right: **Transformación de datos**

    Planifica un cambio de modelo y un backfill con dbt, SQLMesh, Dataform o Bruin.

    [:octicons-arrow-right-24: Comparar herramientas](data-transformation.md)

* :material-database-search-outline: **Bases de datos OLAP**{ #bases-de-datos }

    ¿Qué consultas conviene ejecutar en DuckDB, ClickHouse, Trino o un warehouse compartido?

    [:octicons-arrow-right-24: Comparar motores OLAP](olap-databases.md)

* :material-vector-polyline: **Bases vectoriales**

    Prueba filtros, recall y consumo de memoria con pgvector, Qdrant y Valkey Search.

    [:octicons-arrow-right-24: Comparar búsqueda vectorial](vector-databases.md)

* :material-graph-outline: **Bases de grafos**

    Elige entre Neo4j, JanusGraph y FalkorDB según los recorridos y el despliegue.

    [:octicons-arrow-right-24: Comparar grafos](graph-databases.md)

* :material-chart-box-outline: **BI y visualización**{ #inteligencia-de-negocio }

    ¿Quién puede consultar, compartir o exportar datos en Superset, Metabase y Lightdash?

    [:octicons-arrow-right-24: Comparar herramientas de BI](business-intelligence.md)

* :material-pulse: **Observabilidad**{ #observabilidad }

    Investiga un incidente con métricas, logs y perfiles de OpenTelemetry y Grafana.

    [:octicons-arrow-right-24: Comparar telemetría](observability.md)

</div>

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

## Lee a través de la plataforma

El almacenamiento conserva las entradas. La orquestación coordina las
transformaciones. Los modelos alimentan motores analíticos y BI; la búsqueda
vectorial y los grafos responden preguntas diferentes. La observabilidad ayuda
a investigar el comportamiento del sistema. Sigue los enlaces entre artículos
para elegir las capas que necesita tu aplicación.

<figure class="architecture-diagram architecture-overview">
  <ol class="architecture-flow" role="list">
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">01</span>
      <strong class="architecture-stage__title">Almacenamiento y tablas abiertas</strong>
      <p>El almacenamiento de objetos conserva las entradas inmutables mientras los formatos de tabla y catálogos registran snapshots, esquemas y compactación.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">02</span>
      <strong class="architecture-stage__title">Orquestación y modelos</strong>
      <p>Los orquestadores coordinan reintentos y backfills mientras las herramientas de transformación validan contratos y publican modelos reproducibles.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">03</span>
      <strong class="architecture-stage__title">Consultas y decisión</strong>
      <p>Los motores OLAP y el BI sirven métricas gobernadas; las bases vectoriales y de grafos resuelven similitud con filtros y recorridos.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">04</span>
      <strong class="architecture-stage__title">Telemetría transversal</strong>
      <p>Los recolectores, métricas, logs, trazas y perfiles exponen saturación, errores y latencia en cada capa de almacenamiento, pipelines y consultas.</p>
    </li>
  </ol>
  <figcaption>Cómo se conectan las nueve comparaciones en una plataforma. Cada capa entrega estado durable o telemetría a la siguiente para aislar y reproducir fallos.</figcaption>
</figure>
