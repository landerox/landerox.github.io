---
description: "About Fernando Landero — Senior Consultant & Engineer in Cloud, Data & AI Platforms: profile, focus areas and selected experience."
hide:
  - toc
icon: material/account
---

# :material-account: About me

**Fernando Landero** · Senior Consultant & Engineer · Cloud, Data & AI
Platforms

I have built and operated software systems for over 15 years — the last
**7 focused on cloud and data platforms**. Today I work as an independent
consultant: teams bring me in to modernize a data architecture, harden their
infrastructure, or take an AI system from prototype to production, primarily
on **Google Cloud** and **AWS**.

Where they fit, I build with portable, open-source pieces (dbt, Spark,
Airflow, Iceberg), so the systems I leave behind are not tied to one vendor.
That work includes about 220 Airflow DAGs, built at NTT DATA, Sodimac, Acid
Labs and Axity.

## Focus areas

<!-- markdownlint-disable MD013 -->

| Area | What I bring | Typical stack |
| :--- | :--- | :--- |
| Applied AI & MLOps | AI systems that hold up in production — evaluated retrieval, stateful agents, controlled tool use — and automated ML deployment | LangGraph, Pydantic AI, Gemini / Vertex AI, Databricks, RAG evaluation, Langfuse, OpenTelemetry |
| Cloud & Platform Engineering | Secure architectures defined as code, checked by policy before they apply, with cloud cost under control (FinOps) | Terraform / OpenTofu, Terragrunt, OPA Rego, GitHub Actions, Kubernetes (GKE/EKS), Cloud Run |
| Data Engineering & Pipelines | Batch and streaming pipelines that hold under load, from ingestion to tested transformations | Spark, dbt, Airflow / Cloud Composer, Dagster, Dataflow, Pub/Sub |
| Data & Storage Architecture | Dimensional models, data contracts and storage choices across data warehouses and open-table lakehouses | BigQuery, Iceberg, Delta Lake, Parquet, Kimball, Data Vault 2.0 |

## Selected experience

<div class="experience-list" markdown="block">

<section class="experience-entry" markdown="block">

### 2026–present · Landerox (independent)

**Role:** Senior Consultant · AI Engineer · **Industry:** Finance, Energy

* **Agent systems.** Built a multi-agent system with LangGraph on GCP that
  evaluates loans, with prompt caching and token cost telemetry. A monitoring
  agent diagnoses pipeline failures with local LLMs (Hermes) and opens
  corrective PRs under human review.
* **Lakehouse for agents.** On AWS, deployed a Medallion lakehouse that
  unifies decentralized sources and feeds multi-agent assistants, orchestrated
  with about 30 Dagster jobs.
* **Open lakehouse for a bank.** With no public cloud allowed, designed and
  built it on Kubernetes: Iceberg tables with the Polaris catalog, dbt on
  Trino with data contracts, Airflow and Superset. It runs every night as a
  pilot, and a load test of 100 million records matched an independent
  calculation.
* **Private AI platform for the same bank.** Compared eight open-weight
  models, Qwen among them, and deployed DeepSeek with vLLM on four H100 GPUs,
  behind a private chat, an OpenAI-compatible API and a coding agent. The
  server is automated from installation to backup, with Kubeflow, 90 alert
  rules and a self-service portal. It is in pre-production.

</section>

<section class="experience-entry" markdown="block">

### 2025 · TCS

**Role:** Senior Consultant · MLOps & Data Engineer · **Industry:** Credit
Data & Security

* **ML deployment tooling.** Built an internal Python library with a CLI in
  Vertex AI Workbench that automates ML deployments on Spark, Databricks and
  Dataproc, and refactored the Python and Scala code behind it.
* **Secure delivery.** Hardened the central CI/CD pipelines to zero-trust
  standards and added unit and integration tests with Pytest.
* **Data governance.** Orchestrated transfers between business units with PII
  scanning, and governed access and ingestion for BigQuery and Cloud Storage
  under strict regulation.
* **Reports with Gemini.** Turned Avro and Parquet files into analytical
  datasets and used GCP Workflows to trigger Looker reports customized with
  Gemini.

</section>

<section class="experience-entry" markdown="block">

### 2024–2025 · Axity

**Role:** Senior Consultant · MLOps & Data Engineer · **Industry:** Retail
Real Estate

* **Multi-agent workflows.** Built Cloud Run APIs that orchestrate multi-agent
  Gemini workflows, with Microsoft Teams access and session state in Redis.
  Replaced OpenDataQnA with a custom orchestrator to remove latency
  bottlenecks.
* **Data platform on GCP.** Built its batch and streaming pipelines (Dataflow,
  Pub/Sub, Airflow) on Cloud Storage and BigQuery, with sales and leasing
  data, and routines that obfuscate customer PII.
* **MLOps.** Automated the production deployment and endpoint setup of vendor
  models on Vertex AI.
* **Platform and cost.** Deployed multi-project GCP landing zones with
  Terraform, centralized the CI/CD templates in one repository, and resized
  instances and tuned SQL to reduce cost.

</section>

<section class="experience-entry" markdown="block">

### 2023–2024 · Acid Labs

**Role:** Senior Data Engineer · **Industry:** Retail

* **Lakehouse operations.** Managed a hybrid lakehouse on GCP and Kubernetes:
  200+ Python extractors, raw data in Iceberg tables on Cloud Storage, a
  Bronze layer in BigQuery and 1,100+ dbt models building Silver and Gold for
  8 business units.
* **Ingestion.** Built extractors and Airflow DAGs that run from every 15
  minutes to daily over REST APIs, SharePoint, FTP and Azure databases, and
  rescheduled those reading legacy Oracle databases to avoid overloading them.
* **Team practices.** Led dbt version upgrades, trained 8 analytics units,
  mentored a junior engineer and established the pull request review process.
* **Governance and cost.** Isolated PII in dbt views, automated Parquet
  backups and optimized GKE and BigQuery cost (FinOps).

</section>

<section class="experience-entry" markdown="block">

### 2022–2023 · Sodimac

**Role:** Senior Data Engineer · **Industry:** Retail

* **Ingestion.** Built batch and streaming pipelines with Dataflow, Pub/Sub
  and Cloud Composer (Airflow) for the Data Science team, and cross-cloud ELT
  from Amazon S3 into BigQuery.
* **MLOps.** Automated the deployment and weekly training of recommendation,
  cross-selling and up-selling models on Kubernetes, and designed their
  migration path to Vertex AI.
* **Stock analytics.** Modeled national stock levels, out-of-stock events and
  regional KPIs in Looker, and tuned BigQuery SQL to reduce run time and cost.

</section>

<section class="experience-entry" markdown="block">

### 2019–2021 · NTT DATA

**Role:** Data Engineer · **Industry:** Energy, Aviation, Telecom

* **Energy.** Built distributed ingestion of Salesforce CRM data into a
  Cloudera/Hadoop data lake with PySpark, HiveQL and Bash, feeding Tableau
  dashboards.
* **Aviation.** Joined an on-premises to Google Cloud Platform (GCP) migration
  and built its data layer: Data Vault 2.0 domains under a *data mesh*
  approach, and Python pipelines into BigQuery with Cloud Composer (Airflow)
  and Cloud Functions. Also Scala jobs on Dataproc, containerized workloads on
  Kubernetes, and flight operations KPIs in Looker.
* **Telecom.** Refactored Scala processing jobs on Hadoop.

</section>

<section class="experience-entry" markdown="block">

### 2008–2017 · Banking & Payments

**Role:** Systems & Data Engineer · **Industry:** Core Banking

* **Card payments.** Developed and maintained cardholder billing and
  collection systems on IBM iSeries.
* **Banking.** Developed and maintained mission-critical administrative
  applications for one bank and worked on the data infrastructure of another,
  with strict standards for data consistency, idempotency and operational
  reliability.

</section>

</div>

<!-- markdownlint-enable MD013 -->

## Get in touch

How I work with teams, and when I am reachable, is on
[Collaboration](collaboration.md).

<!-- markdownlint-disable MD013 -->
[:material-email: Send an email](mailto:contacto@landerox.com){ .md-button .md-button--primary }
[:material-calendar-clock: Book a call](https://calendly.com/landerox/30min){ .md-button target="_blank" }
<!-- markdownlint-enable MD013 -->

<!-- markdownlint-disable MD013 -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "ProfilePage",
  "@id": "https://landerox.com/about/#profilepage",
  "url": "https://landerox.com/about/",
  "inLanguage": "en",
  "isPartOf": { "@id": "https://landerox.com/#website" },
  "mainEntity": {
    "@type": "Person",
    "@id": "https://landerox.com/#person",
    "name": "Fernando Landero",
    "url": "https://landerox.com/",
    "image": "https://landerox.com/assets/images/profile.webp",
    "jobTitle": "Senior Consultant & Engineer",
    "description": "Cloud, Data & AI Platforms on Google Cloud, AWS and private cloud",
    "sameAs": [
      "https://github.com/landerox",
      "https://www.linkedin.com/in/landerox/",
      "https://app.daily.dev/landerox"
    ]
  }
}
</script>
<!-- markdownlint-enable MD013 -->
