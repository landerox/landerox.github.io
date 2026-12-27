---
description: "Radar fechado de datos, inferencia, agentes y plataformas: cambios upstream, condiciones de adopción, compromisos y próxima evidencia."
hide:
  - toc
icon: material/microscope
---

<!-- markdownlint-disable MD013 -->

# :material-microscope: Radar tecnológico

> Un radar tecnológico con condiciones de adopción y un siguiente paso comprobable.

Sigo cambios que pueden alterar una decisión de plataforma: interoperabilidad,
costo operativo, recuperación, seguridad y esfuerzo de desarrollo.
Las recomendaciones son mi evaluación arquitectónica de las fuentes enlazadas.

<p class="research-meta">Fuentes revisadas · diciembre de 2026 · Revisar al cambiar una dependencia, carga o protocolo</p>

<div class="reading-panel" markdown="block">

## Radar de decisiones

**Usar** indica una base para el alcance descrito. **Pilotar** exige una
prueba aislada contra una referencia. **Evaluar** indica que falta evidencia
antes de convertirlo en dependencia de plataforma.

Primero, una recomendación breve; después, el razonamiento completo y sus fuentes.

<div class="comparison-source" data-comparison="radar" markdown="block">

<div class="comparison-entry" data-group="data" data-category="Datos" data-position="use" data-label="Uso selectivo" data-summary="Empezar con archivos locales; compartir formatos solo si cada herramienta conserva los datos correctamente." markdown="block">

<span id="datos-comprobar-la-portabilidad"></span>

### Analítica local, Iceberg v3 y DuckLake

[Iceberg v3](https://iceberg.apache.org/spec/) incorpora vectores de
borrado, linaje de filas y tipos nuevos. Verifica qué admite cada lector y
escritor. [DuckLake 1.1](https://ducklake.select/2026/10/21/ducklake-11/)
coordina metadatos compartidos mediante SQL y admite un catálogo PostgreSQL.
Prueba la migración del catálogo por separado de la actualización de DuckDB.

[DuckDB 2.0.1](https://duckdb.org/2026/11/20/announcing-duckdb-201) pertenece
a la rama LTS. Prueba los clientes remotos con una versión fija del protocolo
Quack. [DuckDB en Amazon Athena](https://duckdb.org/2026/12/01/duckdb-scales)
está en vista previa, y DuckDB Scales, su extensión para escalar en varios
nodos, funciona primero allí. La versión abierta está prevista para el primer
semestre de 2027, así que lo evaluaría por separado del motor embebido.

**Mi criterio:** Empezar el desarrollo local con DuckDB/Polars y Parquet.
Elegir Iceberg cuando se necesite su ecosistema de motores; pilotar DuckLake
cuando su modelo de catálogo simplifique el despliegue previsto.

**Próxima prueba:** Ejecutar inserciones, borrados y cambios de esquema en
cada motor previsto y restaurar una copia. Registrar semántica de decimales
y timestamps, snapshots, commits concurrentes y permisos. Rechazar una
migración que convierta datos silenciosamente o use un escritor sin soporte.

</div>

<div class="comparison-entry" data-group="data" data-category="Datos" data-position="use" data-label="Usar con tablas compartidas" data-summary="Añadir un catálogo compartido cuando varios motores escriban las mismas tablas; probar commits y permisos en cada uno." markdown="block">

### Catálogos abiertos para Iceberg

La interfaz [Iceberg REST](https://iceberg.apache.org/rest-catalog-spec/)
permite que distintos motores encuentren las mismas tablas y escriban en ellas.
[Apache Polaris](https://polaris.apache.org/) la implementa como software
abierto. El [catálogo de Google Cloud Lakehouse](https://docs.cloud.google.com/lakehouse/docs/lakehouse-basics)
y el [endpoint de AWS Glue](https://docs.aws.amazon.com/glue/latest/dg/connect-glu-iceberg-rest.html)
la ofrecen como servicio administrado.

**Mi criterio:** Elegir el catálogo antes de añadir un segundo motor. Usar
Polaris cuando la plataforma deba correr en servidores propios, y el catálogo
del proveedor cuando los datos ya vivan en esa nube. Un único motor local no
necesita ninguno. La [comparativa de lakehouse](../blog/lakehouse-table-formats.md)
cubre las alternativas.

**Próxima prueba:** Hacer commits desde dos motores a la vez. Revocar un rol
y comprobar que ningún motor siga leyendo los archivos con credenciales
emitidas antes. Restaurar la base del catálogo y confirmar que cada tabla
apunte a un snapshot válido. Repetir con vistas y tablas v3.

</div>

<div class="comparison-entry" data-group="data" data-category="Datos" data-position="trial" data-label="Pilotar migración" data-summary="Probar primero un proyecto existente; revisar madurez, integraciones y vuelta segura a la versión anterior." markdown="block">

### dbt v2 (antes Fusion) {#dbt-core-v2-y-fusion}

dbt Labs ahora llama dbt al motor Fusion, y dbt Core v2 es dbt OSS. Ambos
comparten el motor en Rust. Las [preguntas sobre licencias](https://www.getdbt.com/licenses-faq)
distinguen el runtime `dbt-oss` bajo Apache-2.0 de la distribución que
incluye análisis estático, funciones LSP y `dbt lint`. La
[matriz de adaptadores](https://docs.getdbt.com/docs/supported-data-platforms?version=2.0)
incluye cinco con disponibilidad general, entre ellos DuckDB en la CLI.
Spark está en vista previa pública en la CLI y ClickHouse en beta.

**Mi criterio:** Pilotar con un proyecto existente antes de cambiar el
runner de producción. Comparar adaptadores, materializaciones propias,
modelos Python, macros, consumidores de artefactos y CI. Conservar el runtime
anterior hasta demostrar equivalencia de resultados y rollback.

</div>

<div class="comparison-entry" data-group="data" data-category="Datos" data-position="evaluate" data-label="Evaluar" data-summary="Demostrar que datos más recientes y una recuperación fiable justifican operar otro servicio." markdown="block">

### Lakehouses de streaming

[Fluss 1.0](https://fluss.apache.org/docs/maintenance/tiered-storage/lakehouse-storage/)
conserva los datos recientes en su propio nivel y los copia a tablas Paimon,
Iceberg, Hudi o Lance mediante un servicio basado en Flink. Sus clientes
pueden leer esas tablas como un flujo, y otros motores pueden consultarlas
directamente. Revisar los límites de cada formato, como los de la
[integración con Iceberg](https://fluss.apache.org/docs/streaming-lakehouse/datalake-formats/iceberg/).

**Mi criterio:** Comparar con la ruta más simple CDC → log duradero →
lakehouse. Exigir corrección por tiempo de evento, backpressure, gestión
de duplicados, recuperación de cambios de esquema y una meta de frescura
medida. Otro nivel con estado debe justificar almacenamiento y operación.

</div>

<div class="comparison-entry" data-group="data" data-category="Datos" data-position="trial" data-label="Pilotar" data-summary="Añadir un motor para consultar datos recientes solo cuando el procesamiento programado de archivos no baste." markdown="block">

### Serving analítico y orquestación

ClickHouse 26.8 incorpora [SQL encadenado](https://clickhouse.com/blog/pipelined-sql-26.8),
una forma de escribir transformaciones por etapas. Es una extensión de dialecto,
no una garantía de consultas más rápidas. Kafka/Flink procesan eventos;
Airflow coordina tareas: no intercambiarlos como si resolvieran la misma carga.

**Mi criterio:** Pilotar Kafka → Flink → ClickHouse cuando consultas frescas
justifiquen un motor de serving. Conservar batch sobre Parquet/DuckDB como
referencia. Medir eventos tardíos, duplicados, lag, relectura y reconstrucción
del destino; comparar también el esfuerzo de guardia. El patrón
[medallion](https://docs.databricks.com/aws/en/lakehouse/medallion) ayuda a separar
datos recibidos, validados y de negocio, sin obligar a crear tres copias
cuando no aportan valor.

</div>

<div class="comparison-entry" data-group="ai" data-category="Inferencia" data-position="trial" data-label="Pilotar" data-summary="Aceptar más velocidad solo si calidad, tiempo de respuesta y costo total siguen cumpliendo las mismas metas." markdown="block">

### Inferencia: optimizar el trabajo útil

Separar prefill/decode, enrutar por caché KV, reutilizar prefijos y aplicar
decodificación especulativa resuelve cuellos de botella distintos. Separar
workers puede aislar prefills largos del decode, pero añade transferencia
y coordinación; la especulación depende de aceptación y compatibilidad.
[Ajuste de rendimiento en Dynamo](https://docs.nvidia.com/dynamo/kubernetes/operations/performance-tuning).

**Mi criterio:** Empezar con un servidor instrumentado o una API de
referencia. Evaluar un cambio a la vez. Seleccionar modelos mediante tareas
versionadas, requisitos de licencia y límites del hardware, en lugar de
mantener una lista del modelo permanentemente “mejor”.

**Próxima prueba:** Variar tasa de llegada y concurrencia con caché fría y
caliente. Publicar calidad, TTFT, latencia entre tokens, p95/p99, rechazos,
colas y costo por tarea correcta. Comprobar aislamiento de caché por tenant.
Una mediana mejor con peor cola de latencia o calidad no pasa el mismo
criterio de aceptación.

</div>

<div class="comparison-entry" data-group="ai" data-category="Agentes" data-position="trial" data-label="Pilotar actualizaciones" data-summary="Actualizar tras probar permisos, compatibilidad y reintentos que podrían repetir una acción." markdown="block">

<span id="agentes-protocolos-estado-y-autoridad"></span>

### MCP 2026-07-28 y A2A 1.0

La revisión MCP de julio cambia a un núcleo de protocolo sin estado,
modifica descubrimiento y solicitudes, añade cabeceras de enrutamiento
y refuerza autorización. El estado de aplicación sigue necesitando un lugar
explícito. A2A 1.0 define comunicación entre agentes, una frontera distinta
del acceso a herramientas.
[Notas de MCP](https://blog.modelcontextprotocol.io/posts/2026-07-28/),
[anuncio de A2A 1.0](https://a2a-protocol.org/dev/blog/2026/03/12/a2a-protocol-ships-v10-production-ready-standard-for-agent-to-agent-communication/).

**Mi criterio:** Fijar una pareja cliente/servidor probada y migrar de forma
deliberada. Revisar el diseño anterior de sesiones de transporte. Incorporar
A2A cuando la responsabilidad cruce runtimes. Dar a cada agente su propia
identidad y explicitar permisos por herramienta. NIST tiene en curso un
[proyecto sobre identidad y autorización de agentes](https://pages.nist.gov/nccoe-ai-identity/);
conviene seguirlo antes de construir un esquema propio.

**Próxima prueba:** Credenciales vencidas o de otra audiencia, confusión de
identidad, cruces entre tenants, cancelación, duplicados y reinicio alrededor
de un efecto aprobado. Un protocolo o esquema de salida no vuelve
determinista el razonamiento ni impide por sí solo un bucle.

</div>

<div class="comparison-entry" data-group="ai" data-category="Agentes" data-position="evaluate" data-label="Evaluar" data-summary="Conservar memoria solo si encuentra información útil, respeta el borrado y mantiene permisos explícitos." markdown="block">

### Memoria de agentes

La memoria persistente solo aporta valor si mejora la recuperación y se puede
gobernar. Un dato incorrecto retenido puede contaminar tareas posteriores,
y un atacante puede introducirlo a propósito.

**Mi criterio:** Empezar con contexto de sesión explícito y búsqueda
léxica/vectorial. Pilotar memoria con grafos cuando las relaciones justifiquen
su extracción. Mantener procedencia, fechas de validez, filtros por tenant
y propagación de borrados. Probar inyección desde documentos, respuestas
de herramientas y memoria.
OWASP recoge estos riesgos en sus listas para
[aplicaciones LLM](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/tree/main/2026/final)
y para [agentes](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/).

**Próxima prueba:** Comparar contra una referencia sin memoria en tareas
reservadas. Borrar una fuente y comprobar que no reaparece. Introducir una
instrucción falsa en un documento y verificar que no sobreviva en una sesión
posterior.

</div>

<div class="comparison-entry" data-group="ai" data-category="Evaluación" data-position="use" data-label="Usar" data-summary="Comprobar resultados reales y fallos; comparar la evaluación de IA con el criterio humano." markdown="block">

### Evaluación: medir resultados y calibrar jueces

La evaluación de agentes necesita resultados por tarea y fallos operativos.
Aserciones de código, rúbricas de modelos y revisión humana tienen propósitos
distintos; los jueces de IA requieren calibración. El propio harness puede
introducir estado compartido o errores de calificación.
[Metodología de evaluación](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents).

**Mi criterio:** Usar pruebas deterministas para permisos, esquemas,
integridad y resultados conocidos. Reservar jueces de IA para aspectos
subjetivos con rúbrica y etiquetas humanas. Publicar ensayos fallidos
y variabilidad; separar mejoras de capacidad de protección contra regresiones.

**Próxima prueba:** Reservar datos por fuente y fecha, reproducir fallos
representativos y comparar jueces con etiquetas humanas. Los benchmarks
públicos aportan ideas; su clasificación no demuestra idoneidad para un flujo
privado.

</div>

<div class="comparison-entry" data-group="platform" data-category="Plataformas" data-position="trial" data-label="Pilotar" data-summary="Compartir asignación y enrutamiento de GPU solo si varios equipos lo necesitan y pueden recuperarse de fallos." markdown="block">

### Plataformas: asignar, enrutar y recuperar

[DRA](https://kubernetes.io/docs/concepts/resource-management/dynamic-resource-allocation/)
de Kubernetes, estable desde 1.35, asigna dispositivos mediante solicitudes y
drivers. La [planificación en grupo](https://kubernetes.io/blog/2026/12/17/kubernetes-v1-38-workload-aware-scheduling),
en beta, ubica un conjunto de Pods completo o no ubica ninguno. Después, un
gateway de inferencia elige endpoints con información del serving. Cada capa
tiene sus propios requisitos de compatibilidad.

[Gateway API Inference Extension](https://github.com/kubernetes-sigs/gateway-api-inference-extension)
se está dividiendo: su API InferencePool pasa a Gateway API y el selector de
endpoints ahora vive en [llm-d Router](https://github.com/llm-d/llm-d-router).

**Mi criterio:** Pilotar cuando varios equipos compartan una flota.
Partir de soporte documentado de drivers y gateway, identidad de cargas,
controles de admisión, procedencia de imágenes y restauración. La lista de
[Kubernetes AI Conformance](https://github.com/cncf/k8s-ai-conformance) ayuda
a preseleccionar plataformas, pero no sustituye una prueba con la carga
propia. Un único servicio puede necesitar mucho menos.

**Próxima prueba:** Caída de driver, drenado de nodos GPU, pérdida de
capacidad, rollback de modelo, vecinos ruidosos y admisión denegada.
Las políticas sobre un plan Terraform/OpenTofu complementan la detección
de deriva en runtime; ninguna observa todo el sistema.
Consultar los [criterios de producción](blueprints.md#criterios-para-produccion).

</div>

<div class="comparison-entry" data-group="platform" data-category="Observabilidad" data-position="use" data-label="Usar" data-summary="Relacionar cada solicitud con su resultado y costo, sin exponer contenido sensible." markdown="block">

### Observabilidad y costo: versionar el contrato

Fija las [convenciones GenAI de OpenTelemetry](https://github.com/open-telemetry/semantic-conventions-genai)
junto con la instrumentación y revisa la estabilidad por señal.
[FOCUS 1.5](https://focus.finops.org/docs/specification/v1-5/) amplía los
datos sobre precios de modelos y atribución de solicitudes. Comprueba qué
campos exporta el proveedor y relaciona cada cargo con el resultado que
registra la aplicación.

**Mi criterio:** Relacionar identidad de solicitud, revisión de modelo/ruta,
tokens, latencia, resultado y costo asignado. Omitir contenido sensible de
prompts y herramientas por defecto. Controlar cardinalidad, muestreo,
retención y gasto de telemetría.

**Próxima prueba:** Conciliar una factura representativa con trazas,
incluyendo reintentos, caché, GPU ociosas y egress. Aplicar presupuestos
en código y señalar costos sin atribuir. Continuar los experimentos en
[Laboratorios de investigación](labs.md#contrato-de-evidencia).

</div>

</div>

</div>

## Versiones y canales de publicación {#release-watch}

Estas versiones orientan mis próximas pruebas. Fijo la compilación exacta para cada ensayo.

| Tecnología | Versión revisada | Próxima comprobación |
| :--- | :--- | :--- |
| [DuckDB](https://duckdb.org/2026/11/20/announcing-duckdb-201) | 2.0.1 LTS | Verificar coincidencias duplicadas al actualizar y probar los clientes remotos por separado. |
| [DuckLake](https://ducklake.select/2026/10/21/ducklake-11/) | 1.1 | Migrar una copia del catálogo y comparar lecturas y escrituras concurrentes. |
| [Apache Polaris](https://github.com/apache/polaris/releases/tag/apache-polaris-1.10.0) | 1.10.0 | Actualizar una copia del catálogo y repetir las pruebas de commits concurrentes y permisos. |
| [dbt](https://github.com/dbt-labs/dbt/releases/tag/v2.0.15) | 2.0.15 | Comparar adaptadores, macros y artefactos con la rama 1.12. |
| [Apache Kafka](https://kafka.apache.org/blog/2026/10/22/apache-kafka-4.4.0-release-announcement/) | 4.4.0 | Ensayar la actualización de brokers y clientes, la recuperación y la compatibilidad del estado. |
| [Apache Airflow](https://airflow.apache.org/docs/apache-airflow/3.4.1/release_notes.html) | 3.4.1 | Probar providers y serialización XCom. Revisar por separado las versiones de Composer y MWAA. |
| [ClickHouse](https://github.com/ClickHouse/ClickHouse/releases/tag/v26.8.78.4-lts) | 26.8.78.4 LTS | Comparar el SQL encadenado con una referencia batch antes de probar la [rama estable 26.12](https://github.com/ClickHouse/ClickHouse/releases/tag/v26.12.9.19-stable). |
| [Polars](https://github.com/pola-rs/polars/releases/tag/py-2.2.0) | 2.2.0 (Python) | Ejecutar las mismas transformaciones locales y validar esquemas y tipos de salida. |
| [Apache Fluss](https://github.com/apache/fluss/releases/tag/v1.0.0) | 1.0.0 | Recuperar un flujo durante el traslado de datos al lakehouse. |
| [vLLM](https://github.com/vllm-project/vllm/releases/tag/v0.36.0) | 0.36.0 | Repetir las mismas pruebas de calidad y carga antes de reemplazar la versión actual. |
| [Kubernetes](https://kubernetes.io/blog/2026/12/16/kubernetes-v1-38-release/) | 1.38.0 | Comprobar el soporte de drivers GPU y probar la planificación en grupo, todavía en beta. |
| [MCP](https://modelcontextprotocol.io/specification/2026-07-28) | 2026-07-28 | Probar una pareja fija de cliente y servidor con credenciales vencidas o de otra audiencia. |
| [FOCUS](https://focus.finops.org/docs/specification/v1-5/) | 1.5 | Conciliar los cargos de cada modelo con las tareas completadas y los reintentos. |
