---
title: "Fernando Landero · Cloud, Data & AI Platforms"
description: "Fernando Landero, independent Senior Consultant & Engineer in Cloud, Data & AI Platforms: architecture, production code and automation on Google Cloud, AWS and private cloud."
hide:
  - navigation
  - toc
  - footer
icon: material/card-account-details-outline
---

<div class="landing-hero" markdown="block">
<div class="landing-hero__copy" markdown="block">

:material-hand-wave:{ .icon-wave } Hi, I'm **Fernando Landero**
<span class="landing-role">Senior Consultant &amp; Engineer</span>
{ .landing-eyebrow }

# I build platforms <span>for data, cloud and AI</span>

I design the architecture, write production code and automate deployments
on **Google Cloud**, **AWS** and **private cloud**.

<!-- markdownlint-disable MD013 -->
[:material-arrow-right: See my work](projects/index.md){ .md-button .md-button--primary }
<!-- markdownlint-enable MD013 -->

</div>
<div class="profile-hud-wrapper" markdown="block">
<div class="hud-coin" markdown="span">
<img
  src="assets/images/profile.webp"
  class="profile-hud-image"
  alt="Fernando Landero"
  width="192"
  height="192"
  decoding="async"
  fetchpriority="high"
>
<span class="hud-coin__back" aria-hidden="true">
<span class="hud-glyph hud-glyph--top">:material-cloud-outline:</span>
<span class="hud-glyph hud-glyph--right">:material-database-outline:</span>
<span class="hud-glyph hud-glyph--bottom">:material-clouds:</span>
<span class="hud-glyph hud-glyph--left">:material-robot-outline:</span>
</span>
</div>
<div class="hud-ring-outer"></div>
<div class="hud-ring-inner"></div>
</div>
</div>

<div class="landing-proof" markdown="block">

* **15+ years** 7 of them on data platforms
* **4** data platforms: GCP (2), AWS, on-prem
* **1,100+** dbt models in production, plus ~220 Airflow DAGs
* **12** multi-agent systems built

</div>

Client work
{ .section-eyebrow }

## Core expertise

<!-- markdownlint-disable MD003 MD013 -->
<div class="grid cards expertise-grid" markdown>

* :material-robot-industrial: **Applied AI & MLOps**

    I built a loan evaluation workflow with LangGraph on GCP. For a bank, I
    compared Qwen and DeepSeek on four H100 GPUs and put DeepSeek into
    service.

    [:octicons-arrow-right-24: Read the AI work](about.md#2026present-landerox-independent)

* :material-cloud-sync: **Cloud & Platform Engineering**

    I define GCP landing zones in Terraform, with policy checks before each
    change. For a bank, I automated an AI platform on Kubernetes, from
    installation to backup.

    [:octicons-arrow-right-24: Read the architecture decisions](projects/blueprints.md)

* :material-database-cog: **Data Engineering & Pipelines**

    I ran a shared platform for eight business units. I kept their data
    separate, managed backups and tracked cloud costs.

    [:octicons-arrow-right-24: Read the platform experience](about.md#20232024-acid-labs)

* :material-layers-outline: **Data & Storage Architecture**

    I designed and built an open on-premises lakehouse with Iceberg,
    Polaris and Trino. My first questions: how often does the schema change, and what
    happens if two writers fail?

    [:octicons-arrow-right-24: Compare lakehouse table formats](blog/lakehouse-table-formats.md)

</div>
<!-- markdownlint-enable MD003 MD013 -->

<div class="landing-reading" markdown="block">

:material-post-outline: **Technology comparisons**

[Event streaming](blog/event-streaming.md)
[Vector databases](blog/vector-databases.md)
[All comparisons :octicons-arrow-right-24:](blog/index.md)

</div>

Runs in your browser
{ .section-eyebrow }

## Interactive Tools

Try a failure scenario, replay an agent crash or size an evaluation. These
tools run in your browser with examples you can change.

<!-- markdownlint-disable MD003 MD013 -->
<div class="grid cards labs-grid" markdown>

* :material-alert-circle-outline: **Failure Lab · Pipeline Simulator**

    Pause a worker or interrupt writes, then inspect the recovery. Compare
    retry policies against the same simulated incident.

    [:octicons-arrow-right-24: Open Failure Lab](projects/tools.md#failure-lab)

* :material-file-multiple-outline: **Table Files · Compaction Planning**

    Estimate how many files a table keeps from its daily volume, commit
    rhythm and partitioning, before and after compaction.

    [:octicons-arrow-right-24: Open Table Files](projects/tools.md#interactive-table-planner)

* :material-robot-outline: **Agent Replay · Crash Recovery**

    Crash an agent between a write and its checkpoint, then compare four
    recovery strategies and see which ones apply the write twice.

    [:octicons-arrow-right-24: Open Agent Replay](projects/tools.md#interactive-agent-run)

* :material-chart-bell-curve: **Eval Statistics · Error Bars**

    Put an interval around a pass rate before trusting it, then size a
    comparison between two variants.

    [:octicons-arrow-right-24: Open Eval Statistics](projects/tools.md#interactive-eval-stats)

</div>
<!-- markdownlint-enable MD003 MD013 -->

## Contact

If you want to talk about data, cloud or AI, write to me or book a call. I'm
in Caracas (UTC-4) and speak English and Spanish.

<!-- markdownlint-disable MD013 -->
[:material-email: Send an email](mailto:contacto@landerox.com){ .md-button .md-button--primary }
[:material-calendar-clock: Book a call](https://calendly.com/landerox/30min){ .md-button target="_blank" }
<!-- markdownlint-enable MD013 -->

<!-- markdownlint-disable MD013 -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Person",
      "@id": "https://landerox.com/#person",
      "name": "Fernando Landero",
      "url": "https://landerox.com/",
      "image": "https://landerox.com/assets/images/profile.webp",
      "jobTitle": "Senior Consultant & Engineer",
      "description": "Cloud, Data & AI Platforms on Google Cloud, AWS and private cloud",
      "knowsAbout": [
        "Cloud Platforms",
        "Data Engineering",
        "Data Architecture",
        "Production AI",
        "MLOps",
        "Google Cloud",
        "AWS",
        "BigQuery",
        "Apache Spark",
        "Terraform"
      ],
      "email": "mailto:contacto@landerox.com",
      "knowsLanguage": ["en", "es"],
      "sameAs": [
        "https://github.com/landerox",
        "https://www.linkedin.com/in/landerox/",
        "https://app.daily.dev/landerox"
      ]
    },
    {
      "@type": "WebSite",
      "@id": "https://landerox.com/#website",
      "url": "https://landerox.com/",
      "name": "landerox.com",
      "inLanguage": "en",
      "publisher": { "@id": "https://landerox.com/#person" }
    }
  ]
}
</script>
<!-- markdownlint-enable MD013 -->
