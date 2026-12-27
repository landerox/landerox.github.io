---
description: "Investigación aplicada en inferencia, plataformas de datos y agentes, con referencias de comparación y criterios de evaluación."
hide:
  - toc
icon: material/flask
---

<!-- markdownlint-disable MD013 -->

# :material-flask: Laboratorios de investigación

> Preguntas de arquitectura de mi trabajo en cloud, datos e IA, cada una contrastada con una alternativa más simple.

Cada experimento parte de esa alternativa y de un fallo concreto que
investigar. Las etiquetas de estado siguen mi ciclo interno de investigación;
el código de clientes es confidencial.

<figure class="architecture-diagram architecture-overview">
  <ol class="architecture-flow" role="list">
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">01</span>
      <strong class="architecture-stage__title">Referencia simple</strong>
      <p>Empezar con el diseño de un nodo o por lotes más pequeño que resuelva la tarea con igual calidad antes de añadir servicios distribuidos.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">02</span>
      <strong class="architecture-stage__title">Fallo controlado</strong>
      <p>Inyectar sobrecarga, escrituras interrumpidas, expulsión de caché o entregas duplicadas para exponer dónde cede la referencia.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">03</span>
      <strong class="architecture-stage__title">Comparación medida</strong>
      <p>Cambiar una sola variable de arquitectura bajo carga reproducible, registrando latencia de cola, calidad y costo por tarea completada.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">04</span>
      <strong class="architecture-stage__title">Criterio de producción</strong>
      <p>Adoptar un componente solo cuando su recuperación operativa, límites de autorización y costo total justifiquen la superficie añadida.</p>
    </li>
  </ol>
  <figcaption>Ciclo de investigación aplicada. Cada estudio parte de una referencia mínima, inyecta fallos y mide una variable por vez antes de pasar a producción.</figcaption>
</figure>

## Estudios por estado { .reading-panel-heading }

=== "Desarrollo Activo"

    <div class="lab-entry" markdown>

    ### Servicio de inferencia {#inference-fabric-inference-fabric}

    **Propósito:** Respuestas más rápidas sin perder calidad ni ocultar costos.

    **Punto de partida:** Un servidor vLLM o SGLang con *batching* continuo y
    caché de prefijos, con cachés frías y calientes a igual calidad. Añadir
    LMCache, llm-d o Dynamo solo ante un cuello de botella medido.

    **Medir:** Espera hasta el primer token, fragmento de texto (TTFT), e
    intervalo entre tokens (ITL); latencias de cola (p95/p99), solicitudes
    completadas dentro de ambos objetivos de latencia (*goodput*), cola, memoria
    y costo por tarea correcta.

    **Probar fallos:** Sobrecarga, cancelación, expulsión de caché, bucles de
    recuperación, filtraciones entre clientes y caída del procesador de
    entradas.

    **Próxima evidencia:** Barrido de carga con GuideLLM, una optimización por
    vez. Comparar la predicción de múltiples tokens del propio modelo con
    [borradores EAGLE-3 o DFlash](https://github.com/vllm-project/vllm/blob/v0.36.0/docs/features/speculative_decoding/README.md).
    Los borradores deben justificar su memoria y tasa de aceptación. Separar
    entrada y generación debe compensar la transferencia de caché; vLLM lo
    considera
    [experimental y sin mejora de *throughput*](https://github.com/vllm-project/vllm/blob/v0.36.0/docs/features/disagg_prefill.md).

    </div>

    <div class="lab-entry" markdown>

    ### Interoperabilidad de tablas abiertas {#data-fabric-data-fabric}

    **Propósito:** Conservar resultados analíticos coherentes al cambiar de
    motor, catálogo o almacenamiento.

    **Punto de partida:** DuckDB o Polars sobre Parquet con esquemas
    explícitos. Para tablas compartidas, evaluar
    [Iceberg v3](https://iceberg.apache.org/spec/) con un catálogo REST como
    Polaris o Lakekeeper, y comparar DuckLake 1.1, que guarda los metadatos de
    tabla en SQL.

    **Medir:** Resultados equivalentes, precisión decimal, fechas y horas, nulos,
    frescura e ingesta completa frente a incremental.

    **Probar fallos:** Inserciones/borrados interrumpidos, esquemas
    incompatibles, escritores concurrentes, snapshots vencidos y recuperación.
    Repetir cambios duplicados y desordenados antes de conectar una fuente
    en vivo.

    **Próxima evidencia:** Matriz de lectores y escritores para las funciones v3
    usadas, como los vectores de borrado, y traza de recuperación. La
    [página de estado de las bibliotecas](https://iceberg.apache.org/status/) es
    solo el inicio: DuckDB, por ejemplo, actualiza y borra solo en modo
    [*merge-on-read*](https://duckdb.org/docs/2.0/core_extensions/iceberg/writing_to_iceberg.html).

    </div>

    <div class="lab-entry" markdown>

    ### Flujos agénticos durables {#agent-fabric-agent-fabric}

    **Propósito:** Reanudar flujos de IA sin repetir escrituras ni dejar que
    un modelo se conceda permisos.

    **Punto de partida:** Un agente con herramientas estructuradas y ejecución
    acotada. Para ejecuciones que deban sobrevivir a una caída, comparar los
    *checkpoints* de LangGraph con Pydantic AI sobre un
    [motor durable](https://pydantic.dev/docs/ai/capabilities/durable_execution/overview/)
    como Temporal, DBOS o Restate.
    [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
    elimina las sesiones del protocolo: mantener el estado explícito. Usar
    A2A 1.0 solo entre agentes operados de forma independiente.

    **Medir:** Tareas completadas, tiempo, costo de tokens, llamadas,
    reintentos y acciones denegadas. Validar identidad, alcance por cliente y
    argumentos fuera del modelo; un clasificador no concede autoridad.

    **Probar fallos:** Aprobaciones vencidas, una respuesta perdida después de
    escribir, entregas duplicadas, cancelación y respuestas hostiles de
    herramientas. Aislar la ejecución; acotar tiempo, tokens, llamadas y
    reintentos.

    **Próxima evidencia:** Trazas que demuestren que reanudar no repite una
    escritura aprobada: los motores reintentan el paso en curso, así que las
    escrituras necesitan claves de idempotencia. Revisar las amenazas con el
    [OWASP Top 10 agéntico](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/).

    **Complemento público:** [Repetición de agente](tools.md#interactive-agent-run)
    reproduce la caída de la que parte este estudio con cuatro estrategias de
    recuperación.

    </div>

=== "Completados"

    <div class="lab-entry" markdown>

    ### Reparación de código guiada por logs {#engineering-fabric-engineering-fabric}

    Un estudio de cómo los logs y las dependencias de datos pueden orientar
    una reparación de código revisable.

    **Alcance interno:** Diagnóstico mediante logs, linaje de dbt y propuestas
    de parches, con dependencias afectadas y validación en un entorno aislado.

    **Límite:** La propuesta debe reproducir el fallo, superar regresiones y
    recibir revisión humana antes de aplicarse. Producir un parche no
    demuestra que un incidente de producción esté resuelto. Hoy también
    protegería el flujo contra la
    [inyección de prompts desde los logs](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/blob/main/2026/final/LLM01_PromptInjection.md)
    y evaluaría los [tests unitarios de dbt](https://docs.getdbt.com/docs/build/unit-tests).

    **Trabajo relacionado con clientes:** un agente de monitoreo que diagnostica
    fallas de pipeline con LLMs locales y propone pull requests correctivos
    bajo revisión humana ([Sobre mí](../about.md#2026presente-landerox-independiente)).

    </div>

    <div class="lab-entry" markdown>

    ### Arnés de evaluación de IA {#eval-fabric-eval-fabric}

    Una forma reproducible de comparar prompts, recuperación y flujos de
    agentes.

    **Alcance interno:** Un sistema de evaluación con datasets versionados,
    aserciones deterministas y rúbricas calibradas. Las herramientas
    candidatas incluyen Pytest, Promptfoo, DeepEval y Phoenix.

    **Límite:** Reservar tareas de regresión no vistas, conservar ensayos
    fallidos y calibrar jueces de IA con etiquetas humanas. Medir éxito,
    acciones no autorizadas, latencia y costo por separado. Los jueces pueden
    compartir sesgos; el consenso no es verdad. Hoy además
    [comprobaría el éxito en cada ensayo repetido](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents),
    [corregiría las notas según el error del juez](https://arxiv.org/abs/2511.21140)
    y probaría [Inspect](https://inspect.aisi.org.uk/). Los benchmarks públicos
    también se auditan: OpenAI
    [ya no respalda SWE-bench Verified ni Pro](https://openai.com/index/separating-signal-from-noise-coding-evaluations/).

    **Complemento público:** [Estadística de evaluación](tools.md#interactive-eval-stats)
    calcula los intervalos, los tamaños de muestra y el acuerdo entre jueces en
    los que se apoya este método.

    </div>

=== "Planificados"

    <div class="lab-entry" markdown>

    ### Recuperación y memoria {#knowledge-fabric-knowledge-fabric}

    Encontrar conocimiento relevante sin retener información obsoleta o
    retirada.

    **Punto de partida:** Comparar búsqueda por palabras, vectorial e
    [híbrida con reordenamiento](https://qdrant.tech/documentation/search/hybrid-queries/)
    en PostgreSQL/pgvector o Qdrant, además de un agente que busque en los
    archivos originales. Añadir interacción tardía, token a token, solo si
    mejora los resultados.

    **Evidencia necesaria:** Ejecutar tareas no vistas con fuentes y fechas
    registradas, más casos de
    [LongMemEval](https://github.com/xiaowu0162/LongMemEval) sobre hechos
    actualizados. Borrar una fuente y comprobar que los registros derivados no
    permiten recuperarla: Graphiti, por ejemplo,
    [invalida los hechos antiguos en lugar de borrarlos](https://github.com/getzep/graphiti/blob/v1.0.1/README.md).
    Comparar relevancia, frescura y mantenimiento; añadir memoria de grafo solo
    si las consultas de relaciones lo justifican.

    </div>

    <div class="lab-entry" markdown>

    ### Decisiones validadas con políticas {#governance-fabric-governance-fabric}

    Facilitar la revisión de decisiones de arquitectura y excepciones de
    políticas.

    **Punto de partida:** Registros de decisiones
    [MADR 4.0](https://adr.github.io/madr/) cuya sección de confirmación nombra
    una comprobación de Open Policy Agent (OPA) o Conftest, con pruebas
    unitarias de políticas y excepciones que caducan.

    **Evidencia necesaria:** Comparar ejemplos aceptados y rechazados, conservar
    la [versión de la política](https://www.openpolicyagent.org/docs/management-decision-logs)
    junto a cada resultado e identificar quién aprueba excepciones. Los agentes
    pueden señalar evidencia faltante y redactar revisiones, pero no concederse
    autoridad. Un responsable acepta las excepciones y las reglas deterministas
    aplican la decisión. Registrar la evidencia que respalda cada cambio de
    política propuesto.

    </div>

    <div class="lab-entry" markdown>

    ### Plataformas reproducibles {#platform-fabric-platform-fabric}

    Hacer reproducibles los despliegues y permitir que un equipo ensaye su
    recuperación.

    **Punto de partida:** OpenTofu o Terraform, Argo CD o Flux reconciliando
    desde Git y admisión que verifique la procedencia firmada de los
    artefactos, alrededor de un procedimiento documentado de restauración.

    **Evidencia necesaria:** Recrear un entorno, restaurar estado y volúmenes, y
    revertir con el runtime y los drivers previstos. Ensayar la pérdida de una
    clave: un
    [estado cifrado de OpenTofu](https://opentofu.org/docs/language/state/encryption/)
    no se recupera sin ella. Añadir Crossplane,
    [DRA](https://kubernetes.io/docs/concepts/resource-management/dynamic-resource-allocation/)
    o Gateway API Inference Extension solo ante una necesidad demostrada.
    Registrar compatibilidad, responsabilidad de capacidad y fallos de
    dependencias; otra capa de control debe justificar su trabajo operativo.

    </div>

    <div class="lab-entry" markdown>

    ### Costo por tarea exitosa {#fabric-ops-fabric-ops}

    Relacionar cada resultado útil con su costo real y evidencia operativa.

    **Punto de partida:** Resultados de aplicación,
    [señales GenAI de OpenTelemetry](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/client-inference.md)
    (aún en desarrollo, con versión fijada), facturación en
    [FOCUS 1.5](https://focus.finops.org/docs/specification/v1-5/) y, en
    Kubernetes, OpenCost.

    **Evidencia necesaria:** Incluir reintentos, caché de prompts, capacidad
    ociosa, transferencia de datos y retención de telemetría en el costo por
    tarea correcta. Aplicar presupuestos durante la ejecución; un dashboard no
    detiene el consumo excesivo. Comparar investigación asistida por IA, de solo
    lectura, con un runbook humano, conservando fuentes y midiendo falsos
    positivos. Toda remediación exige revisión y autoridad explícita antes de
    escribir.

    </div>

    <div class="lab-entry" markdown>

    ### Frescura del streaming {#streaming-fabric-streaming-fabric}

    Decidir si datos más frescos justifican operar más servicios de forma
    continua.

    **Punto de partida:** Procesamiento por lotes sobre Parquet/DuckDB. Añadir
    una etapa por vez: Kafka 4.4 hacia Iceberg mediante su
    [conector *exactly-once*](https://iceberg.apache.org/docs/latest/kafka-connect/),
    Flink para estado en tiempo de evento y ClickHouse 26.8 LTS para consultas.
    Añadir Fluss solo si hay que leer datos antes de que lleguen al lake.

    **Evidencia necesaria:** Medir frescura, demora de procesamiento, consultas
    concurrentes y costo. Repetir duplicados y eventos tardíos, reconstruir el
    destino y comparar resultados. Probar cambios de esquema, sobrecarga y caída
    del consumidor. Revisar las versiones: Flink 2.4 ya existe, pero Iceberg
    1.12 [publica runtimes hasta 2.3](https://iceberg.apache.org/multi-engine-support/).
    El [radar](explorations.md#release-watch) enlaza versiones y fuentes. La
    compatibilidad entre motores y catálogos se estudia en Interoperabilidad de
    tablas abiertas.

    **Complemento público:** [Failure Lab](tools.md#failure-lab) simula la
    sobrecarga, los reintentos y los mensajes fallidos que este estudio medirá
    en servicios reales.

    </div>

    <div class="lab-entry" markdown>

    ### Usabilidad de herramientas {#experience-lab-experience-lab}

    Ayudar a comprender una herramienta de ingeniería y a interpretar su
    resultado.

    **Punto de partida:** Ejemplos guiados y controles HTML nativos.
    Usar [Herramientas interactivas](tools.md) para comparar ayudas progresivas, sugerencias de
    comandos y explicaciones de fallos con visitantes técnicos y no técnicos.

    **Evidencia necesaria:** Éxito de tarea, facilidad percibida tras cada una,
    comprensión del resultado, recuperación de errores y recorridos por
    teclado/táctil. Revisar [WCAG 2.2](https://www.w3.org/TR/WCAG22/) AA (la
    [3.0](https://www.w3.org/TR/wcag-3.0/) sigue en borrador), movimiento
    reducido, zoom y ayudas técnicas junto con las
    [premisas UX/UI](open-source.md#ux-ui).
    [Las herramientas solas no determinan la accesibilidad](https://www.w3.org/WAI/test-evaluate/tools/selecting/),
    así que hay que incluir a personas con discapacidad. Estas sesiones de
    usuarios no se han realizado. Añadir complejidad visual exige evidencia de
    que ayuda a completar la tarea prevista.

    </div>

## Fundamentos de ingeniería

| Principio | Compromiso operativo |
| :--- | :--- |
| Open source primero | Registrar licencias, términos de modelos y ruta de salida; los servicios gestionados siguen siendo una opción explícita. |
| Local primero | Reproducir el comportamiento localmente; no inferir concurrencia o resiliencia de producción desde un portátil. |
| Portabilidad por contrato | Probar esquemas, autenticación, semántica SQL y fallos en destinos concretos. |
| Evaluar antes de desplegar | Versionar cargas y umbrales de aceptación antes de comparar candidatos. |
| Autoridad humana | Aplicar alcance y aprobaciones de herramientas en código, fuera del juicio del modelo. |
| Costo de ejecución | Incluir reintentos, hardware ocioso, operación y tareas fallidas en el denominador. |

El [Radar tecnológico](explorations.md) recoge qué versiones probar y por
qué. Antes de cada laboratorio, revisa el transporte MCP, el adaptador de
dbt, la rama de DuckDB y las convenciones GenAI de OpenTelemetry que usa.

## Contrato de evidencia

Antes de publicar una afirmación de rendimiento, adjuntar:

1. **Reproducción:** revisión de código, dataset/versión, semilla si aplica,
   hardware, drivers, runtime, pesos, precisión y dependencias fijadas.
2. **Carga:** patrón de llegada, concurrencia, longitudes de entrada/salida,
   estado de caché, calentamiento, repeticiones y fallos sin descartar.
3. **Comparación:** referencia, umbral de calidad, percentiles de latencia,
   throughput útil, confianza o variabilidad y supuestos de costo total.
4. **Operación:** pruebas de autorización, recuperación/rollback, límites
   conocidos y condiciones que invalidarían el resultado.

Ningún porcentaje de ahorro ni objetivo de latencia de esta página se
presenta como un resultado medido. La selección de arquitectura empieza en
[Blueprints de Producción](blueprints.md); la evaluación de candidatos está
en el [Radar tecnológico](explorations.md).
