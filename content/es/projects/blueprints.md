---
description: "Arquitecturas de referencia cloud, datos e IA, con casos de uso, compromisos operativos y criterios concretos para pasar a producción."
hide:
  - toc
icon: material/hexagon-multiple-outline
---

<!-- markdownlint-disable MD013 -->

# :material-hexagon-multiple-outline: Blueprints de Producción

> La arquitectura parte de una carga, un modelo operativo y una prueba de aceptación.

Parto de bases oficiales de Google Cloud, AWS y Red Hat y adapto las capas
de datos e IA a restricciones reales de seguridad, fiabilidad y costo.
Las referencias son puntos de partida upstream, no implementaciones que yo
haya publicado.

<p class="research-meta">Revisión técnica · diciembre de 2026 · Referencia → adaptación → validación → operación</p>

<figure class="architecture-diagram architecture-overview">
  <ol class="architecture-flow" role="list">
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">01</span>
      <strong class="architecture-stage__title">Base cloud</strong>
      <p>Identidad, límites de red e infraestructura como código, adaptados a la nube o al entorno privado elegido.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">02</span>
      <strong class="architecture-stage__title">Ingestión y almacenamiento</strong>
      <p>Pipelines por lotes y de eventos reciben datos con validación de esquema, responsables de origen y políticas probadas de replay y retención.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">03</span>
      <strong class="architecture-stage__title">Tablas y cómputo</strong>
      <p>Formatos de tabla, catálogos y motores de consulta comparten contratos probados de transformación, acceso y recuperación.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">04</span>
      <strong class="architecture-stage__title">Servicios de IA y agentes</strong>
      <p>Endpoints de modelos y flujos con herramientas usan permisos acotados, evaluaciones de calidad, límites de ejecución y costos observables.</p>
    </li>
  </ol>
  <figcaption>Plataforma conceptual de datos e IA. Elegir componentes según la carga; identidad, observabilidad y recuperación se aplican a las cuatro capas.</figcaption>
</figure>

<div class="reading-panel" markdown="block">

## Elegir una base adecuada al alcance

Primero, una recomendación breve; después, el razonamiento completo y sus fuentes.

<div class="comparison-source" data-comparison="blueprints" markdown="block">

<div class="comparison-entry" data-category="Nube" data-label="Empezar con un proveedor" data-summary="Organizar cuentas, accesos, redes y facturación cloud con responsables claros." markdown="block">

### Fundaciones cloud

**Alcance:** Estructura de organización/cuentas, identidad federada, redes,
logs centralizados y responsabilidad de facturación. Usar módulos
Terraform/OpenTofu validados para el proveedor; portabilidad significa
contratos y pruebas consistentes, no recursos idénticos entre proveedores.

**Controles:** Credenciales CI de corta duración, autoridad separada para
plan/apply, excepciones revisadas, estado protegido, restauración y
detección de deriva. VPC Service Controls es un control de Google Cloud;
AWS necesita sus propias políticas de servicio y organización.

**Compromiso:** Una landing zone empresarial completa tiene costo operativo.
En despliegues pequeños, conservar identidad y auditoría y reducir
entornos y servicios compartidos.

</div>

<div class="comparison-entry" data-category="Privada" data-label="Definir quién lo operará" data-summary="Ejecutar aplicaciones o máquinas virtuales privadas con un plan explícito de recuperación y capacidad." markdown="block">

### Nube privada e híbrida {#nube-privada-e-hibrida}

**Alcance:** OpenShift y GitOps cuando se necesita ejecución privada o ya
existe un modelo operativo de clústeres. Validar operadores de virtualización
e IA contra la matriz de soporte de la plataforma. Para IaaS de máquinas
virtuales, evaluar OpenStack/Kolla como alternativa con operación propia;
no es un sustituto directo de una plataforma de aplicaciones.

**Controles:** Recuperación de clúster y almacenamiento, segmentación,
procedencia de imágenes, identidad de cargas, actualización de operadores
y capacidad. Un entorno desconectado también requiere distribución de
imágenes y modelos.

**Compromiso:** El hosting privado cambia dónde se ejecutan los datos;
no demuestra por sí solo aislamiento, cumplimiento o bajo costo operativo.
Incluir almacenamiento, ciclo del hardware y responsables de restaurarlo.

</div>

<div class="comparison-entry" data-category="Datos" data-label="Comprobar que los datos coinciden" data-summary="Compartir datos analíticos sin cambiar su significado entre herramientas." markdown="block">

### Plataformas analíticas {#plataformas-analiticas}

**Alcance:** Prototipar transformaciones con DuckDB/Polars y contratos de
datos. Añadir Iceberg con catálogo ante una necesidad multi-motor probada,
o evaluar el modelo de catálogo SQL de DuckLake.

**Controles:** Compatibilidad lector/escritor, evolución de esquema, calidad,
replay de CDC, política de snapshots/retención y restauración. Probar acceso
por fila y propagación de borrados a datasets derivados.

**Compromiso:** El almacenamiento abierto no elimina diferencias SQL,
autorización de catálogo ni carencias del motor. Promover a BigQuery,
Snowflake o Databricks tras comparar semántica y costo de operación.

</div>

<div class="comparison-entry" data-category="IA" data-label="Empezar con un endpoint" data-summary="Ofrecer respuestas de modelos con límites claros de calidad, tiempo y gasto." markdown="block">

### Serving de IA

**Alcance:** Un endpoint tras identidad, límites de solicitudes y
presupuestos por tenant. Definir calidad, TTFT y latencia entre tokens antes
de añadir vLLM/SGLang, enrutamiento KV o separación con llm-d/Dynamo.

**Controles:** Versionar pesos, tokenizer y configuración; despliegue canary
con tareas reservadas; probar sobrecarga, cancelación, límites de fallback
y aislamiento de caché. Observar costos y omitir contenido sensible.

**Compromiso:** Kubernetes, DRA y un gateway encajan en una flota compartida.
Un servicio gestionado o un único servidor puede cumplir el mismo SLO con
menos operación. Un clasificador complementa autorización; no la sustituye.

</div>

<div class="comparison-entry" data-category="Agentes" data-label="Definir permisos primero" data-summary="Permitir herramientas a agentes mediante pasos acotados que se reanudan con seguridad ante fallos." markdown="block">

### Flujos de agentes

**Alcance:** Herramientas estructuradas y transiciones de estado explícitas.
Incorporar persistencia LangGraph/Pydantic AI para reanudar flujos; usar MCP
para herramientas y A2A entre agentes con responsables distintos.

**Controles:** Una identidad por agente, verificar usuario y tenant, validar
argumentos, aislar ejecución, fijar plazos, claves de idempotencia, checkpoints duraderos y
aprobaciones vinculadas a una acción concreta. Probar reintentos alrededor
de una escritura externa.

**Compromiso:** Las decisiones del modelo siguen siendo probabilísticas.
El control determinista puede acotar ejecución, pero ciclos, memoria y
delegación deben demostrar que compensan sus modos de fallo adicionales.

</div>

</div>

Completar la base con el [modelo Ops compartido](#ops): responsables, cambios revisados y recuperación ensayada.

</div>

## Catálogo de referencias {#baselines-de-nube-recomendados}

Estas son las referencias de las que parto. Varias cambiaron de nombre o se
retiraron durante 2026; revisar el nombre y el estado antes de adoptar una.

=== "Google Cloud (GCP)"

    * **[Enterprise Foundations Blueprint](
      https://docs.cloud.google.com/architecture/blueprints/security-foundations
      ){ target="_blank" }**:
      La guía de Google sobre organización, identidad, redes, registros y
      políticas. Explica las decisiones que implementa el Terraform siguiente.
    * **[Terraform Example Foundation](
      https://github.com/terraform-google-modules/terraform-example-foundation
      ){ target="_blank" }**:
      La implementación en Terraform de ese blueprint: una organización con
      varios entornos, redes, IAM y pipelines de entrega. La versión 8 trae
      cambios incompatibles; fijar la versión y leer sus notas.
    * **[Cloud Foundation Fabric](
      https://github.com/GoogleCloudPlatform/cloud-foundation-fabric
      ){ target="_blank" }**:
      Los módulos de Terraform de Google y FAST, su kit para zonas de
      aterrizaje. Está pensado para que cada equipo mantenga su propia copia.
    * **[Google Cloud Architecture Center](
      https://docs.cloud.google.com/architecture
      ){ target="_blank" }**:
      El catálogo de Google con arquitecturas de referencia y guías de diseño.
      Revisar la fecha de cada página.
    * **[Google Cloud Lakehouse](
      https://docs.cloud.google.com/lakehouse/docs/lakehouse-basics
      ){ target="_blank" }**:
      Tablas abiertas que BigQuery y los motores open source comparten
      mediante un catálogo, con un endpoint REST de Iceberg. Es el nombre
      actual de BigLake.
    * **[Multi-agent AI System](
      https://docs.cloud.google.com/architecture/multiagent-ai-system
      ){ target="_blank" }**:
      Arquitectura de referencia con un coordinador, agentes especializados,
      comunicación A2A y varias opciones de runtime. Google la revisó en
      octubre de 2026.
    * **[Agents CLI](
      https://github.com/google/agents-cli
      ){ target="_blank" }**:
      El sucesor de Agent Starter Pack, que está archivado. Crea, evalúa y
      despliega agentes en Google Cloud. Revisar los permisos y la
      infraestructura que genera antes de desplegar.
    * **[Gemini Platform: Agent Runtime](
      https://docs.cloud.google.com/gemini/platform/scale
      ){ target="_blank" }**:
      El runtime administrado que antes se llamaba Agent Engine, con sesiones,
      memoria, evaluación y ejecución de código aislada.

=== "AWS"

    * **[AWS Landing Zone Accelerator (LZA)](
      https://github.com/awslabs/landing-zone-accelerator-on-aws
      ){ target="_blank" }**:
      Automatización de fundaciones AWS multi-cuenta con controles
      configurables. Su despliegue no certifica cumplimiento normativo.
    * **[AWS Security Reference Architecture (SRA)](
      https://docs.aws.amazon.com/prescriptive-guidance/latest/security-reference-architecture/introduction.html
      ){ target="_blank" }**:
      Guía de arquitectura de seguridad multi-cuenta, con controles y ejemplos
      asociados. Los ejemplos de IaC implementan partes de la referencia.
    * **[AWS SRA: AI Security](
      https://docs.aws.amazon.com/prescriptive-guidance/latest/security-reference-architecture-generative-ai/introduction.html
      ){ target="_blank" }**:
      Amplía la SRA a modelos, bases de conocimiento, aplicaciones y agentes
      en Bedrock, AgentCore, SageMaker AI o cómputo propio. Actualización
      mayor en noviembre de 2026.
    * **[AWS Well-Architected](
      https://aws.amazon.com/architecture/well-architected/
      ){ target="_blank" }**:
      El marco de AWS para revisar una carga según excelencia operativa,
      seguridad, confiabilidad, rendimiento, costos y sostenibilidad.
    * **[Well-Architected Generative AI Lens](
      https://docs.aws.amazon.com/wellarchitected/latest/generative-ai-lens/generative-ai-lens.html
      ){ target="_blank" }**:
      Principios de diseño y ocho escenarios de arquitectura para cargas de
      IA generativa, desde la selección de modelos hasta el serving
      multi-tenant.
    * **[Well-Architected Agentic AI Lens](
      https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/agentic-ai-lens.html
      ){ target="_blank" }**:
      La lente complementaria para agentes autónomos — autorización de
      herramientas, memoria, aislamiento y control de costos.
    * **[Amazon Bedrock AgentCore Samples](
      https://github.com/awslabs/agentcore-samples
      ){ target="_blank" }**:
      Implementaciones de referencia para el runtime administrado de agentes,
      gateway, memoria e identidad sobre Bedrock.
    * **[Apache Iceberg en AWS](
      https://docs.aws.amazon.com/prescriptive-guidance/latest/apache-iceberg-on-aws/introduction.html
      ){ target="_blank" }**:
      Guía de AWS para tablas Iceberg, con S3 Tables, mantenimiento y soporte
      de v3 por motor. Consultar esa matriz antes de activar funciones de v3.

=== "Privada e híbrida"

    * **[OpenStack / Kolla: arquitectura de producción](
      https://docs.openstack.org/kolla-ansible/2026.2/admin/production-architecture-guide.html
      ){ target="_blank" }**:
      Referencia IaaS para separar control, cómputo, redes y almacenamiento.
      Elegir una versión compatible, diseñar alta disponibilidad y ensayar
      restauración; el quickstart de un nodo no es una arquitectura de producción.
    * **[Red Hat OpenShift Platform Plus](
      https://www.redhat.com/en/technologies/cloud-computing/openshift/platform-plus
      ){ target="_blank" }**:
      El baseline de nube privada — OpenShift con Advanced Cluster
      Management, Advanced Cluster Security, Quay y Data Foundation — para
      flotas que abarcan centro de datos, edge y nube pública.
    * **[OpenShift Virtualization](
      https://www.redhat.com/en/technologies/cloud-computing/openshift/virtualization
      ){ target="_blank" }**:
      Ejecuta máquinas virtuales y contenedores en una sola plataforma basada
      en KubeVirt, una opción de consolidación para parques on-premises.
    * **[Validated Pattern: Multicloud GitOps](
      https://validatedpatterns.io/patterns/multicloud-gitops/
      ){ target="_blank" }**:
      La referencia probada de Red Hat, guiada por GitOps, para gestionar
      clústeres, aplicaciones y políticas desde una sola consola entre nubes.
    * **[Validated Pattern: RAG-LLM GitOps](
      https://validatedpatterns.io/patterns/rag-llm-gitops/
      ){ target="_blank" }**:
      Patrón RAG aportado por la comunidad sobre OpenShift AI, con serving,
      recuperación y entrega mediante GitOps. Es una demostración probada;
      revisar versiones y alcance.
    * **[Red Hat OpenShift AI](
      https://www.redhat.com/en/products/ai/openshift-ai
      ){ target="_blank" }**:
      La plataforma de IA nativa de Kubernetes — serving de modelos sobre
      vLLM, pipelines, registros y planificación de GPU con asignación
      dinámica de recursos.
    * **[llm-d](
      https://llm-d.ai/
      ){ target="_blank" }**:
      El stack open source de inferencia distribuida nativo de Kubernetes —
      prefill/decode desagregado, enrutamiento consciente de la caché KV y
      control de flujo multi-tenant — que OpenShift AI incorpora.
    * **[Red Hat AI Inference](
      https://www.redhat.com/en/products/ai/inference
      ){ target="_blank" }**:
      Inferencia con soporte basada en vLLM y llm-d. Continúa las funciones de
      RHEL AI, que ya no admite clientes nuevos. Comprobar la matriz de
      modelos y aceleradores.

=== "Plataformas de IA"

    * **[NVIDIA AI Blueprints](
      https://build.nvidia.com/blueprints
      ){ target="_blank" }**:
      Catálogo de flujos de IA con código fuente y requisitos de hardware.
      Revisar el estado de cada uno: el blueprint de RAG quedó obsoleto en
      octubre de 2026 y su repositorio está archivado.
    * **[Gateway API Inference Extension](
      https://github.com/kubernetes-sigs/gateway-api-inference-extension
      ){ target="_blank" }**:
      La API InferencePool para enrutar solicitudes a un grupo compartido de
      servidores de modelos. La API pasa a Gateway API y el selector de
      endpoints ahora vive en llm-d Router.
    * **[Kubernetes AI Conformance](
      https://github.com/cncf/k8s-ai-conformance
      ){ target="_blank" }**:
      El programa de la CNCF que define las capacidades que necesita una
      plataforma Kubernetes para entrenamiento, inferencia y agentes. Los
      proveedores aportan evidencia pública; no sustituye una prueba con la
      carga propia.
    * **[OpenTelemetry GenAI Semantic Conventions](
      https://github.com/open-telemetry/semantic-conventions-genai
      ){ target="_blank" }**:
      El vocabulario compartido para la telemetría de LLMs, agentes y MCP —
      spans, eventos y métricas — mantenido en un repositorio propio. Fijar
      revisión y comprobar estabilidad por señal antes de instrumentar.
    * **[Model Context Protocol (MCP)](
      https://modelcontextprotocol.io/specification/2026-07-28
      ){ target="_blank" }**:
      Protocolo abierto para integrar herramientas y contexto. Negociación
      de versión, autorización y ejecución segura necesitan implementación
      explícita; el protocolo no vuelve determinista al razonamiento.
    * **[Agent2Agent Protocol (A2A)](
      https://a2a-protocol.org/
      ){ target="_blank" }**:
      El estándar de la Linux Foundation para que los agentes se descubran y
      deleguen tareas entre runtimes — la contraparte de MCP.

=== "Estándares y Gobernanza"

    * **[CIS Benchmarks (Center for Internet Security)](
      https://www.cisecurity.org/cis-benchmarks
      ){ target="_blank" }**:
      Los estándares de configuración de seguridad global para plataformas
      en la nube, clusters de Kubernetes (GKE/EKS/OpenShift), bases de datos
      y sistemas operativos.
    * **[CSA Cloud Controls Matrix](
      https://cloudsecurityalliance.org/research/cloud-controls-matrix/
      ){ target="_blank" }**:
      Marco de controles de seguridad para la nube, en su versión 4.1, con
      equivalencias hacia otros estándares como ISO 27001.
    * **[CSA AI Controls Matrix](
      https://cloudsecurityalliance.org/artifacts/ai-controls-matrix-v1-1
      ){ target="_blank" }**:
      El complemento de esa matriz para IA. La versión 1.1, de junio de 2026,
      reúne 247 objetivos de control y se relaciona con ISO 42001.
    * **[Open Policy Agent (OPA)](
      https://www.openpolicyagent.org
      ){ target="_blank" }**:
      Motor de políticas CNCF para aplicar reglas explícitas en aplicaciones,
      Kubernetes e IaC. No es un estándar de cumplimiento ni garantiza
      que los controles estén correctamente diseñados.
    * **[OWASP Top 10 for LLM Applications](
      https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/tree/main/2026/final
      ){ target="_blank" }**:
      La lista 2026 de riesgos LLM: inyección de prompts, tratamiento inseguro
      de salidas, autoridad excesiva y consumo sin límites.
    * **[OWASP Top 10 for Agentic Applications](
      https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/
      ){ target="_blank" }**:
      La lista 2026 para agentes que planifican y actúan: desvío de objetivos,
      uso indebido de herramientas, abuso de identidad y envenenamiento de
      memoria.
    * **[NIST AI Risk Management Framework](
      https://www.nist.gov/itl/ai-risk-management-framework
      ){ target="_blank" }**:
      Marco voluntario Govern–Map–Measure–Manage para organizar el riesgo de
      IA. La edición publicada es la 1.0. NIST abrió a comentarios un borrador
      2.0, llamado SI RMF, hasta el 8 de febrero de 2027.
    * **[SLSA 1.2](
      https://slsa.dev/spec/v1.2/
      ){ target="_blank" }**:
      Niveles de integridad para la compilación y el código fuente, con un
      formato de procedencia. Sirve para decidir qué evidencia debe llevar
      cada versión.
    * **[MITRE ATLAS](
      https://atlas.mitre.org/
      ){ target="_blank" }**:
      La base de conocimiento de tácticas y técnicas adversarias contra
      sistemas de IA, la contraparte de ATT&CK para el modelado de amenazas.
    * **[MCP Security Best Practices](
      https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices
      ){ target="_blank" }**:
      La guía del propio protocolo sobre reenvío de tokens, ataques de
      *confused deputy*, secuestro de sesión y autorización para servidores
      MCP.

## Criterios para producción

Una referencia se convierte en diseño desplegable cuando estas comprobaciones
tienen responsable, resultado registrado y decisión de rollback.

| Criterio | Evidencia necesaria |
| :--- | :--- |
| Corrección | Tareas representativas, contratos de datos, compatibilidad y regresión |
| Seguridad | Modelo de amenazas, mínimo privilegio, pruebas de denegación y excepciones auditadas |
| Fiabilidad | SLO/RTO/RPO, carga/sobrecarga, datos restaurados y rollback ensayado |
| Cadena de suministro | Dependencias e imágenes fijadas, procedencia, vulnerabilidades y términos de modelos |
| Economía | Costo por resultado aceptado, capacidad ociosa, reintentos, movimiento de datos y operación |
| Responsabilidad | Runbook, escalamiento, retención/borrado y responsable de actualizaciones |

Para protocolos y versiones cambiantes, consultar el
[Radar tecnológico](explorations.md). Para diseñar experimentos,
usar el [contrato de evidencia de los Laboratorios de investigación](labs.md#contrato-de-evidencia).

## Un modelo operativo entre disciplinas Ops {#ops}

Estas disciplinas comparten un ciclo: versionar el cambio, probarlo, autorizar
el despliegue, observar el resultado y ensayar la recuperación. Son
responsabilidades, no ocho plataformas obligatorias.

| Disciplina | Qué protege | Evidencia que conservar / referencia |
| :--- | :--- | :--- |
| DevOps / Platform / DevEx | Un camino repetible del cambio al servicio útil | Procedencia del build, despliegue y recuperación; [métricas DORA](https://dora.dev/guides/dora-metrics/) |
| DevSecOps / GitOps | Cambios revisados con mínimo privilegio y configuración reconciliada | Amenazas, excepciones, deriva y restauración; [NIST SSDF](https://csrc.nist.gov/projects/ssdf) |
| DataOps | Datos batch y streaming confiables | Contratos, linaje, frescura, calidad y replay; [OpenLineage](https://openlineage.io/docs/) |
| MLOps | Entrenamiento reproducible y promoción controlada de modelos | Versiones de datos/modelos, evaluación, deriva y rollback; [blueprint empresarial AI/MLOps de Google](https://docs.cloud.google.com/architecture/blueprints/genai-mlops-blueprint) |
| LLMOps / AgentOps | Comportamiento evaluado y autoridad acotada de herramientas | Revisiones de prompts/modelos/herramientas, tareas reservadas, aprobación y replay; [AWS Agentic AI Lens](https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/agentic-ai-lens.html) |
| SRE | Fiabilidad con carga normal y ante fallos | SLO, presupuesto de error, revisión de incidentes y restauración; [SRE Workbook](https://sre.google/workbook/table-of-contents/) |
| AIOps | Investigación asistida de señales operativas | Hipótesis con fuentes, revisión de falsos positivos y runbook aprobado por una persona; [CloudWatch investigations](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Investigations.html) |
| FinOps | Costo atribuible por resultado útil | Facturas asignadas, capacidad ociosa, presupuestos y economía unitaria; [FinOps Framework](https://www.finops.org/framework/) y [FOCUS 1.5](https://focus.finops.org/docs/specification/v1-5/) |

**Gobernanza común:** Asignar responsables a datos, modelos y servicios.
Mantener identidad, retención/borrado, procedencia y excepciones en un modelo
de controles revisable. Un diagnóstico de IA no autoriza remediación; un
dashboard no aplica presupuestos; un marco no certifica cumplimiento.
