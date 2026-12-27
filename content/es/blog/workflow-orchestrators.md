---
title: "Orquestadores de workflows"
reviewed: 2026-12-27
description: "Comparativa de Airflow, Dagster, Prefect, Kestra, Flyte, Windmill y Argo Workflows: modelo de ejecución, licencias open source, recuperación y costo operativo."
tags:
  - Pipelines
  - Operación
icon: material/source-branch
---

<!-- markdownlint-disable MD013 -->

# :material-source-branch: Orquestadores de workflows

> Elige según el trabajo que necesitas repetir de forma segura.
> [:material-arrow-down: Ir a la tabla](#comparacion-de-un-vistazo){ .comparison-jump }

Una carga nocturna del warehouse, un producto de datos particionado y un
entrenamiento en contenedores requieren coordinaciones distintas. Elegiría
primero el modelo de ejecución y después compararía programación,
recuperación y la edición que el equipo puede operar.

<figure class="architecture-diagram architecture-overview">
  <ol class="architecture-flow" role="list">
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">01</span>
      <strong class="architecture-stage__title">Definiciones y disparos</strong>
      <p>Los flujos declaran grafos de tareas, activos de datos o pasos durables activados por horarios, eventos previos o llamadas API.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">02</span>
      <strong class="architecture-stage__title">Plano de control y estado</strong>
      <p>Un scheduler y su base de metadatos evalúan dependencias, registran el historial, limitan la concurrencia y encolan ejecuciones.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">03</span>
      <strong class="architecture-stage__title">Workers aislados</strong>
      <p>Procesos, contenedores o pods de Kubernetes toman trabajos de la cola, inyectan secretos acotados y ejecutan cómputo fuera del scheduler.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">04</span>
      <strong class="architecture-stage__title">Reintento y backfill</strong>
      <p>El equipo inspecciona logs y artefactos, reintenta pasos fallidos con idempotencia y recalcula particiones históricas sin duplicar salidas.</p>
    </li>
  </ol>
  <figcaption>Cuatro límites de orquestación. Separar el plano de control de la ejecución en workers y de la recuperación mantiene predecibles los reintentos.</figcaption>
</figure>

## Comparación de un vistazo {#comparacion-de-un-vistazo}

**Fuentes revisadas en diciembre de 2026.**{ .review-date }
Cada nota corresponde al uso de
su fila. Consulta el desglose debajo de la tabla y el [método de evaluación](index.md#como-califico-las-herramientas).

| Proyecto | Calificación | Licencia | Uso recomendado | Límite principal |
| :--- | :--- | :--- | :--- | :--- |
| [Airflow 3.4.1](https://github.com/apache/airflow/tree/3.4.1) | <span class="tool-rating" data-rating="4.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4,5/5</span></span> | Apache-2.0 | Flujos de datos programados con dependencias explícitas entre tareas | Scheduler, base de metadatos e infraestructura de ejecución requieren actualizaciones coordinadas. |
| [Argo Workflows 4.1.8](https://github.com/argoproj/argo-workflows/tree/v4.1.8) | <span class="tool-rating" data-rating="4.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4,5/5</span></span> | Apache-2.0 | Pasos en contenedores sobre una plataforma Kubernetes existente | La elección incluye operar Kubernetes y el almacenamiento de artefactos. |
| [Dagster 1.13.35](https://github.com/dagster-io/dagster/tree/1.13.35) | <span class="tool-rating" data-rating="4"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4/5</span></span> | Apache-2.0 | Activos de datos cuyas dependencias y materializaciones importan | Adoptar el modelo de activos requiere ingeniería, además de cambiar el scheduler. |
| [Prefect 3.9.9](https://github.com/PrefectHQ/prefect/tree/3.9.9) | <span class="tool-rating" data-rating="3.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">3,5/5</span></span> | Apache-2.0 | Workflows Python con su flujo de control habitual | Los despliegues de producción necesitan servidor y plan de ejecución y recuperación. |
| [Kestra 2.1.2](https://github.com/kestra-io/kestra/tree/v2.1.2) | <span class="tool-rating" data-rating="3.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">3,5/5</span></span> | Apache-2.0 | Flujos declarativos que conectan scripts, servicios y eventos | Plugins, metadatos y almacenamiento interno forman parte de la operación. |
| [Flyte 2.0.60](https://github.com/flyteorg/flyte/tree/v2.0.60) | <span class="tool-rating" data-rating="3.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">3,5/5</span></span> | Apache-2.0 | Flujos de datos e IA en Python sobre Kubernetes | El backend autogestionado requiere PostgreSQL, almacenamiento de objetos y un SDK compatible. |
| [Windmill 1.921.2](https://github.com/windmill-labs/windmill/tree/v1.921.2) | <span class="tool-rating" data-rating="3"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">3/5</span></span> | Compilación AGPLv3; excepciones | Scripts, automatización interna e interfaces para operadores | Los binarios Community Edition incluyen código propietario y condiciones adicionales. |

??? info faq-item "Cómo se calculó cada calificación"
    Cinco criterios de 0, 0,5 o 1 punto. Topes: upstream archivado 1, sin
    versión estable en 18 meses 2, sin versión de disponibilidad general 2,5.
    "Edición abierta" puntúa lo que incluye la edición open source sin nivel
    de pago. Puntuado en diciembre de 2026 con el repositorio, las versiones y la
    documentación oficiales; el método está en el
    [índice del Blog](index.md#como-califico-las-herramientas).

    | Proyecto | Mantenimiento | Edición abierta | Madurez | Operación | Interoperabilidad | Calificación |
    | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
    | Airflow | 1 | 1 | 1 | 0,5 | 1 | 4,5 |
    | Argo Workflows | 1 | 1 | 1 | 0,5 | 1 | 4,5 |
    | Dagster | 1 | 0,5 | 1 | 0,5 | 1 | 4 |
    | Temporal | 1 | 1 | 1 | 0,5 | 0,5 | 4 |
    | Prefect | 1 | 0,5 | 1 | 0,5 | 0,5 | 3,5 |
    | Kestra | 1 | 0,5 | 1 | 0,5 | 0,5 | 3,5 |
    | Flyte | 1 | 1 | 0,5 | 0,5 | 0,5 | 3,5 |
    | Windmill | 1 | 0,5 | 0,5 | 0,5 | 0,5 | 3 |

[AGPLv3 es una licencia open source](https://spdx.org/licenses/AGPL-3.0-only.html).
Forma parte de la comparación junto con las licencias permisivas. Una
descarga gratuita no demuestra que la distribución sea open source; más
abajo detallo el caso de Windmill.

## Empieza por la carga

- **Una instalación Airflow existente:** mantendría Airflow entre las
  opciones cuando sus integraciones y el conocimiento operativo ya resuelven
  el problema. Exigiría una mejora concreta en recuperación o esfuerzo de
  desarrollo antes de migrar todos los DAG.
- **Un warehouse organizado alrededor de tablas y modelos:** empezaría con
  Dagster cuando los operadores necesitan entender qué datos existen, sus
  dependencias y qué particiones reconstruir. Compararía Airflow cuando las
  tareas representan mejor la responsabilidad operativa.
- **Una aplicación Python que pasa a ser un pipeline gestionado:** empezaría
  con Prefect. Mantendría la composición habitual de Python y definiría
  despliegues, estado de tareas, persistencia de resultados y cancelación.
- **Varios lenguajes y automatización por eventos:** compararía los flujos
  declarativos de Kestra con el enfoque de scripts de Windmill. Verificaría
  la edición exacta para identidad, auditoría y requisitos de despliegue.
- **Una plataforma basada en Kubernetes:** compararía Argo Workflows cuando
  cada paso encaja naturalmente en un contenedor. Incluiría arranque de pods,
  cuotas, cuentas de servicio y retención de artefactos en la evaluación.

Son preselecciones, no fronteras excluyentes de funcionalidades. Airflow
también admite activos y Dagster también ofrece jobs y ops. La distinción
está en el modelo que haría central en la práctica operativa del equipo.

## Versiones y notas operativas

??? info faq-item "Airflow — responsabilidades del plano de control y las tareas"
    Las [notas de la versión 3.4.1](https://airflow.apache.org/docs/apache-airflow/3.4.1/release_notes.html)
    fechan este parche el 2026-12-11. Si vienes de una instalación anterior,
    revisa la migración de cada versión menor intermedia.

    La [arquitectura de Airflow](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/overview.html)
    separa programación, procesamiento de DAG, servidor API, metadatos y
    ejecución de tareas. El executor cambia dónde corre el trabajo; los
    demás componentes siguen necesitando responsables.

    Ensayaría el fallo de una tarea cuya escritura externa ya se completó.
    Comprobaría el destino, además del estado verde del DAG. Limitaría los
    backfills simultáneos para que reconstruir datos antiguos no bloquee
    las ejecuciones actuales. Fijaría los paquetes de providers junto con
    la versión de Airflow.

??? info faq-item "Dagster — modelar los datos que deben existir"
    Los [activos](https://docs.dagster.io/guides/build/assets) describen
    objetos persistidos y el código que los produce. Así, dependencias y
    materializaciones son unidades relevantes para la plataforma de datos.

    En [Dagster 1.13.35](https://github.com/dagster-io/dagster/releases/tag/1.13.35),
    una solicitud GraphQL de la última materialización de cada partición
    admite por defecto hasta 10 000 particiones entre todos los activos.
    Divide las consultas más grandes en lotes.

    Probaría una reconstrucción parcial tras cambiar la lógica de origen:
    qué particiones se ejecutan, qué salidas se reemplazan y qué controles
    bloquean el trabajo dependiente. Presupuestaría la adopción del modelo.
    Distinguiría las capacidades OSS de las marcadas como Dagster+.

??? info faq-item "Prefect — el flujo Python necesita contratos operativos"
    Los [flows](https://docs.prefect.io/v3/concepts/flows) envuelven funciones
    Python con estado registrado, parámetros, reintentos y capacidades de
    despliegue. Es útil cuando la composición y las bifurcaciones ya están
    expresadas en Python.

    Probaría la desaparición de un worker, la cancelación y un despliegue con
    una versión incorrecta del código. Definiría dónde sobreviven resultados
    y logs al proceso. Una función local exitosa no prueba el servidor ni la
    infraestructura de las ejecuciones programadas en producción.

??? info faq-item "Kestra — incluir plugins y almacenamiento"
    La [referencia de arquitectura](https://kestra.io/docs/architecture)
    distingue backends JDBC y Kafka, componentes de ejecución y
    almacenamiento interno. Hay que ajustarlos a la edición OSS o enterprise
    elegida. La [política de versiones](https://kestra.io/docs/releases) distingue
    la versión 2.1 de la rama 2.0 LTS con soporte. En
    [2.1](https://kestra.io/blogs/release-2-1), los checkpoints de scripts
    están en beta. Mantendría escrituras externas idempotentes al reintentar.

    Versionaría juntos definición del flujo y plugins, y restauraría tanto
    los metadatos como los artefactos referenciados. Ensayaría un evento
    duplicado, un secreto ausente y una actualización de plugin que cambie
    la estructura de salida.

??? info faq-item "Flyte — recuperar una ejecución tras perder un worker"
    El [backend de Flyte 2](https://github.com/flyteorg/flyte/blob/v2.0.60/docs/BACKEND_README.md)
    está disponible como código abierto. La [guía de despliegue](https://www.union.ai/docs/v2/flyte/oss-deployment/)
    cubre Helm en Kubernetes, PostgreSQL y almacenamiento de objetos. La
    nota de madurez refleja la antigüedad de esta generación del runtime.
    El [SDK de Python 2.17.2](https://github.com/flyteorg/flyte-sdk/releases/tag/v2.17.2)
    tiene un calendario de versiones propio. La tabla evalúa el backend.

    Interrumpe un entrenamiento después de escribir un artefacto. Comprueba
    qué tareas se reanudan, qué resultados se reutilizan y si los metadatos
    restaurados apuntan a los objetos correctos. Prueba juntos SDK y backend.

??? info faq-item "Argo Workflows — el clúster forma parte del producto"
    [Argo Workflows](https://argo-workflows.readthedocs.io/en/latest/)
    representa workflows de contenedores como recursos Kubernetes, con pasos
    o dependencias DAG. Es un proyecto separado de Argo CD y su
    reconciliación de despliegues.

    Probaría la expulsión de un pod, una cuota de namespace agotada y un
    bucket de artefactos inaccesible. Mantendría los datasets grandes fuera
    de los metadatos del workflow. Reiniciar el controlador, conservar los
    artefactos y reintentar la aplicación son problemas distintos.

??? info faq-item "Windmill — revisar la licencia del artefacto"
    El [LICENSE revisado](https://github.com/windmill-labs/windmill/blob/v1.921.2/LICENSE)
    establece AGPLv3 para la compilación sin enterprise, con áreas de clientes
    bajo Apache. Las imágenes y binarios Community Edition publicados
    también incorporan código propietario. Los términos distinguen el uso
    interno de la reventa, el servicio gestionado y la integración en otro
    producto. Revisa el artefacto junto con el uso previsto.

    La [introducción del producto](https://www.windmill.dev/docs/intro)
    describe scripts, flujos y aplicaciones. Lo evaluaría para automatización
    con interfaces para operadores, incluyendo aislamiento de workers y
    gestión de secretos en la prueba.

## Dónde encaja Temporal

[Temporal Server 1.33.0](https://github.com/temporalio/temporal/tree/v1.33.0) <span class="tool-rating" data-rating="4"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4/5</span></span>
utiliza la licencia MIT. Su modelo de
[ejecución durable y replay](https://docs.temporal.io/workflow-execution)
aborda procesos de aplicación que deben continuar tras un fallo. Lo
evaluaría para un proceso de pedidos o aprovisionamiento de larga duración,
con temporizadores e interacciones externas. Antes de actualizar a
[1.33.0](https://github.com/temporalio/temporal/releases/tag/v1.33.0),
actualiza el esquema de Visibility de MySQL o PostgreSQL a v1.15, o el
mapeo de Elasticsearch a v15.

Esto cambia la comparación: el código del workflow debe respetar las
restricciones de replay y las actividades necesitan reintentos seguros.
Un proceso de negocio reanudable y un catálogo de activos de datos resuelven
problemas operativos distintos. Define cuál necesitas antes de tratar
Temporal como reemplazo de Airflow.

## Una prueba que pueda cambiar la decisión

Usa un pipeline representativo: ingerir archivos, validar una partición,
cargar una tabla analítica y actualizar un índice de búsqueda. Fija la
versión del código y la instantánea de entrada; registra estos resultados
para cada candidato:

1. **Repetibilidad:** ejecuta dos veces la misma partición y cuenta los
   efectos externos. Define un [contrato de idempotencia](../glossary.md#idempotency)
   para las escrituras.
2. **Recuperación:** termina un worker después de escribir y antes de
   registrar la finalización. Restaura la base de control y localiza la salida
   que sobrevivió.
3. **Aislamiento de backfills:** reconstruye un periodo antiguo mientras
   continúan las ejecuciones actuales. Mide espera en cola y contención por
   recursos por separado.
4. **Cambios seguros:** despliega una nueva versión con ejecuciones antiguas
   en curso; ensaya reversión, rotación de credenciales y cancelación.
5. **Costo operativo:** registra servicios en reposo, almacenamiento,
   arranque de workers, mantenimiento y tiempo para diagnosticar un fallo.

Fija umbrales aceptables antes del ensayo. Un scheduler puede lanzar trabajo
que incumpla todos los objetivos de frescura; define el
[SLO](../glossary.md#slo) sobre la salida utilizable.

## Completa el recorrido de los datos

Combina el orquestador con el
[almacenamiento de objetos](object-storage.md),
[motor OLAP](olap-databases.md) y
[sistema de búsqueda vectorial](vector-databases.md) adecuados.
El [Failure Lab](../projects/tools.md#failure-lab) ilustra reintentos acotados
y backoff localmente; es un modelo educativo, no un benchmark de estos proyectos.

Compara [herramientas de transformación](data-transformation.md) para cambios
de modelos y backfills, y [observabilidad](observability.md) para detectar
fallos y salidas desactualizadas a lo largo del pipeline.
