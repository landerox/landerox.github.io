---
title: "Servidores de inferencia LLM open source"
reviewed: 2026-12-27
description: "Compara vLLM, SGLang, llama.cpp y Ollama detrás de una API compatible con OpenAI en tus GPU: memoria, concurrencia, formatos, actualizaciones y seguridad."
tags:
  - IA
  - Operación
icon: material/expansion-card
---

<!-- markdownlint-disable MD013 -->

# :material-expansion-card: Servidores de inferencia LLM open source

> ¿Qué servidor debería ejecutar un modelo de pesos abiertos en tus GPU, detrás de una API compatible con OpenAI?
> [:material-arrow-down: Ir a la tabla](#comparacion-de-un-vistazo){ .comparison-jump }

Que un modelo responda a una persona en su equipo dice poco sobre un
*endpoint* privado y compartido. Cuando un equipo o una aplicación dependen
de él, las peticiones se solapan, los *prompts* crecen y alguien tiene que
actualizar el driver de la GPU. Antes de comparar velocidad, anotaría
cuántas peticiones hay en curso a la vez, cuánto miden los *prompts* y las
respuestas, qué archivos del modelo tienes y quién operará el servidor.

<figure class="architecture-diagram architecture-overview">
  <ol class="architecture-flow" role="list">
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">01</span>
      <strong class="architecture-stage__title">Archivos del modelo</strong>
      <p>Fija la revisión del modelo, el formato de los pesos, la cuantización y la plantilla de chat. Todo resultado posterior depende de ellos.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">02</span>
      <strong class="architecture-stage__title">Memoria de la GPU</strong>
      <p>Los pesos ocupan una parte fija. La caché KV usa parte del resto y limita cuántos tokens puede haber en curso.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">03</span>
      <strong class="architecture-stage__title">Planificación</strong>
      <p>El servidor agrupa las peticiones en lotes. En su límite puede encolarlas, recalcularlas, truncarlas o rechazarlas.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">04</span>
      <strong class="architecture-stage__title">Endpoint</strong>
      <p>Un gateway delante del servidor identifica a quien llama, aplica cuotas y expone solo las rutas necesarias.</p>
    </li>
  </ol>
  <figcaption>Una prueba con una sola petición a la vez ejercita las dos primeras etapas y dice poco de las otras dos.</figcaption>
</figure>

## Comparación de un vistazo {#comparacion-de-un-vistazo}

**Fuentes revisadas en diciembre de 2026.**{ .review-date }
Evalúo un servidor con GPU NVIDIA que ejecuta un modelo de
[pesos abiertos](../glossary.md#open-weights) para otras personas a través de una API compatible con OpenAI. Consulta el
[método de evaluación](index.md#como-califico-las-herramientas).

| Proyecto | Calificación | Licencia | Uso recomendado | Límite principal |
| :--- | :--- | :--- | :--- | :--- |
| [vLLM 0.36.0](https://github.com/vllm-project/vllm/releases/tag/v0.36.0) | <span class="tool-rating" data-rating="4.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4,5/5</span></span> | [Apache-2.0](https://github.com/vllm-project/vllm/blob/v0.36.0/LICENSE) | Un *endpoint* compartido con muchas peticiones en curso | Su clave de API protege solo algunas rutas del puerto del servidor. |
| [SGLang 1.0.1](https://github.com/sgl-project/sglang/releases/tag/v1.0.1) | <span class="tool-rating" data-rating="4.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4,5/5</span></span> | [Apache-2.0](https://github.com/sgl-project/sglang/blob/v1.0.1/LICENSE) | Un segundo motor para el mismo *endpoint* compartido y los mismos archivos | Exige CUDA 13; revisa antes el driver del host. |
| [llama.cpp 1.2.0](https://github.com/ggml-org/llama.cpp/releases/tag/v1.2.0) | <span class="tool-rating" data-rating="4"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4/5</span></span> | [MIT](https://github.com/ggml-org/llama.cpp/blob/v1.2.0/LICENSE) | Modelos GGUF con control directo de slots, contexto y descarga a la RAM | Los modelos en otros formatos hay que convertirlos a GGUF. |
| [Ollama 0.40.26](https://github.com/ollama/ollama/releases/tag/v0.40.26) | <span class="tool-rating" data-rating="3.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">3,5/5</span></span> | [MIT](https://github.com/ollama/ollama/blob/v0.40.26/LICENSE) | Pruebas en un equipo propio y pocos usuarios de confianza que cambian de modelo | La API local no tiene autenticación. |

??? info faq-item "Cómo se calculó cada calificación"
    Cada criterio aporta 0, 0,5 o 1 punto según el
    [método del Blog](index.md#como-califico-las-herramientas).

    | Proyecto | Mantenimiento | Edición abierta | Madurez | Operación | Interoperabilidad | Calificación |
    | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
    | vLLM | 1 | 1 | 0,5 | 1 | 1 | 4,5 |
    | SGLang | 1 | 1 | 0,5 | 1 | 1 | 4,5 |
    | llama.cpp | 1 | 1 | 0,5 | 1 | 0,5 | 4 |
    | Ollama | 1 | 0,5 | 0,5 | 1 | 0,5 | 3,5 |

    - **Mantenimiento.** Los cuatro publicaron una versión estable en
      diciembre de 2026 y superaron los 400 commits en los 90 días
      anteriores.
    - **Edición abierta.** vLLM, SGLang y llama.cpp no tienen un nivel de
      pago que limite las funciones de servicio. Ninguno sustituye a un
      gateway para usuarios y cuotas. Ollama obtiene 0,5 porque su
      [API local no tiene autenticación](https://github.com/ollama/ollama/blob/v0.40.26/docs/api/authentication.mdx),
      mientras que las claves de API y la
      [gestión de equipos](https://github.com/ollama/ollama/blob/v0.40.26/docs/teams.mdx)
      pertenecen al servicio alojado en ollama.com.
    - **Madurez.** Los cuatro superan las 40 000 estrellas en GitHub, pero
      sus versiones públicas empezaron en 2023 o 2024. Son menos de cinco
      años.
    - **Operación.** Cada uno funciona en un servidor sin base de datos ni
      servicio de colas. Lo que hay que proteger es la revisión del modelo,
      la imagen o el binario y la configuración de arranque. Recuperarse
      consiste en reconstruir a partir de esos elementos.
    - **Interoperabilidad.** vLLM y SGLang sirven la API de OpenAI a partir
      de pesos de Hugging Face. llama.cpp necesita GGUF y la referencia de
      su servidor
      [no asegura una compatibilidad estricta con OpenAI](https://github.com/ggml-org/llama.cpp/blob/v1.2.0/tools/server/README.md).
      Ollama admite
      [un subconjunto de la API de OpenAI](https://github.com/ollama/ollama/blob/v0.40.26/docs/api/openai-compatibility.mdx).

    **Versiones anteriores a la 1.0.** La página de gobierno de vLLM declara
    que
    [se ejecuta en producción](https://github.com/vllm-project/vllm/blob/v0.36.0/docs/governance/process.md).
    Ollama no publica una declaración de aptitud para producción en su
    repositorio ni en su documentación. Su versión no está marcada como
    preliminar, así que no se aplica el tope de 2,5. Si tu criterio de
    adopción exige esa declaración, toma 2,5 como su máximo.

## Empieza por la carga

**Lo que uso.** Opero vLLM en un servidor de preproducción con cuatro GPU
H100, así que lo conozco mejor que los otros tres. Las calificaciones salen de
las fuentes citadas, no de ese servidor.

- **Un *endpoint* compartido con muchas peticiones a la vez.** Empieza con
  vLLM y somete SGLang a la misma prueba. Elige con tus resultados: soporte
  del modelo, calidad de las respuestas, latencia con la concurrencia
  objetivo y comportamiento en saturación.
- **Una prueba en un equipo propio o pocos usuarios de confianza.** Empieza
  con Ollama. Descarga, carga y libera los modelos por ti.
- **Archivos [GGUF](../glossary.md#gguf), o un modelo que no cabe en la memoria de la GPU.** Usa
  llama.cpp directamente. Puede dejar parte del modelo en la memoria del
  sistema, y tú defines los slots y el contexto.

**Ollama y llama.cpp no son dos motores independientes.** Desde el
[pull request #16031](https://github.com/ollama/ollama/pull/16031),
integrado el 2026-05-29, Ollama ejecuta los modelos GGUF con el
`llama-server` de llama.cpp. Ollama 0.40.26 fija la
[compilación b13665](https://github.com/ollama/ollama/blob/v0.40.26/LLAMA_CPP_VERSION).
Compáralos por empaquetado, gestión de modelos y manejo de peticiones. Si
el mismo archivo GGUF rinde distinto, revisa primero la compilación y los
parámetros de arranque.

## Memoria de la GPU: pesos y caché KV

Los pesos tienen un tamaño fijo. La [caché KV](../glossary.md#kv-cache)
crece con cada token de cada petición en curso. Las activaciones y otros
búferes también necesitan espacio.

Toma como ejemplo ilustrativo un modelo denso de 32 000 millones de
parámetros a 16 bits. Solo los pesos ocupan unos **60 GiB**. Con 32 capas,
8 cabezas de clave/valor de 128 dimensiones y una caché de 16 bits, cada
token añade 128 KiB:

| Peticiones en curso × tokens de cada una | Caché KV |
| :--- | ---: |
| 4 × 8192 | 4 GiB |
| 32 × 8192 | 32 GiB |
| 32 × 32 768 | 128 GiB |

Es aritmética, no una recomendación de dimensionamiento. La mezcla de
expertos, la [atención híbrida](../glossary.md#hybrid-attention), una caché
cuantizada y los [prefijos compartidos](../glossary.md#prompt-caching) cambian
las cifras. La pregunta útil
es qué hace cada servidor en su límite.

| Servidor | Qué ocurre en el límite | Límite de la cola |
| :--- | :--- | :--- |
| vLLM | [Interrumpe peticiones y las recalcula](https://github.com/vllm-project/vllm/blob/v0.36.0/docs/configuration/optimization.md) cuando vuelve a haber caché. | [Ninguno por defecto](https://github.com/vllm-project/vllm/blob/v0.36.0/vllm/config/scheduler.py#L124-L135). Con `--max-num-queued-reqs` responde HTTP 503. |
| SGLang | [Retira peticiones en ejecución](https://github.com/sgl-project/sglang/blob/v1.0.1/docs/docs/advanced_features/hyperparameter_tuning.mdx) cuando se llena la reserva de caché. | [`--max-queued-requests`](https://github.com/sgl-project/sglang/blob/v1.0.1/docs/docs/advanced_features/server_arguments.mdx) no tiene valor por defecto. |
| llama.cpp | Aplaza las peticiones sin slot libre. Si se llena una caché compartida, vacía slots inactivos y reduce el lote. Si no basta, [fallan todas las peticiones en curso](https://github.com/ggml-org/llama.cpp/blob/v1.2.0/tools/server/server-context.cpp#L4705-L4745). | La referencia del servidor no incluye una opción para limitar la cola. |
| Ollama | Encola peticiones mientras está ocupado. Por defecto, si un chat excede el contexto, [descarta los mensajes más antiguos](https://github.com/ollama/ollama/blob/v0.40.26/server/prompt.go#L32-L34) y conserva los mensajes de sistema y el último. | [512 y después HTTP 503](https://github.com/ollama/ollama/blob/v0.40.26/docs/faq.mdx). |

La última fila merece una prueba. Un chat truncado igual recibe una
respuesta. Las instrucciones de sistema se conservan, pero la respuesta puede
pasar por alto un documento o una petición de un turno anterior.

## Concurrencia y lotes

Los cuatro pueden procesar varias peticiones en un mismo lote. Sus valores
por defecto difieren:

- **vLLM** aplica
  [*continuous batching*](../glossary.md#continuous-batching):
  [entran peticiones nuevas](https://github.com/vllm-project/vllm/blob/v0.36.0/README.md) mientras otras siguen generando.
- **SGLang** admite peticiones en espera mientras el lote avanza. Su
  [guía de ajuste](https://github.com/sgl-project/sglang/blob/v1.0.1/docs/docs/advanced_features/hyperparameter_tuning.mdx)
  usa las peticiones encoladas y el uso de la caché para decidir cuán
  cautelosa debe ser la admisión.
- **llama.cpp** usa
  [cuatro slots y una caché compartida](https://github.com/ggml-org/llama.cpp/blob/v1.2.0/tools/server/server.cpp#L153-L157)
  si dejas `-np` en automático. Si fijas `-np` sin `--kv-unified`, el
  contexto se
  [reparte entre los slots](https://github.com/ggml-org/llama.cpp/blob/v1.2.0/src/llama-context.cpp#L443-L447):
  con `-c 32768 -np 8` quedan 4096 tokens por petición.
- **Ollama** procesa
  [una petición por modelo a la vez](https://github.com/ollama/ollama/blob/v0.40.26/docs/faq.mdx)
  en GPU que no sean de Apple, salvo que subas `OLLAMA_NUM_PARALLEL`. La
  reserva de contexto se multiplica por ese número. Con 48 GiB o más de
  memoria de GPU, el
  [contexto por defecto](https://github.com/ollama/ollama/blob/v0.40.26/docs/context-length.mdx)
  es de 256k tokens, así que ajusta los dos valores a la vez.

## Formato del modelo y cuantización

| Servidor | Qué cargas |
| :--- | :--- |
| vLLM | Safetensors de Hugging Face. El soporte de GGUF está en un [plugin](https://github.com/vllm-project/vllm/blob/v0.36.0/docs/features/quantization/gguf.md) que el proyecto califica de muy experimental. |
| SGLang | Safetensors por defecto. También tiene un [formato de carga GGUF](https://github.com/sgl-project/sglang/blob/v1.0.1/docs/docs/advanced_features/server_arguments.mdx). |
| llama.cpp | [Solo GGUF](https://github.com/ggml-org/llama.cpp/blob/v1.2.0/docs/models.md), con scripts para convertir otros formatos. |
| Ollama | GGUF sobre `llama-server`. Los modelos safetensors usan un [motor MLX aparte](https://github.com/ollama/ollama/pull/16031), así que trátalos como otra prueba. |

La [cuantización](../glossary.md#quantization) cambia el modelo que
despliegas. Un archivo GGUF de 4 bits y un *checkpoint* safetensors de
4 bits son artefactos distintos, con errores distintos. Si un servidor usa
pesos de 16 bits y otro de 4, el resultado mide la cuantización tanto como
el servidor. Compara las respuestas con tus propios *prompts* antes de
comparar tokens por segundo.

## Varias GPU en un servidor

El [paralelismo de tensores](../glossary.md#tensor-parallelism) reparte cada capa entre las GPU. Cada una queda
con más espacio para caché, y todas tienen que sincronizarse en cada paso.
Si el modelo ya cabe en una GPU, la alternativa son réplicas independientes.

- **vLLM** usa
  [`--tensor-parallel-size`](https://github.com/vllm-project/vllm/blob/v0.36.0/docs/serving/parallelism_scaling.md).
- **SGLang** usa `--tp`, `--dp` o ambos. Su documentación indica que el
  paralelismo de datos logra
  [más rendimiento cuando hay memoria suficiente](https://github.com/sgl-project/sglang/blob/v1.0.1/docs/docs/advanced_features/server_arguments.mdx).
- **llama.cpp** reparte por capas por defecto. Su reparto de tensores es
  [experimental](https://github.com/ggml-org/llama.cpp/blob/v1.2.0/docs/multi-gpu.md).
- **Ollama** deja el modelo en
  [una sola GPU cuando cabe](https://github.com/ollama/ollama/blob/v0.40.26/docs/faq.mdx)
  y lo reparte entre todas cuando no.

Con cuatro GPU y un modelo que cabe en dos, compararía una instancia con
paralelismo de tensores en las cuatro contra dos réplicas de dos GPU.

## Drivers y CUDA al actualizar

Una versión nueva del servidor puede exigir un driver nuevo en el host. Los
contenedores incluyen las bibliotecas CUDA, pero usan el driver del host.

- **vLLM** publicó sus últimos binarios para CUDA 12.9 con la 0.32.0. Las
  versiones posteriores
  [necesitan un driver compatible con CUDA 13](https://github.com/vllm-project/vllm/blob/v0.36.0/docs/getting_started/installation/gpu.cuda.inc.md).
  Sus imágenes tienen un modo de compatibilidad para algunas GPU de centro
  de datos con drivers anteriores.
- **SGLang** 1.0.1
  [exige CUDA 13](https://github.com/sgl-project/sglang/blob/v1.0.1/docs/docs/get-started/install.mdx).
  La 0.5.19 fue la última con CUDA 12.
- **llama.cpp** ofrece imágenes de servidor para CUDA 12 y CUDA 13. El
  proyecto advierte que sus
  [imágenes con GPU se compilan, pero la CI no las prueba más allá](https://github.com/ggml-org/llama.cpp/blob/v1.2.0/docs/docker.md).
- **Ollama** pide el
  [driver NVIDIA 550 o posterior](https://github.com/ollama/ollama/blob/v0.40.26/docs/gpu.mdx),
  y el 570 para algunas GPU antiguas.

Registra como una sola versión el *digest* de la imagen, el driver del host,
la revisión del modelo y los parámetros de arranque. Conserva el conjunto
anterior y ensaya cómo volver a él en una GPU o un host de reserva.

## Protege el endpoint

| Servidor | Escucha por defecto en | Clave integrada |
| :--- | :--- | :--- |
| vLLM | [Todas las interfaces](https://github.com/vllm-project/vllm/blob/v0.36.0/vllm/entrypoints/launchers/launcher.py#L428) | `--api-key`, para [algunos prefijos de ruta](https://github.com/vllm-project/vllm/blob/v0.36.0/docs/usage/security.md) |
| SGLang | [`127.0.0.1`](https://github.com/sgl-project/sglang/blob/v1.0.1/docs/docs/advanced_features/server_arguments.mdx) | `--api-key`; [las rutas de salud y métricas quedan abiertas](https://github.com/sgl-project/sglang/blob/v1.0.1/python/sglang/srt/utils/auth.py) |
| llama.cpp | [`127.0.0.1`](https://github.com/ggml-org/llama.cpp/blob/v1.2.0/common/common.h#L680) | `--api-key`, [una o varias claves](https://github.com/ggml-org/llama.cpp/blob/v1.2.0/tools/server/README.md) |
| Ollama | [`127.0.0.1`](https://github.com/ollama/ollama/blob/v0.40.26/docs/faq.mdx) | Ninguna para la API local |

Una clave de API no es control de acceso multiinquilino. Una clave
compartida no dice quién envió una petición, no limita su consumo ni deja un
registro de auditoría. Pondría delante un gateway que haga eso, expondría
solo las rutas que necesitan los clientes y bloquearía el acceso directo al
puerto del servidor.

- Con `--api-key`, vLLM sigue sirviendo inferencia en `/invocations` sin
  clave. Su
  [guía de seguridad](https://github.com/vllm-project/vllm/blob/v0.36.0/docs/usage/security.md)
  también advierte que `torch.distributed` puede escuchar en todas las
  interfaces, incluso en un solo host. Usa además un firewall.
- La
  [política de seguridad de llama.cpp](https://github.com/ggml-org/llama.cpp/blob/v1.2.0/SECURITY.md)
  pide no usar las funciones de `llama-server` cuando el modelo tenga que
  estar expuesto a una red no confiable.
- La API de Ollama también permite
  [descargar y borrar modelos](https://github.com/ollama/ollama/blob/v0.40.26/server/routes.go#L2460-L2465).
  Un servidor con la sesión iniciada puede enviar las peticiones de modelos
  `:cloud` fuera de tus GPU. En un *endpoint* privado,
  [desactiva las funciones cloud](https://github.com/ollama/ollama/blob/v0.40.26/docs/faq.mdx)
  con `OLLAMA_NO_CLOUD=1`.

## La interfaz de chat es otra capa

Un servidor de inferencia da una API a las aplicaciones. Las personas
necesitan una interfaz con cuentas e historial: es otra decisión, con datos
propios que proteger y respaldar. El servidor de llama.cpp trae además una
[app de chat integrada](https://github.com/ggml-org/llama.cpp/blob/v1.2.0/tools/server/README.md),
activada por defecto. Las dos siguientes no sirven modelos, así que no se
califican.

- **[Open WebUI](https://github.com/open-webui/open-webui)**
  [se conecta a API compatibles con OpenAI](https://docs.openwebui.com/getting-started/quick-start/connect-a-provider/starting-with-openai-compatible),
  tiene [cuentas y roles](https://docs.openwebui.com/features/authentication-access/) y guarda
  [usuarios y chats](https://docs.openwebui.com/tutorials/maintenance/backups/). Su
  [licencia propia](https://github.com/open-webui/open-webui/blob/v0.14.3/LICENSE)
  no está aprobada por la OSI: quitar o alterar la marca "Open WebUI" requiere
  permiso escrito o una licencia empresarial, salvo que haya como máximo
  50 usuarios finales en 30 días móviles.
- **[LibreChat](https://github.com/LibreChat-AI/LibreChat)** tiene
  [licencia MIT](https://github.com/LibreChat-AI/LibreChat/blob/main/LICENSE).
  Admite
  [endpoints compatibles con OpenAI](https://www.librechat.ai/docs/quick_start/custom_endpoints),
  exige [iniciar sesión](https://www.librechat.ai/docs/features/authentication) y guarda
  [usuarios y conversaciones en MongoDB](https://www.librechat.ai/docs/local/docker).

## Qué medir

Mide desde el cliente para juzgar a los cuatro de la misma forma:

- **[Tiempo hasta el primer token](../glossary.md#ttft).** Cuánto espera quien llama antes de ver
  algo, incluido el tiempo en cola.
- **Latencia entre tokens.** El intervalo entre tokens una vez empieza la
  respuesta.
- **Rendimiento con concurrencia fija.** Tokens de salida por segundo con un
  número constante de peticiones.
- **Comportamiento en saturación.** Tiempo en cola, rechazos,
  interrupciones, errores y entradas truncadas.

Informa la mediana y el [p95 o p99](../glossary.md#tail-latency). En el
servidor, vLLM exporta
[histogramas de latencia](https://github.com/vllm-project/vllm/blob/v0.36.0/docs/design/metrics.md)
y SGLang lo hace con
[`--enable-metrics`](https://github.com/sgl-project/sglang/blob/v1.0.1/docs/docs/advanced_features/observability.mdx).
El
[`--metrics`](https://github.com/ggml-org/llama.cpp/blob/v1.2.0/tools/server/README.md)
de llama.cpp informa rendimiento y peticiones aplazadas. Ollama
[no tiene una ruta de Prometheus](https://github.com/ollama/ollama/blob/v0.40.26/server/routes.go);
su API nativa devuelve
[las duraciones de cada respuesta](https://github.com/ollama/ollama/blob/v0.40.26/docs/api/usage.mdx).

## Versiones y notas operativas

??? info faq-item "vLLM — planifica actualizaciones frecuentes"
    El proyecto busca publicar una
    [versión regular cada dos semanas](https://github.com/vllm-project/vllm/blob/v0.36.0/docs/contributing/release_process.md)
    y garantiza la compatibilidad hacia atrás solo durante un número
    limitado de versiones menores. Lee la
    [política de obsolescencia](https://github.com/vllm-project/vllm/blob/v0.36.0/docs/contributing/deprecation_policy.md)
    antes de saltarte varias versiones.

    Los paneles también pueden romperse. Incluiría en la prueba de
    actualización los nombres de las métricas que usan tus alertas, junto
    con las peticiones de API que envían tus clientes.

??? info faq-item "SGLang — prueba la pila que vas a ejecutar"
    La [guía de instalación](https://github.com/sgl-project/sglang/blob/v1.0.1/docs/docs/get-started/install.mdx)
    advierte que la compilación de PyTorch en PyPI usa CUDA 13.2, mientras
    que SGLang se compila y prueba con 13.4. Usa la imagen de contenedor o
    el índice de paquetes probados.

    El primer arranque puede tardar minutos en descargar pesos, compilar
    kernels y capturar grafos CUDA. Mide un reinicio en frío antes de
    comprometer un tiempo de recuperación. Usa en `--admin-api-key` una
    clave distinta de la de tus clientes.

??? info faq-item "llama.cpp — versiones y modo router"
    llama.cpp ahora etiqueta
    [versiones semánticas](https://github.com/ggml-org/llama.cpp/blob/v1.2.0/docs/release.md)
    junto a sus compilaciones continuas `bNNNN`. El número mayor señala
    cambios incompatibles en la API de C. Para los cambios de comportamiento
    del servidor, lee las notas de cada versión.

    Un mismo `llama-server` también puede cargar varios modelos y enrutar
    las peticiones. La política de seguridad no recomienda ese modo router
    en entornos no confiables.

??? info faq-item "Ollama — comprueba qué está cargado"
    Ejecuta `ollama ps` bajo carga. Muestra el
    [contexto reservado y el reparto entre CPU y GPU](https://github.com/ollama/ollama/blob/v0.40.26/docs/context-length.mdx).
    Un modelo que se desborda a la CPU puede cambiar el resultado de una
    prueba.

    Por defecto, un modelo inactivo se
    [descarga de memoria a los cinco minutos](https://github.com/ollama/ollama/blob/v0.40.26/docs/faq.mdx),
    así que la siguiente petición paga el tiempo de carga. Ajusta
    `OLLAMA_KEEP_ALIVE` en un *endpoint* compartido y registra qué modelo y
    qué cuantización ejecuta cada nombre.

## Dónde quedan TensorRT-LLM, TGI y Dynamo

- **TensorRT-LLM** queda fuera de la tabla. El
  [archivo de licencia de la 1.3.0](https://github.com/NVIDIA/TensorRT-LLM/blob/v1.3.0/LICENSE)
  pone varios directorios de kernels bajo la licencia de software
  propietaria de NVIDIA, de modo que la distribución no está por completo
  bajo una licencia aprobada por la OSI.
- **Text Generation Inference** quedó
  [archivado el 2026-03-21](https://github.com/huggingface/text-generation-inference).
  Su README remite a vLLM, SGLang, llama.cpp o MLX. Para migrar, reproduce
  un conjunto grabado de peticiones y compara respuestas, secuencias de
  parada, llamadas a herramientas y códigos de error antes de mover el
  tráfico.
- **NVIDIA Dynamo**
  [coordina motores de inferencia](https://github.com/ai-dynamo/dynamo/blob/v1.8.0/README.md)
  entre GPU y nodos. Es otra capa. Considéralo cuando un solo servidor ya
  no pueda con el modelo o la carga.

## Una prueba que pueda cambiar la decisión

Mantén iguales para todos los candidatos la revisión del modelo, las GPU, el
largo del contexto y los parámetros de muestreo. Escribe los límites de
aceptación antes de la primera ejecución.

1. **Primero las respuestas.** Envía los mismos *prompts* con temperatura
   cero y revisa los resultados de las tareas, las llamadas a herramientas
   y el manejo de la plantilla de chat. La velocidad no sirve si cambian
   las respuestas.
2. **Tus propios *prompts*.** Usa longitudes reales de entrada y salida y
   repite los *system prompts* compartidos con su frecuencia real. Un mismo
   *prompt* repetido muchas veces favorece de más a la caché de prefijos.
3. **Un barrido de concurrencia.** Ejecuta una petición, la carga prevista,
   el doble y después más hasta que aparezcan errores o se alcancen los
   límites de latencia.
   [GuideLLM](https://github.com/vllm-project/guidellm) puede generar esa
   carga contra *endpoints* compatibles con OpenAI.
4. **Los límites.** Envía *prompts* largos que llenen la caché y cancela
   clientes a mitad de la respuesta. Confirma que se libera la memoria y
   que quien llama recibe un error sobre el que pueda actuar.
5. **Reinicio y reversión.** Mide un arranque en frío. Actualiza y después
   vuelve a la imagen, el driver y los parámetros anteriores.

## Completa el recorrido de los datos

Guarda los pesos originales y sus sumas de verificación en
[almacenamiento de objetos](object-storage.md) u otro repositorio que
controles. Cuando el *endpoint* responda a partir de tus documentos, las
[bases vectoriales](vector-databases.md) cubren la recuperación. Usa la
[observabilidad](observability.md) para seguir una petición desde el gateway
hasta el servidor y no confundir el tiempo en cola con la velocidad del
modelo.
