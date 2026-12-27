---
title: "Bases de datos OLAP open source"
reviewed: 2026-12-27
description: "Compara ClickHouse, Doris, StarRocks, Trino, Druid, Pinot y DuckDB, además de alternativas AGPL: cargas SQL, despliegue, licencias y recuperación."
tags:
  - Almacenamiento
  - Consultas
icon: material/database-search-outline
---

<!-- markdownlint-disable MD013 -->

# :material-database-search-outline: Bases de datos OLAP open source

> Empieza por las consultas y el objetivo de frescura.
> [:material-arrow-down: Ir a la tabla](#comparacion-de-un-vistazo){ .comparison-jump }

Consultar Parquet en un portátil y servir dashboards concurrentes a clientes
son cargas analíticas. Justifican arquitecturas distintas. Compararía forma
de las consultas, actualizaciones, retraso de ingesta y recuperación antes
de comparar cifras de rendimiento.

<figure class="architecture-diagram architecture-overview">
  <ol class="architecture-flow" role="list">
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">01</span>
      <strong class="architecture-stage__title">Ingesta y lotes</strong>
      <p>Streams, logs CDC o archivos en almacenamiento de objetos entran en lotes acotados para no saturar merges ni creación de segmentos.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">02</span>
      <strong class="architecture-stage__title">Diseño columnar e índices</strong>
      <p>Los datos se ordenan, comprimen y particionan en partes columnares, segmentos o Parquet externos con mapas de zona e índices de salto.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">03</span>
      <strong class="architecture-stage__title">Ejecución vectorizada</strong>
      <p>Motores en proceso o coordinadores MPP podan particiones, empujan filtros y ejecutan escaneos vectorizados, agregaciones y joins.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">04</span>
      <strong class="architecture-stage__title">Concurrencia y recuperación</strong>
      <p>Vistas materializadas, réplicas, snapshots y almacenamiento profundo fijan cuántos lectores simultáneos atiende el sistema y cómo se recupera.</p>
    </li>
  </ol>
  <figcaption>Recorrido analítico desde la ingesta hasta la consulta. Motores embebidos, SQL federado y almacenes columnares distribuidos priorizan etapas distintas.</figcaption>
</figure>

## Comparación de un vistazo {#comparacion-de-un-vistazo}

**Fuentes revisadas en diciembre de 2026.**{ .review-date }
Cada nota corresponde al uso de
su fila. Consulta el desglose debajo de la tabla y el [método de evaluación](index.md#como-califico-las-herramientas).

| Proyecto | Calificación | Licencia | Uso recomendado | Límite principal |
| :--- | :--- | :--- | :--- | :--- |
| [DuckDB 2.0.1](https://github.com/duckdb/duckdb/tree/v2.0.1) | <span class="tool-rating" data-rating="5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">5/5</span></span> | MIT | Analítica embebida, exploración de Parquet y procesos batch acotados | La base nativa dentro del proceso tiene un único proceso escritor; un servicio compartido requiere otro diseño. |
| [ClickHouse 26.12.9.19](https://github.com/ClickHouse/ClickHouse/tree/v26.12.9.19-stable) | <span class="tool-rating" data-rating="4.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4,5/5</span></span> | Apache-2.0 | SQL columnar sobre eventos y datasets analíticos | Diseño de tablas, lotes de ingesta, merges y replicación necesitan decisiones explícitas. |
| [Apache Doris 4.2.0](https://github.com/apache/doris/tree/4.2.0) | <span class="tool-rating" data-rating="4.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4,5/5</span></span> | Apache-2.0; excepciones en dependencias | Analítica SQL compartida, reporting y consultas al lake | Hay que operar metadatos frontend y datos backend; el despliegue cambia los componentes. |
| [StarRocks 4.2.1](https://github.com/StarRocks/starrocks/tree/4.2.1) | <span class="tool-rating" data-rating="4.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4,5/5</span></span> | Apache-2.0 | BI, joins, vistas materializadas y analítica del lake | Topología de almacenamiento y cómputo y actualización de vistas forman parte del diseño. |
| [Trino 484](https://github.com/trinodb/trino/tree/484) | <span class="tool-rating" data-rating="4.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4,5/5</span></span> | Apache-2.0 | SQL federado sobre tablas lakehouse y bases existentes, sin cargar antes los datos | No almacena datos: la organización de archivos, el catálogo y cada conector fijan su rendimiento. |
| [ParadeDB 0.28.4](https://github.com/paradedb/paradedb/tree/v0.28.4) | <span class="tool-rating" data-rating="4.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4,5/5</span></span> | AGPLv3 | Búsqueda y agregaciones analíticas dentro de PostgreSQL | Es una extensión que comparte recursos PostgreSQL, con un alcance distinto al de un warehouse distribuido. |
| [Apache Druid 39.0.0](https://github.com/apache/druid/tree/druid-39.0.0) | <span class="tool-rating" data-rating="4"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4/5</span></span> | Apache-2.0 | Analítica temporal de eventos con ingesta continua | Segmentos, deep storage y metadatos requieren planes de recuperación distintos. |
| [Apache Pinot 1.6.1](https://github.com/apache/pinot/tree/release-1.6.1) | <span class="tool-rating" data-rating="3.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">3,5/5</span></span> | Apache-2.0 | Analítica integrada en una aplicación | La selección de índices y el diseño de tablas real-time/offline condicionan el resultado. |

??? info faq-item "Cómo se calculó cada calificación"
    Cinco criterios de 0, 0,5 o 1 punto. Topes: upstream archivado 1, sin
    versión estable en 18 meses 2, sin versión de disponibilidad general 2,5.
    "Edición abierta" puntúa lo que incluye la edición open source sin nivel
    de pago. Puntuado en diciembre de 2026 con el repositorio, las versiones y la
    documentación oficiales; el método está en el
    [índice del Blog](index.md#como-califico-las-herramientas).

    | Proyecto | Mantenimiento | Edición abierta | Madurez | Operación | Interoperabilidad | Calificación |
    | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
    | DuckDB | 1 | 1 | 1 | 1 | 1 | 5 |
    | ClickHouse | 1 | 1 | 1 | 0,5 | 1 | 4,5 |
    | Apache Doris | 1 | 1 | 1 | 0,5 | 1 | 4,5 |
    | StarRocks | 1 | 1 | 1 | 0,5 | 1 | 4,5 |
    | Trino | 1 | 1 | 1 | 0,5 | 1 | 4,5 |
    | ParadeDB | 1 | 1 | 0,5 | 1 | 1 | 4,5 |
    | Apache Druid | 1 | 1 | 1 | 0 | 1 | 4 |
    | OpenObserve | 1 | 0,5 | 0,5 | 1 | 1 | 4 |
    | Apache Pinot | 1 | 1 | 1 | 0 | 0,5 | 3,5 |

[AGPLv3 es open source](https://spdx.org/licenses/AGPL-3.0-only.html); Apache, MIT
y AGPL representan elecciones de licencia distintas. Identifica la
compilación y extensiones exactas. Doris documenta
[excepciones de licencias de terceros](https://github.com/apache/doris/blob/4.2.0/thirdparty/LICENSE.txt).
Las ediciones cloud comerciales quedan fuera de estas etiquetas del núcleo.

## Empieza por la carga

- **Archivos locales o un paso analítico dentro de una aplicación:** empezaría
  con DuckDB. Mediría memoria y disco temporal antes de introducir un clúster.
  Un informe diario no exige automáticamente un servicio de base de datos
  permanente.
- **Una plataforma BI compartida con joins y dimensiones cambiantes:**
  compararía Doris y StarRocks con SQL representativo y el cliente BI real.
  Incluiría ClickHouse si encajan su ingesta y modelo de tablas. La
  compatibilidad del protocolo no demuestra semántica SQL idéntica.
- **Dashboards de eventos y analítica operativa:** compararía ClickHouse,
  Druid y Pinot. Reproduciría intervalos temporales, selectividad de filtros,
  usuarios concurrentes e ingesta mientras corren las consultas.
- **SQL sobre tablas lakehouse que siguen en el almacenamiento de objetos:**
  empezaría con Trino cuando las tablas Iceberg, Delta o Hudi son la fuente de
  verdad y varios motores deben leerlas. Elegiría ClickHouse, Doris o
  StarRocks cuando el serving de baja latencia justifica cargar los datos en
  su propio almacenamiento.
- **Búsqueda de aplicación y agregaciones sobre datos PostgreSQL existentes:**
  evaluaría ParadeDB antes de crear otro pipeline de ingesta. La decisión
  debe incluir contención con transacciones y actualizaciones de extensiones.

No los ordenaría por una única latencia publicada. Un dataset preagregado,
una caché caliente y un join exacto sobre datos originales son pruebas
distintas.

## Versiones y notas operativas

??? info faq-item "Trino — un motor de consulta, no un almacén"
    **Versión revisada: [484, publicada el 2026-10-15](https://trino.io/docs/current/release/release-484.html).** Un coordinador
    planifica cada consulta y los workers leen los datos en su lugar mediante
    [conectores](https://trino.io/docs/current/connector.html) para Iceberg,
    Delta Lake, Hudi y bases relacionales. No carga ni guarda nada, así que el
    catálogo, el tamaño de los archivos y las particiones deciden casi todo el
    resultado. Las distribuciones comerciales añaden funciones que aquí no se
    califican.

    Consulta una tabla Iceberg particionada mientras cambian sus snapshots,
    mide el tiempo de planificación con un árbol de metadatos grande y detén
    un worker a mitad de consulta con la
    [ejecución tolerante a fallos](https://trino.io/docs/current/admin/fault-tolerant-execution.html)
    activada. Verifica el control de acceso con el plugin que vayas a usar.

??? info faq-item "ClickHouse — el diseño de tablas es una decisión operativa"
    La [introducción](https://clickhouse.com/docs/get-started/about/intro)
    describe SQL columnar, joins y replicación asíncrona. En la familia
    [MergeTree](https://clickhouse.com/docs/reference/engines/table-engines/mergetree-family/mergetree),
    ordenación, particiones y merges en segundo plano influyen en ingesta
    y consultas. La tabla cubre la versión estable mensual. Si necesitas
    más tiempo de soporte, compárala con 26.8.78.4 LTS en la
    [lista de versiones](https://github.com/ClickHouse/ClickHouse/releases).

    Probaría el tamaño real de los lotes, correcciones tardías y borrados
    junto con las consultas. Mediría presión de merges y retraso de réplicas.
    La replicación aporta copias adicionales; un backup restaurable de forma
    independiente sigue necesitando su propio ensayo.

??? info faq-item "Doris — incluir metadatos y modo de despliegue"
    La [arquitectura revisada](https://github.com/apache/doris/tree/4.2.0#overall-architecture)
    describe responsabilidades frontend y backend, y distingue despliegues
    con almacenamiento y cómputo integrados o separados.

    Reproduciría joins y actualizaciones con el SQL del cliente de producción;
    después recuperaría metadatos frontend y datos juntos. Una lista menor
    de componentes ayuda si el equipo entiende sus dominios de fallo.
    Validaría las licencias de las dependencias del binario elegido.

??? info faq-item "StarRocks — probar vistas y lake con datos cambiantes"
    La [descripción del proyecto](https://docs.starrocks.io/docs/introduction/StarRocks_intro/)
    presenta ejecución MPP, motor columnar, vistas materializadas, ingesta
    continua y por lotes, y acceso a data lakes.

    Compararía consultas directas y vistas materializadas tras una
    actualización tardía de dimensión. Registraría retraso de actualización
    y espacio adicional, además de velocidad. Para el lake incluiría
    disponibilidad del catálogo, peticiones al object store y lecturas en
    frío. En [4.2.1](https://github.com/StarRocks/starrocks/releases/tag/4.2.1),
    los nodos con datos compartidos que tienen Data Cache y StarCache
    activos usan por defecto el planificador de E/S remota. Mide la latencia
    de lectura y las peticiones al almacenamiento durante escaneos simultáneos.

??? info faq-item "Druid — proteger los segmentos y su catálogo"
    [Druid 39.0.0](https://github.com/apache/druid/releases/tag/druid-39.0.0)
    exige Java 25. Revisa las imágenes de los servicios y el runtime de las
    tareas antes de actualizar.

    El [deep storage](https://druid.apache.org/docs/latest/design/deep-storage/)
    de Druid conserva segmentos durables fuera de los procesos de consulta.
    Su [arquitectura](https://druid.apache.org/docs/latest/design/architecture/)
    separa responsabilidades de ingesta y consulta.

    Verificaría retraso de ingesta, eventos tardíos y recuperación tras perder
    nodos de consulta. Protegería tanto metadatos como deep storage. Si se
    utiliza rollup, documentaría el detalle descartado al ingerir y si el
    origen conserva datos suficientes para reconstruirlo.

??? info faq-item "Pinot — el tráfico de aplicación debe guiar el ensayo"
    [Pinot 1.6](https://docs.pinot.apache.org/reference/release-notes/releases/1.6.0)
    requiere Java 25 o superior para sus servicios. Los clientes Java y JDBC
    siguen generando bytecode para Java 11. Comprueba ambos entornos por separado.

    [Pinot 1.6.1](https://github.com/apache/pinot/releases/tag/release-1.6.1)
    cambia cómo se aplican las políticas de acceso a tablas lógicas,
    consultas de series temporales y vistas materializadas gestionadas.
    Repite cada consulta con dos tenants y comprueba qué filas ve cada uno.

    Reproduciría tenants desbalanceados, filtros selectivos y peticiones
    concurrentes durante la ingesta. Probaría la transición entre datos
    offline y real-time buscando huecos o doble conteo. Incluiría gestión de
    segmentos y recuperación del clúster, además del endpoint SQL.

??? info faq-item "DuckDB — precisar el modelo de concurrencia"
    La [referencia de concurrencia](https://duckdb.org/docs/2.0/connect/concurrency.html)
    distingue el modelo nativo dentro del proceso: un proceso puede leer y
    escribir, o varios pueden abrir la base en modo de solo lectura.
    Se admiten varios hilos escritores dentro de ese proceso.

    Quack permite escrituras remotas mediante un servidor. DuckLake con un
    catálogo PostgreSQL es otra opción para escrituras concurrentes. Prueba
    los fallos del despliegue elegido. En [2.0.1 LTS](https://duckdb.org/2026/11/20/announcing-duckdb-201),
    incluye actualizaciones donde varias filas de origen coinciden con una de
    destino. Deduplica la entrada si el valor final debe ser determinista.

??? info faq-item "ParadeDB — una opción AGPL dentro de PostgreSQL"
    El [código revisado](https://github.com/paradedb/paradedb/tree/v0.28.4)
    incorpora búsqueda de texto y agregaciones mediante la extensión
    `pg_search`, con Tantivy y DataFusion. El límite de despliegue sigue
    siendo PostgreSQL.

    Probaría la combinación soportada de PostgreSQL y extensión,
    mantenimiento de índices y tráfico mixto de transacciones y búsquedas.
    Mantendría un plan de recuperación para ambos. Es una alternativa de
    búsqueda y analítica sobre datos existentes; esto no demuestra paridad
    con un warehouse distribuido.

## Un candidato AGPL especializado

[OpenObserve](https://github.com/openobserve/openobserve) <span class="tool-rating" data-rating="4"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4/5</span></span> es una plataforma
de observabilidad AGPLv3 para
[logs, métricas y trazas](https://openobserve.ai/docs/) con consultas
analíticas. Lo evaluaría para búsqueda de telemetría, retención y dashboards.

Para [1.3.0](https://github.com/openobserve/openobserve/releases/tag/v1.3.0)
(2026-12-23), revisa qué controles incluye la edición abierta. Repite una
búsqueda de logs durante una ingesta sostenida y mide el costo de retención
en el backend elegido.

## Una prueba que pueda cambiar la decisión

Usa el mismo dataset de eventos y dimensión de clientes en cada candidato.
Documenta particionado, índices, replicación, hardware y preprocesamiento.

1. **Corrección:** reconcilia conteos y sumas tras ingesta duplicada, un
   evento tardío, una dimensión actualizada y un borrado. Distingue
   agregaciones exactas y aproximadas.
2. **Frescura:** mide desde el evento de origen hasta su disponibilidad en
   consulta, además de p50/p95/p99 de consulta. Una respuesta rápida con
   datos antiguos puede incumplir el objetivo de negocio.
3. **Concurrencia:** ejecuta la mezcla real de consultas durante ingesta y
   mantenimiento; informa cachés frías y calientes por separado.
4. **Recuperación:** restaura datos, catálogo, permisos y offsets de ingesta
   en un entorno limpio. Compara los resultados recuperados con el origen.
5. **Costo:** incluye réplicas, índices, disco temporal, tráfico del object
   store, compactación y tiempo operativo. Fija los umbrales antes de probar.

## Completa el recorrido de los datos

Un [object store](object-storage.md) puede conservar entradas y backups.
Un [orquestador](workflow-orchestrators.md) coordina cargas y reconstrucciones.
Las [bases vectoriales](vector-databases.md) cubren otra carga de recuperación
de información. Mantén visibles esas responsabilidades al decidir si se
justifica otro servicio.

La [transformación](data-transformation.md) define los modelos que alimentan
estos motores; [BI](business-intelligence.md) presenta los resultados. Compara
[formatos lakehouse](lakehouse-table-formats.md) cuando varios motores comparten
tablas y [bases de grafos](graph-databases.md) cuando importan los recorridos.
