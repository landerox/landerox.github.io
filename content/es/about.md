---
description: "Sobre Fernando Landero — Consultor Senior e Ingeniero en Plataformas de Cloud, Datos e IA: perfil, áreas de enfoque y experiencia seleccionada."
hide:
  - toc
icon: material/account
---

# :material-account: Sobre mí

**Fernando Landero** · Consultor Senior e Ingeniero · Plataformas de Cloud,
Datos e IA

Llevo más de 15 años construyendo y operando sistemas de software — los
últimos **7 enfocados en cloud y plataformas de datos**. Hoy trabajo como
consultor independiente: los equipos me traen para modernizar una
arquitectura de datos, endurecer su infraestructura o llevar un sistema de
IA del prototipo a producción, principalmente en **Google Cloud** y **AWS**.

Cuando encajan, construyo con piezas portables y open source (dbt, Spark,
Airflow, Iceberg), para que los sistemas que dejo no queden atados a un solo
proveedor. Ese trabajo incluye unos 220 DAG de Airflow, construidos en NTT
DATA, Sodimac, Acid Labs y Axity.

## Áreas de enfoque

<!-- markdownlint-disable MD013 -->

| Área | Qué aporto | Stack habitual |
| :--- | :--- | :--- |
| IA aplicada y MLOps | Sistemas de IA que funcionan en producción — recuperación evaluada, agentes con estado, uso controlado de herramientas — y despliegue automatizado de ML | LangGraph, Pydantic AI, Gemini / Vertex AI, Databricks, evaluación RAG, Langfuse, OpenTelemetry |
| Cloud e ingeniería de plataformas | Arquitecturas seguras definidas como código, verificadas por política antes de aplicarse y con el costo de nube bajo control (FinOps) | Terraform / OpenTofu, Terragrunt, OPA Rego, GitHub Actions, Kubernetes (GKE/EKS), Cloud Run |
| Ingeniería de datos y pipelines | Pipelines batch y streaming que aguantan carga, desde la ingesta hasta transformaciones probadas | Spark, dbt, Airflow / Cloud Composer, Dagster, Dataflow, Pub/Sub |
| Arquitectura de datos y almacenamiento | Modelos dimensionales, contratos de datos y elección de almacenamiento entre data warehouses y lakehouses de tablas abiertas | BigQuery, Iceberg, Delta Lake, Parquet, Kimball, Data Vault 2.0 |

## Experiencia seleccionada

<div class="experience-list" markdown="block">

<section class="experience-entry" markdown="block">

### 2026–presente · Landerox (independiente)

**Rol:** Senior Consultant · AI Engineer · **Industria:** Finanzas, Energía

* **Sistemas de agentes.** Construí un sistema multiagente con LangGraph en
  GCP que evalúa préstamos, con caché de prompts y telemetría del costo de
  tokens. Un agente de monitoreo diagnostica fallas de pipelines con LLM
  locales (Hermes) y abre PR correctivos bajo revisión humana.
* **Lakehouse para agentes.** En AWS, desplegué un lakehouse Medallion que
  unifica fuentes descentralizadas y alimenta a asistentes multiagente,
  orquestado con unos 30 jobs en Dagster.
* **Lakehouse abierto para un banco.** Sin posibilidad de usar la nube
  pública, lo diseñé y construí sobre Kubernetes: tablas Iceberg con catálogo
  Polaris, dbt sobre Trino con contratos de datos, Airflow y Superset. Corre
  cada noche como piloto, y una prueba de carga con 100 millones de registros
  coincidió con un cálculo independiente.
* **Plataforma privada de IA para el mismo banco.** Comparé ocho modelos de
  pesos abiertos, entre ellos Qwen, y desplegué DeepSeek con vLLM en cuatro
  GPU H100, detrás de un chat privado, una API compatible con OpenAI y un
  agente de código. El servidor está automatizado de la instalación al
  respaldo, con Kubeflow, 90 reglas de alerta y un portal de autoservicio.
  Está en preproducción.

</section>

<section class="experience-entry" markdown="block">

### 2025 · TCS

**Rol:** Senior Consultant · MLOps & Data Engineer · **Industria:** Datos
Crediticios y Seguridad

* **Herramientas de despliegue de ML.** Construí una librería interna en
  Python con CLI en Vertex AI Workbench que automatiza despliegues de ML sobre
  Spark, Databricks y Dataproc, y refactoricé el código Python y Scala que la
  sostiene.
* **Entrega segura.** Reforcé la seguridad de los pipelines centrales de CI/CD
  según estándares de confianza cero (zero trust) y agregué pruebas unitarias
  y de integración con Pytest.
* **Gobierno de datos.** Orquesté transferencias entre unidades de negocio con
  escaneo de PII, y goberné el acceso y la ingesta en BigQuery y Cloud Storage
  bajo regulación estricta.
* **Reportes con Gemini.** Transformé archivos Avro y Parquet en datasets
  analíticos y usé GCP Workflows para activar reportes de Looker
  personalizados con Gemini.

</section>

<section class="experience-entry" markdown="block">

### 2024–2025 · Axity

**Rol:** Senior Consultant · MLOps & Data Engineer · **Industria:** Retail
Inmobiliario

* **Flujos multiagente.** Construí APIs en Cloud Run que orquestan flujos
  multiagente con Gemini, con acceso desde Microsoft Teams y estado de sesión
  en Redis. Reemplacé OpenDataQnA por un orquestador propio para eliminar
  cuellos de botella de latencia.
* **Plataforma de datos en GCP.** Construí sus pipelines batch y streaming
  (Dataflow, Pub/Sub, Airflow) sobre Cloud Storage y BigQuery, con datos de
  ventas y arrendamientos, y rutinas que ofuscan la PII de los clientes.
* **MLOps.** Automaticé el despliegue en producción y la configuración de
  endpoints de modelos de proveedores en Vertex AI.
* **Plataforma y costos.** Desplegué landing zones multi-proyecto de GCP con
  Terraform, centralicé las plantillas de CI/CD en un repositorio, y ajusté
  instancias y SQL para reducir costos.

</section>

<section class="experience-entry" markdown="block">

### 2023–2024 · Acid Labs

**Rol:** Senior Data Engineer · **Industria:** Retail

* **Operación del lakehouse.** Gestioné un lakehouse híbrido en GCP y
  Kubernetes: más de 200 extractores en Python, datos crudos en tablas Iceberg
  sobre Cloud Storage, capa Bronze en BigQuery y más de 1.100 modelos dbt que
  construyen Silver y Gold para 8 unidades de negocio.
* **Ingesta.** Construí extractores y DAG de Airflow con frecuencias de 15
  minutos a diarias sobre APIs REST, SharePoint, FTP y bases de datos en
  Azure, y cambié el horario de los que leían bases Oracle antiguas para no
  sobrecargarlas.
* **Prácticas de equipo.** Lideré las actualizaciones de versión de dbt,
  capacité a 8 unidades de analítica, di mentoría a un perfil junior y
  establecí el proceso de revisión de pull requests.
* **Gobierno y costos.** Aislé la PII en vistas de dbt, automaticé respaldos
  en Parquet y optimicé el costo de GKE y BigQuery (FinOps).

</section>

<section class="experience-entry" markdown="block">

### 2022–2023 · Sodimac

**Rol:** Senior Data Engineer · **Industria:** Retail

* **Ingesta.** Construí pipelines batch y streaming con Dataflow, Pub/Sub y
  Cloud Composer (Airflow) para el equipo de Data Science, y ELT entre nubes
  desde Amazon S3 hacia BigQuery.
* **MLOps.** Automaticé en Kubernetes el despliegue y el entrenamiento semanal
  de modelos de recomendación, cross-selling y up-selling, y diseñé su ruta de
  migración a Vertex AI.
* **Analítica de inventario.** Modelé niveles de stock nacionales, quiebres de
  inventario y KPI regionales en Looker, y optimicé SQL en BigQuery para
  reducir tiempos y costos.

</section>

<section class="experience-entry" markdown="block">

### 2019–2021 · NTT DATA

**Rol:** Data Engineer · **Industria:** Energía, Aviación, Telecomunicaciones

* **Energía.** Construí la ingesta distribuida de datos de Salesforce CRM
  hacia un data lake Cloudera/Hadoop con PySpark, HiveQL y Bash, que alimenta
  tableros en Tableau.
* **Aviación.** Me sumé a una migración de on-premises a Google Cloud Platform
  (GCP) y construí su capa de datos: dominios en Data Vault 2.0 bajo un
  enfoque *data mesh*, y pipelines en Python hacia BigQuery con Cloud Composer
  (Airflow) y Cloud Functions. También jobs en Scala sobre Dataproc, cargas
  contenerizadas en Kubernetes y KPI de operaciones de vuelo en Looker.
* **Telecomunicaciones.** Refactoricé jobs de procesamiento en Scala sobre
  Hadoop.

</section>

<section class="experience-entry" markdown="block">

### 2008–2017 · Banca y medios de pago

**Rol:** Systems & Data Engineer · **Industria:** Core Bancario

* **Medios de pago.** Desarrollé y mantuve sistemas de facturación y cobro a
  tarjetahabientes en IBM iSeries.
* **Banca.** Desarrollé y mantuve aplicaciones administrativas de misión
  crítica para un banco y trabajé en la infraestructura de datos de otro, con
  estándares estrictos de consistencia de datos, idempotencia y confiabilidad
  operativa.

</section>

</div>

<!-- markdownlint-enable MD013 -->

## Contacto

Cómo trabajo con equipos y cuándo estoy disponible está en
[Colaboración](collaboration.md).

<!-- markdownlint-disable MD013 -->
[:material-email: Escribir un email](mailto:contacto@landerox.com){ .md-button .md-button--primary }
[:material-calendar-clock: Agendar una llamada](https://calendly.com/landerox/30min){ .md-button target="_blank" }
<!-- markdownlint-enable MD013 -->

<!-- markdownlint-disable MD013 -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "ProfilePage",
  "@id": "https://landerox.com/es/about/#profilepage",
  "url": "https://landerox.com/es/about/",
  "inLanguage": "es",
  "isPartOf": { "@id": "https://landerox.com/es/#website" },
  "mainEntity": {
    "@type": "Person",
    "@id": "https://landerox.com/#person",
    "name": "Fernando Landero",
    "url": "https://landerox.com/",
    "image": "https://landerox.com/assets/images/profile.webp",
    "jobTitle": "Consultor Senior e Ingeniero",
    "description": "Plataformas de Cloud, Datos e IA en Google Cloud, AWS y nube privada",
    "sameAs": [
      "https://github.com/landerox",
      "https://www.linkedin.com/in/landerox/",
      "https://app.daily.dev/landerox"
    ]
  }
}
</script>
<!-- markdownlint-enable MD013 -->
