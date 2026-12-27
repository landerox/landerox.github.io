---
title: "Herramientas de observabilidad y sus funciones"
reviewed: 2026-12-25
description: "Compara observabilidad open source por función: Prometheus, Grafana, Mimir, VictoriaMetrics, Thanos, Loki, OpenSearch, Tempo, Jaeger, Pyroscope y colectores."
tags:
  - Operación
icon: material/pulse
---

<!-- markdownlint-disable MD013 -->

# :material-pulse: Herramientas de observabilidad y sus funciones

> Elige las señales necesarias para investigar un fallo real.
> [:material-arrow-down: Ir a la tabla](#de-un-vistazo){ .comparison-jump }

Grafana y Prometheus pertenecen a la misma categoría de observabilidad,
pero resuelven partes distintas del problema. Prometheus recopila y almacena
métricas y evalúa reglas. Grafana consulta fuentes de datos y ofrece paneles,
exploración y alertas. Suelen trabajar juntos; una nota única que enfrente
a uno con el otro ocultaría esa relación.

<figure class="architecture-diagram architecture-overview">
  <ol class="architecture-flow" role="list">
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">01</span>
      <strong class="architecture-stage__title">Instrumentación y colectores</strong>
      <p>Los SDK, OpenTelemetry Collector y Alloy reciben, filtran, agrupan y enrutan métricas, logs, trazas y perfiles antes del almacenamiento.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">02</span>
      <strong class="architecture-stage__title">Almacenes por señal</strong>
      <p>Prometheus, Thanos, Mimir, VictoriaMetrics, Loki, OpenSearch, Tempo, Jaeger y Pyroscope almacenan e indexan cada señal según su patrón de consulta.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">03</span>
      <strong class="architecture-stage__title">Consulta y correlación</strong>
      <p>Grafana y SigNoz consultan múltiples fuentes para pasar de una métrica de síntoma a los logs, trazas y perfiles desde una misma vista.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">04</span>
      <strong class="architecture-stage__title">Alertas y respuesta</strong>
      <p>Los evaluadores de reglas y Alertmanager agrupan, deduplican, silencian y envían notificaciones accionables al equipo responsable.</p>
    </li>
  </ol>
  <figcaption>Cadena de observabilidad por función. Compara herramientas dentro de la misma etapa en lugar de mezclar colectores, almacenes e interfaces.</figcaption>
</figure>

## De un vistazo

**Fuentes revisadas en diciembre de 2026.**{ .review-date }
Cada nota corresponde al uso de
su fila. Consulta el desglose debajo de la tabla y el [método de evaluación](index.md#como-califico-las-herramientas).

| Proyecto | Calificación | Licencia | Uso recomendado | Límite principal |
| :--- | :--- | :--- | :--- | :--- |
| [Prometheus 3.17.0](https://github.com/prometheus/prometheus/tree/v3.17.0) | <span class="tool-rating" data-rating="5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">5/5</span></span> | Apache-2.0 | Recopilación de métricas y consultas locales | Cobertura de recolección, series activas, retención local y reglas de alerta. |
| [OpenTelemetry Collector 0.167.0](https://github.com/open-telemetry/opentelemetry-collector/tree/v0.167.0) | <span class="tool-rating" data-rating="5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">5/5</span></span> | Apache-2.0 | Pipelines de telemetría portables | Comprueba que la distribución incluya los receptores, procesadores y exportadores necesarios. |
| [Alloy 1.23.0](https://github.com/grafana/alloy/tree/v1.23.0) | <span class="tool-rating" data-rating="4.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4,5/5</span></span> | Apache-2.0 | Recopilar y enviar señales con las integraciones de Grafana | Verifica la configuración y el ciclo de vida de los componentes por fuente. |
| [Grafana 13.4.1](https://github.com/grafana/grafana/tree/v13.4.1) | <span class="tool-rating" data-rating="4.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4,5/5</span></span> | AGPLv3 | Paneles y exploración | Permisos sobre fuentes, plugins y edición OSS o comercial seleccionada. |
| [Thanos 0.42.5](https://github.com/thanos-io/thanos/tree/v0.42.5) | <span class="tool-rating" data-rating="4.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4,5/5</span></span> | Apache-2.0 | Consultas globales y retención de Prometheus | Topología existente de Prometheus, deduplicación y componentes de consulta y almacenamiento. |
| [Loki 3.7.11](https://github.com/grafana/loki/tree/v3.7.11) | <span class="tool-rating" data-rating="4.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4,5/5</span></span> | AGPLv3 | Buscar logs por etiquetas | Evita los campos de alta cardinalidad en las etiquetas de los streams. |
| [OpenSearch 3.10.1](https://github.com/opensearch-project/OpenSearch/tree/3.10.1) | <span class="tool-rating" data-rating="4.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4,5/5</span></span> | Apache-2.0 | Indexar y consultar campos de logs | Dimensiona los mappings, los shards y el espacio de los índices retenidos. |
| [Alertmanager 0.35.1](https://github.com/prometheus/alertmanager/tree/v0.35.1) | <span class="tool-rating" data-rating="4.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4,5/5</span></span> | Apache-2.0 | Envío de notificaciones | Agrupación, deduplicación, silencios y entrega al equipo responsable. |
| [Jaeger 2.23.0](https://github.com/jaegertracing/jaeger/tree/v2.23.0) | <span class="tool-rating" data-rating="4.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4,5/5</span></span> | Apache-2.0 | Seguir solicitudes entre servicios | Elige un backend persistente para las trazas y prueba la política de muestreo. |
| [Tempo 3.1.2](https://github.com/grafana/tempo/tree/v3.1.2) | <span class="tool-rating" data-rating="4"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4/5</span></span> | AGPLv3 | Conservar trazas distribuidas en almacenamiento de objetos | Dimensiona por separado la ingesta y las consultas. Verifica retención y costo de búsqueda. |
| [Mimir 3.2.7](https://github.com/grafana/mimir/tree/mimir-3.2.7) | <span class="tool-rating" data-rating="4"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4/5</span></span> | AGPLv3 | Métricas a largo plazo | Métricas multiinquilino, almacenamiento de objetos y operación distribuida. |
| [VictoriaMetrics 1.159.0](https://github.com/VictoriaMetrics/VictoriaMetrics/tree/v1.159.0) | <span class="tool-rating" data-rating="4"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4/5</span></span> | Apache-2.0 en el núcleo | Backend alternativo de métricas | Despliegue de un nodo o clúster, compatibilidad de consultas y límites enterprise. |
| [Pyroscope 2.5.1](https://github.com/grafana/pyroscope/tree/v2.5.1) | <span class="tool-rating" data-rating="4"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4/5</span></span> | AGPLv3 en el servidor | Perfilado continuo | Lenguajes compatibles, sobrecarga de recolección e investigación del consumo de CPU o memoria. |
| [SigNoz 0.157.2](https://github.com/SigNoz/signoz/tree/v0.157.2) | <span class="tool-rating" data-rating="4"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4/5</span></span> | MIT en el núcleo; excepciones enterprise | Aplicación integrada de observabilidad | Investigación desde una interfaz común, operación del backend y controles de la edición exacta. |

??? info faq-item "Cómo se calculó cada calificación"
    Cinco criterios de 0, 0,5 o 1 punto. Topes: upstream archivado 1, sin
    versión estable en 18 meses 2, sin versión de disponibilidad general 2,5.
    "Edición abierta" puntúa lo que incluye la edición open source sin nivel
    de pago. Puntuado en diciembre de 2026 con el repositorio, las versiones y la
    documentación oficiales; el método está en el
    [índice del Blog](index.md#como-califico-las-herramientas).

    | Proyecto | Mantenimiento | Edición abierta | Madurez | Operación | Interoperabilidad | Calificación |
    | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
    | Prometheus | 1 | 1 | 1 | 1 | 1 | 5 |
    | OpenTelemetry Collector | 1 | 1 | 1 | 1 | 1 | 5 |
    | Grafana | 1 | 0,5 | 1 | 1 | 1 | 4,5 |
    | Thanos | 1 | 1 | 1 | 0,5 | 1 | 4,5 |
    | Loki | 1 | 1 | 1 | 0,5 | 1 | 4,5 |
    | OpenSearch | 1 | 1 | 1 | 0,5 | 1 | 4,5 |
    | Jaeger | 1 | 1 | 1 | 0,5 | 1 | 4,5 |
    | Alloy | 1 | 1 | 0,5 | 1 | 1 | 4,5 |
    | Alertmanager | 1 | 1 | 1 | 1 | 0,5 | 4,5 |
    | Mimir | 1 | 1 | 0,5 | 0,5 | 1 | 4 |
    | VictoriaMetrics | 1 | 0,5 | 1 | 1 | 0,5 | 4 |
    | Tempo | 1 | 1 | 0,5 | 0,5 | 1 | 4 |
    | Pyroscope | 1 | 1 | 1 | 0,5 | 0,5 | 4 |
    | SigNoz | 1 | 0,5 | 1 | 0,5 | 1 | 4 |

AGPL es una licencia open source. Las distribuciones comerciales de Grafana,
los directorios enterprise y los plugins pueden tener otros términos; el
nombre de un proveedor no determina la licencia de todos sus componentes.
El [resumen de licencias de Grafana](https://grafana.com/licensing/) y cada
repositorio revisado establecen esos límites.

## Empieza por el incidente

- **Un servicio pequeño necesita métricas útiles:** comienza con Prometheus,
  Grafana y una ruta explícita de entrega de alertas. Añade infraestructura
  de retención cuando la historia, disponibilidad o escala real lo requieran.
- **Varias instalaciones de Prometheus necesitan historia compartida:**
  compara Thanos, Mimir y VictoriaMetrics con la topología actual y consultas
  representativas. Incluye datos ausentes, deduplicación y límites entre inquilinos.
- **La investigación empieza por etiquetas de servicio y rangos de tiempo:**
  preselecciona Loki para logs. Incluye OpenSearch cuando la búsqueda indexada
  en contenido y campos sea central para el trabajo.
- **Una petición atraviesa varios servicios:** compara Tempo y Jaeger con
  peticiones instrumentadas y una política de muestreo. El almacenamiento
  no puede reconstruir spans que nunca se recopilaron.
- **La demora está dentro de un proceso:** evalúa Pyroscope para perfilado
  y conecta la evidencia con métricas y trazas. El perfilado y las trazas
  distribuidas responden preguntas distintas.
- **El equipo busca una aplicación para investigar:** prueba SigNoz junto
  a una composición de herramientas de Grafana. Compara el despliegue y los
  permisos completos, incluidos el backend y cualquier dependencia comercial.

## Versiones y notas de operación

??? info faq-item "Métricas — Prometheus, Mimir, VictoriaMetrics y Thanos"
    El [resumen de Prometheus](https://prometheus.io/docs/introduction/overview/)
    distingue servidor, exportadores y Alertmanager. Su base local de series
    temporales y sus reglas son útiles sin un servicio distribuido de métricas.
    Son datos de monitorización, no un registro completo para facturar por petición.

    [Mimir](https://grafana.com/docs/mimir/latest/introduction/) añade
    almacenamiento y consulta de métricas a largo plazo con varios inquilinos.
    [VictoriaMetrics](https://docs.victoriametrics.com/victoriametrics/)
    ofrece opciones de un nodo y clúster; verifica consultas y replicación
    en el despliegue elegido.
    [Thanos](https://thanos.io/tip/thanos/getting-started.md/)
    puede ampliar instalaciones existentes de Prometheus con consultas globales
    y almacenamiento histórico. Incluye sus componentes en las pruebas de recuperación.

??? info faq-item "Logs — Loki y OpenSearch"
    [Loki](https://github.com/grafana/loki/tree/v3.7.11) organiza flujos de logs
    mediante etiquetas; [OpenSearch](https://github.com/opensearch-project/OpenSearch/tree/3.10.1)
    aporta un motor de búsqueda y analítica con campos indexados.

    Repite investigaciones reales: servicio e identificador de traza conocidos,
    texto de error desconocido y una ventana larga. Mide ingesta, almacenamiento
    de índices o bloques, latencia de consulta y eliminación por retención.
    Evita conjuntos ilimitados de etiquetas con identificadores de usuario o
    petición; elige deliberadamente los campos que indexas.

??? info faq-item "Trazas y perfiles — Tempo, Jaeger y Pyroscope"
    [Tempo](https://github.com/grafana/tempo/tree/v3.1.2) y
    [Jaeger](https://github.com/jaegertracing/jaeger/tree/v2.23.0)
    permiten trabajar con trazas distribuidas. El
    [límite de licencia de Pyroscope](https://github.com/grafana/pyroscope/blob/v2.5.1/LICENSE)
    distingue su servidor AGPL de integraciones cliente con sus propios términos.

    Sigue una petición lenta a través de reintentos y trabajo asíncrono.
    Confirma la propagación de contexto y qué spans descarta el muestreo.
    Para perfiles, mide la sobrecarga en el entorno de ejecución real y
    comprueba que el periodo capturado incluye el problema investigado.

??? info faq-item "Colectores — OpenTelemetry Collector y Grafana Alloy"
    [OpenTelemetry Collector](https://opentelemetry.io/docs/collector/)
    recibe, procesa y exporta telemetría. No es el backend de consulta
    persistente. La disponibilidad y estabilidad de componentes dependen
    de la distribución y la señal elegidas.

    [Alloy](https://grafana.com/docs/alloy/latest/introduction/) es una
    distribución de OpenTelemetry Collector con pipelines de Prometheus e
    integraciones para logs, trazas y perfiles. Elige por los componentes
    necesarios y la configuración que el equipo pueda operar. Prueba buffers,
    reintentos, sobrecarga y eliminación de atributos sensibles antes del envío.

    Antes de desplegar [Alloy 1.23.0](https://github.com/grafana/alloy/releases/tag/v1.23.0),
    quita `keep_alives_enabled = false` del receptor HTTP de OTLP. La
    validación de la configuración ahora rechaza ese ajuste.

??? info faq-item "Paneles y alertas — asigna responsables explícitos"
    [Grafana](https://github.com/grafana/grafana/tree/v13.4.1) es la interfaz
    compartida de consulta y visualización en el
    [stack de plataforma](../stack.md) del sitio. Un panel no sustituye el
    almacenamiento de métricas, logs, trazas o perfiles que consulta.

    Prometheus evalúa sus reglas; Alertmanager distribuye notificaciones.
    Las alertas de Grafana también pueden evaluar reglas sobre fuentes
    compatibles. Define qué sistema controla cada regla, silencio y contacto.
    Simula una caída del backend y verifica la entrega sin depender de que
    el panel esté disponible.

??? info faq-item "Plataformas integradas — compara el despliegue completo"
    [SigNoz](https://github.com/SigNoz/signoz/tree/v0.157.2) reúne la
    investigación de telemetría en una aplicación. Su
    [licencia](https://github.com/SigNoz/signoz/blob/v0.157.2/LICENSE)
    usa MIT en el núcleo con excepciones enterprise. Verifica permisos,
    identidades y retención en la edición que realmente evalúas.

    Antes de pasar a 0.157.2, revisa la [ruta de actualización](https://signoz.io/docs/operate/upgrade/).
    Si tu instalación en Kubernetes pasa por 0.152.0, sigue la
    [migración al chart de Helm 1.0](https://signoz.io/docs/operate/migration/upgrade-0-152/).
    Revisa las llamadas a la API retirada de Saved Views v1. Reserva espacio
    en disco y capacidad del colector para la [transición a logs en JSON](https://signoz.io/changelog/).

    [OpenObserve](olap-databases.md) es otra opción orientada a observabilidad,
    cubierta allí junto al almacenamiento analítico. Compara recolección,
    almacenamiento e interacción de usuario en conjunto; ver menos servicios
    no demuestra por sí solo un menor costo operativo.

## Candidatos a seguir

Estos proyectos pueden cambiar la decisión, pero aún no tienen calificación:
cada uno necesita la misma revisión de edición abierta y operación que la
tabla de arriba.

- [ClickStack](https://clickhouse.com/docs/clickstack/overview) integra
  ClickHouse, la interfaz [HyperDX 2.49.0](https://github.com/ClickHouse/ClickStack/releases/tag/%40hyperdx%2Fapp%402.49.0)
  y un colector OpenTelemetry. Si vas a grabar sesiones, incluye esa carga
  en la revisión de almacenamiento y privacidad.
- [Coroot 1.30.4](https://github.com/coroot/coroot/tree/v1.30.4) usa eBPF
  para observar servicios. Verifica el soporte del kernel y los permisos
  de tus nodos. Compara las ediciones abierta y empresarial.
- [GreptimeDB 1.3.3](https://github.com/GreptimeTeam/greptimedb/tree/v1.3.3)
  guarda métricas, logs y trazas en un motor columnar. Verifica qué incluye
  el núcleo con licencia Apache antes de dimensionar un despliegue compartido.
- [VictoriaStack](https://docs.victoriametrics.com/victoriastack/) combina
  VictoriaMetrics, VictoriaLogs y VictoriaTraces. Investiga un mismo incidente
  en los tres almacenes. La calificación de arriba solo cubre las métricas.

## Una prueba que puede cambiar la decisión

Usa un servicio con una dependencia, un despliegue fallido y un inquilino ruidoso.

1. **Cobertura:** detecta errores, latencia y telemetría ausente. Un colector
   que pierde datos no debe producir un panel engañosamente saludable.
2. **Investigación:** sigue una alerta hasta una traza, logs relevantes y
   un perfil cuando exista. Registra lagunas de evidencia y tiempo de investigación.
3. **Entrega de alertas:** interrumpe un backend y un receptor; comprueba
   reintentos, agrupación, silencios y una señal independiente del fallo.
4. **Recuperación y acceso:** restaura configuración y datos retenidos; prueba
   separación entre inquilinos, atributos depurados y credenciales caducadas.
5. **Costo:** mide series activas, cardinalidad de etiquetas, volumen de logs,
   spans muestreados, sobrecarga de perfiles, retención y esfuerzo con la misma carga.

## Sigue los datos

En los [flujos de eventos](event-streaming.md), un consumidor puede estar al
día y contar dos veces el mismo pedido. Compara su retraso con el número de
pedidos únicos que registra el destino.

El [stack](../stack.md) ya distingue observabilidad de plataforma y de LLM
con Langfuse, Helicone y Arize Phoenix. Evaluación de modelos, contabilidad
de tokens y trazas de prompts añaden otra capa específica de la aplicación;
por sí solas no establecen la salud de la infraestructura.

La [orquestación](workflow-orchestrators.md) y la
[transformación](data-transformation.md) también necesitan controles de
frescura y corrección. [BI](business-intelligence.md) responde preguntas
del negocio, mientras los [presupuestos SLO](https://sre.google/workbook/implementing-slos/) ayudan
a convertir objetivos de servicio en decisiones operativas.
Elige primero las señales que responden esas preguntas.
