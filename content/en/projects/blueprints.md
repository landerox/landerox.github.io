---
description: "Reference architectures for cloud, data and AI, with workload fit, operating trade-offs and concrete production readiness gates."
hide:
  - toc
icon: material/hexagon-multiple-outline
---

<!-- markdownlint-disable MD013 -->

# :material-hexagon-multiple-outline: Production Blueprints

> Architecture starts with a workload, an operating model and an acceptance test.

I build on official Google Cloud, AWS and Red Hat baselines, then adapt the
data and AI layers to the actual security, reliability and cost constraints.
The references below are upstream starting points, not implementations I
have released.

<p class="research-meta">Technical review · December 2026 · Reference → adaptation → validation → operations</p>

<figure class="architecture-diagram architecture-overview">
  <ol class="architecture-flow" role="list">
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">01</span>
      <strong class="architecture-stage__title">Cloud foundation</strong>
      <p>Identity, network boundaries and infrastructure as code, adapted to the selected cloud or private environment.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">02</span>
      <strong class="architecture-stage__title">Ingestion &amp; storage</strong>
      <p>Batch and event pipelines land data with schema checks, source ownership and tested replay and retention policies.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">03</span>
      <strong class="architecture-stage__title">Tables &amp; compute</strong>
      <p>Table formats, catalogs and query engines share tested contracts for transformations, access and recovery.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">04</span>
      <strong class="architecture-stage__title">AI services &amp; agents</strong>
      <p>Model endpoints and tool workflows use scoped permissions, quality evaluations, execution limits and observable costs.</p>
    </li>
  </ol>
  <figcaption>Conceptual data and AI platform. Choose components for the workload; identity, observability and recovery apply across all four layers.</figcaption>
</figure>

<div class="reading-panel" markdown="block">

## Choose the smallest suitable foundation

A short recommendation first; the full reasoning and sources follow.

<div class="comparison-source" data-comparison="blueprints" markdown="block">

<div class="comparison-entry" data-category="Cloud" data-label="Start with one provider" data-summary="Organize cloud accounts, access, networks and billing around clear ownership." markdown="block">

### Cloud foundations

**Scope:** Organization/account structure, identity federation, networking,
central logs and billing ownership. Use Terraform/OpenTofu modules validated
for the selected provider; portability means consistent contracts and tests,
not identical provider resources.

**Controls:** Short-lived CI credentials, separate plan/apply authority,
reviewed policy exceptions, protected state, restore drills and drift
detection. VPC Service Controls are a Google Cloud control; AWS requires its
own service and organization policies.

**Trade-off:** A full enterprise landing zone has operating overhead. For a
small deployment, preserve the identity and audit boundaries while reducing
the number of environments and shared services.

</div>

<div class="comparison-entry" data-category="Private" data-label="Plan who will operate it" data-summary="Run private applications or virtual machines with an explicit recovery and capacity plan." markdown="block">

### Private and hybrid cloud

**Scope:** OpenShift and GitOps for estates that need private execution or
already have an operating model for clusters. Validate virtualization and AI
operators against the supported platform matrix. For virtual-machine IaaS,
evaluate OpenStack/Kolla as a separately operated alternative; it is not a
drop-in replacement for an application platform.

**Controls:** Cluster and storage recovery, network segmentation, registry
provenance, workload identity, operator upgrades and capacity ownership.
A disconnected environment also needs an image and model distribution plan.

**Trade-off:** Private hosting changes where data runs; it does not itself
establish isolation, compliance or low operating cost. Include storage,
hardware lifecycle and the people who restore it.

</div>

<div class="comparison-entry" data-category="Data" data-label="Check tools agree on the data" data-summary="Share analytical data without changing its meaning across the tools that use it." markdown="block">

### Analytical platforms

**Scope:** Prototype transformations with DuckDB/Polars and explicit data
contracts. Add Iceberg plus a catalog for a tested multi-engine requirement,
or evaluate DuckLake's SQL catalog model.

**Controls:** Reader/writer compatibility, schema evolution, data quality,
CDC replay, snapshot/retention policy and restore validation. Test row-level
access and deletion propagation across derived datasets.

**Trade-off:** Open storage does not eliminate SQL dialect differences,
catalog authorization or engine feature gaps. Promote to BigQuery, Snowflake
or Databricks only after comparing result semantics and operating cost.

</div>

<div class="comparison-entry" data-category="AI" data-label="Start with one model endpoint" data-summary="Serve model responses with clear quality, response-time and spending limits." markdown="block">

### AI serving

**Scope:** A model endpoint behind identity, rate limits and per-tenant
budgets. Establish quality, TTFT and inter-token latency goals before adding
vLLM/SGLang, KV-aware routing or a disaggregated llm-d/Dynamo deployment.

**Controls:** Version model weights, tokenizer and serving configuration;
canary against held-out tasks; test overload, cancellation, fallback limits
and cache isolation. Observe costs and redact sensitive payloads.

**Trade-off:** Kubernetes, DRA and an inference gateway suit a shared fleet.
For one endpoint, a managed service or one server may meet the same SLO with
less operational work. A classifier complements authorization; it cannot
replace it.

</div>

<div class="comparison-entry" data-category="Agents" data-label="Set permissions first" data-summary="Let agents use tools through bounded steps that can resume safely after failure." markdown="block">

### Agent workflows

**Scope:** Structured tools and explicit state transitions. Introduce
LangGraph/Pydantic AI persistence for workflows that must resume; use MCP
for tool integration and A2A for independently owned agent boundaries.

**Controls:** One identity per agent, caller and tenant verification,
validated tool arguments, sandboxed execution, deadlines, idempotency keys, durable checkpoints and
approval tied to a specific action. Test retries across an external write.

**Trade-off:** Model decisions remain probabilistic. Deterministic control
flow can bound execution, but cycles, memory and delegation need evidence
that their additional failure modes buy useful capability.

</div>

</div>

Complete the foundation with the [shared Ops model](#ops): named owners, reviewed changes and rehearsed recovery.

</div>

## Reference catalog {#recommended-cloud-baselines}

These are the references I start from. Several were renamed or retired during
2026, so check the current name and status before adopting one.

=== "Google Cloud (GCP)"

    * **[Enterprise Foundations Blueprint](
      https://docs.cloud.google.com/architecture/blueprints/security-foundations
      ){ target="_blank" }**:
      Google's guide to organization structure, identity, networking, logging
      and policy. It explains the decisions behind the Terraform code below.
    * **[Terraform Example Foundation](
      https://github.com/terraform-google-modules/terraform-example-foundation
      ){ target="_blank" }**:
      The Terraform implementation of that blueprint: a multi-environment
      organization with networking, IAM and delivery pipelines. Version 8 has
      breaking changes, so pin the release and read its upgrade notes.
    * **[Cloud Foundation Fabric](
      https://github.com/GoogleCloudPlatform/cloud-foundation-fabric
      ){ target="_blank" }**:
      Google's Terraform modules and FAST, its landing zone toolkit. Designed
      to be forked and maintained by the team that runs it.
    * **[Google Cloud Architecture Center](
      https://docs.cloud.google.com/architecture
      ){ target="_blank" }**:
      Google's catalog of reference architectures and design guides. Check the
      review date on each page.
    * **[Google Cloud Lakehouse](
      https://docs.cloud.google.com/lakehouse/docs/lakehouse-basics
      ){ target="_blank" }**:
      Open tables shared by BigQuery and open-source engines through one
      catalog, with an Iceberg REST endpoint. This is the current name of
      BigLake.
    * **[Multi-agent AI System](
      https://docs.cloud.google.com/architecture/multiagent-ai-system
      ){ target="_blank" }**:
      A reference architecture with a coordinator, specialized agents, A2A
      communication and a choice of runtimes. Reviewed by Google in October
      2026.
    * **[Agents CLI](
      https://github.com/google/agents-cli
      ){ target="_blank" }**:
      The successor to Agent Starter Pack, now archived. It creates, evaluates
      and deploys agents on Google Cloud. Review generated permissions and
      infrastructure before deployment.
    * **[Gemini Platform: Agent Runtime](
      https://docs.cloud.google.com/gemini/platform/scale
      ){ target="_blank" }**:
      The managed runtime formerly called Agent Engine, with sessions, memory,
      evaluation and sandboxed code execution.

=== "AWS"

    * **[AWS Landing Zone Accelerator (LZA)](
      https://github.com/awslabs/landing-zone-accelerator-on-aws
      ){ target="_blank" }**:
      Multi-account AWS foundation automation with configurable controls.
      Deploying it does not certify regulatory compliance.
    * **[AWS Security Reference Architecture (SRA)](
      https://docs.aws.amazon.com/prescriptive-guidance/latest/security-reference-architecture/introduction.html
      ){ target="_blank" }**:
      Multi-account security architecture guidance with controls and companion
      examples. IaC samples implement parts of the reference, not the whole design.
    * **[AWS SRA: AI Security](
      https://docs.aws.amazon.com/prescriptive-guidance/latest/security-reference-architecture-generative-ai/introduction.html
      ){ target="_blank" }**:
      Extends the SRA to models, knowledge bases, applications and agents on
      Bedrock, AgentCore, SageMaker AI or your own compute. Major update in
      November 2026.
    * **[AWS Well-Architected](
      https://aws.amazon.com/architecture/well-architected/
      ){ target="_blank" }**:
      AWS's framework for reviewing a workload against operational excellence,
      security, reliability, performance, cost and sustainability.
    * **[Well-Architected Generative AI Lens](
      https://docs.aws.amazon.com/wellarchitected/latest/generative-ai-lens/generative-ai-lens.html
      ){ target="_blank" }**:
      Design principles and eight architecture scenarios for generative AI
      workloads, from model selection to multi-tenant serving.
    * **[Well-Architected Agentic AI Lens](
      https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/agentic-ai-lens.html
      ){ target="_blank" }**:
      The companion lens for autonomous agents — tool authorization, memory,
      isolation, and cost control.
    * **[Amazon Bedrock AgentCore Samples](
      https://github.com/awslabs/agentcore-samples
      ){ target="_blank" }**:
      Reference implementations for the managed agent runtime, gateway,
      memory, and identity services on Bedrock.
    * **[Using Apache Iceberg on AWS](
      https://docs.aws.amazon.com/prescriptive-guidance/latest/apache-iceberg-on-aws/introduction.html
      ){ target="_blank" }**:
      AWS guidance for Iceberg tables, including S3 Tables, maintenance and v3
      support by engine. Check that matrix before enabling v3 features.

=== "Private & hybrid"

    * **[OpenStack / Kolla: production architecture](
      https://docs.openstack.org/kolla-ansible/2026.2/admin/production-architecture-guide.html
      ){ target="_blank" }**:
      An IaaS reference separating control, compute, networking and storage.
      Select a compatible release, design high availability and rehearse
      restoration; the single-node quickstart is not a production architecture.
    * **[Red Hat OpenShift Platform Plus](
      https://www.redhat.com/en/technologies/cloud-computing/openshift/platform-plus
      ){ target="_blank" }**:
      The private-cloud baseline — OpenShift with Advanced Cluster Management,
      Advanced Cluster Security, Quay, and Data Foundation — for fleets that
      span datacenter, edge, and public cloud.
    * **[OpenShift Virtualization](
      https://www.redhat.com/en/technologies/cloud-computing/openshift/virtualization
      ){ target="_blank" }**:
      Runs virtual machines and containers on one KubeVirt-based platform,
      one consolidation option for on-premises estates.
    * **[Validated Pattern: Multicloud GitOps](
      https://validatedpatterns.io/patterns/multicloud-gitops/
      ){ target="_blank" }**:
      Red Hat's tested, GitOps-driven reference for managing clusters,
      applications, and policies from one console across clouds.
    * **[Validated Pattern: RAG-LLM GitOps](
      https://validatedpatterns.io/patterns/rag-llm-gitops/
      ){ target="_blank" }**:
      A community-contributed RAG pattern on OpenShift AI, with serving,
      retrieval and delivery through GitOps. It is a tested demo, so check its
      versions and scope.
    * **[Red Hat OpenShift AI](
      https://www.redhat.com/en/products/ai/openshift-ai
      ){ target="_blank" }**:
      The Kubernetes-native AI platform — model serving on vLLM, pipelines,
      registries, and GPU scheduling with dynamic resource allocation.
    * **[llm-d](
      https://llm-d.ai/
      ){ target="_blank" }**:
      The open source, Kubernetes-native distributed inference stack —
      disaggregated prefill/decode, KV-cache-aware routing, and multi-tenant
      flow control — that OpenShift AI ships.
    * **[Red Hat AI Inference](
      https://www.redhat.com/en/products/ai/inference
      ){ target="_blank" }**:
      Supported inference built on vLLM and llm-d. It continues the
      capabilities of RHEL AI, which is closed to new customers. Check the
      compatibility matrix for models and accelerators.

=== "AI Platforms"

    * **[NVIDIA AI Blueprints](
      https://build.nvidia.com/blueprints
      ){ target="_blank" }**:
      A catalog of AI workflows with source code and hardware requirements.
      Check each one's status: the RAG blueprint was deprecated in October
      2026 and its repository is archived.
    * **[Gateway API Inference Extension](
      https://github.com/kubernetes-sigs/gateway-api-inference-extension
      ){ target="_blank" }**:
      The InferencePool API for routing requests to a shared pool of model
      servers. The API is moving into Gateway API, and the endpoint picker now
      lives in the llm-d Router.
    * **[Kubernetes AI Conformance](
      https://github.com/cncf/k8s-ai-conformance
      ){ target="_blank" }**:
      The CNCF program that lists the capabilities a Kubernetes platform needs
      for training, inference and agents. Vendors submit public evidence; it
      does not replace a test with your own workload.
    * **[OpenTelemetry GenAI Semantic Conventions](
      https://github.com/open-telemetry/semantic-conventions-genai
      ){ target="_blank" }**:
      The shared vocabulary for LLM, agent, and MCP telemetry — spans,
      events, and metrics — maintained in a dedicated repository. Pin a
      revision and check stability per signal before instrumenting it.
    * **[Model Context Protocol (MCP)](
      https://modelcontextprotocol.io/specification/2026-07-28
      ){ target="_blank" }**:
      An open protocol for tool and context integration. Version negotiation,
      authorization and safe execution require an explicit implementation;
      the protocol does not make model reasoning deterministic.
    * **[Agent2Agent Protocol (A2A)](
      https://a2a-protocol.org/
      ){ target="_blank" }**:
      The Linux Foundation standard for agents discovering each other and
      delegating tasks across runtimes — the counterpart to MCP.

=== "Standards & Governance"

    * **[CIS Benchmarks (Center for Internet Security)](
      https://www.cisecurity.org/cis-benchmarks
      ){ target="_blank" }**:
      The global configuration standards for securing cloud platforms,
      Kubernetes clusters (GKE/EKS/OpenShift), databases, and operating
      systems.
    * **[CSA Cloud Controls Matrix](
      https://cloudsecurityalliance.org/research/cloud-controls-matrix/
      ){ target="_blank" }**:
      A cloud security control framework, now at version 4.1, with mappings to
      other standards such as ISO 27001.
    * **[CSA AI Controls Matrix](
      https://cloudsecurityalliance.org/artifacts/ai-controls-matrix-v1-1
      ){ target="_blank" }**:
      The AI companion to that matrix. Version 1.1, from June 2026, has 247
      control objectives and maps to ISO 42001.
    * **[Open Policy Agent (OPA)](
      https://www.openpolicyagent.org
      ){ target="_blank" }**:
      A CNCF policy engine for explicit rules in applications, Kubernetes
      and IaC. It is not a compliance standard or proof of correct controls.
    * **[OWASP Top 10 for LLM Applications](
      https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/tree/main/2026/final
      ){ target="_blank" }**:
      The 2026 LLM application risk list, covering prompt injection, unsafe
      output handling, excessive agency and unbounded consumption.
    * **[OWASP Top 10 for Agentic Applications](
      https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/
      ){ target="_blank" }**:
      The 2026 list for agents that plan and act, including goal hijacking,
      tool misuse, identity abuse and memory poisoning.
    * **[NIST AI Risk Management Framework](
      https://www.nist.gov/itl/ai-risk-management-framework
      ){ target="_blank" }**:
      A voluntary Govern–Map–Measure–Manage framework for organizing AI risk.
      Version 1.0 is the published edition. NIST opened a 2.0 draft, renamed
      SI RMF, for comment until February 8, 2027.
    * **[SLSA 1.2](
      https://slsa.dev/spec/v1.2/
      ){ target="_blank" }**:
      Levels for build and source integrity, with a format for provenance. Use
      it to decide what evidence each release must carry.
    * **[MITRE ATLAS](
      https://atlas.mitre.org/
      ){ target="_blank" }**:
      The adversary tactics and techniques knowledge base for AI systems,
      the threat-modeling counterpart to ATT&CK.
    * **[MCP Security Best Practices](
      https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices
      ){ target="_blank" }**:
      The protocol's own guidance on token passthrough, confused-deputy
      attacks, session hijacking, and authorization for MCP servers.

## Production readiness gates

A reference becomes a deployable design only after these checks have an
owner, a recorded result and a rollback decision.

| Gate | Required evidence |
| :--- | :--- |
| Correctness | Representative tasks, data contracts, reader/writer compatibility and regression results |
| Security | Threat model, least-privilege identities, negative authorization tests and audited exceptions |
| Reliability | Stated SLO/RTO/RPO, load/overload behavior, restored data and a rehearsed rollback |
| Supply chain | Pinned dependencies and images, verified provenance, vulnerability review and model terms |
| Economics | Cost per accepted outcome, idle capacity, retries, data movement and operating effort |
| Ownership | Runbook, escalation path, retention/deletion policy and responsibility for upgrades |

For changing protocols and tool versions, consult the
[Tech Radar](explorations.md). For experiment design and publication
requirements, use the [Research Labs evidence contract](labs.md#evidence-contract).

## One operating model across Ops {#ops}

These disciplines share a delivery loop: version the change, test it,
authorize deployment, observe the outcome and rehearse recovery. They are
responsibilities, not eight mandatory platforms.

| Discipline | What it protects | Evidence to keep / reference |
| :--- | :--- | :--- |
| DevOps / Platform / DevEx | A repeatable path from change to usable service | Build provenance, deployment and recovery feedback; [DORA delivery metrics](https://dora.dev/guides/dora-metrics/) |
| DevSecOps / GitOps | Reviewed, least-privilege changes and reconciled configuration | Threat model, policy exceptions, drift and restore tests; [NIST SSDF](https://csrc.nist.gov/projects/ssdf) |
| DataOps | Trustworthy batch and streaming datasets | Contracts, lineage, freshness, quality and replay results; [OpenLineage](https://openlineage.io/docs/) |
| MLOps | Reproducible training and controlled model promotion | Dataset/model versions, evaluation, drift monitoring and rollback; [Google enterprise AI/MLOps blueprint](https://docs.cloud.google.com/architecture/blueprints/genai-mlops-blueprint) |
| LLMOps / AgentOps | Evaluated model behavior and bounded tool authority | Prompt/model/tool revisions, held-out tasks, approval and replay traces; [AWS Agentic AI Lens](https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/agentic-ai-lens.html) |
| SRE | Reliability under normal load and failure | SLO/error-budget policy, incident review and restore drills; [SRE Workbook](https://sre.google/workbook/table-of-contents/) |
| AIOps | Assisted investigation of operational signals | Source-linked hypotheses, false-positive review and a human-approved runbook; [CloudWatch investigations](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Investigations.html) |
| FinOps | Accountable cost per useful outcome | Allocated bills, idle capacity, budgets and unit economics; [FinOps Framework](https://www.finops.org/framework/) and [FOCUS 1.5](https://focus.finops.org/docs/specification/v1-5/) |

**Shared governance:** Name the owner of each dataset, model and service.
Keep identity, retention/deletion, supply-chain provenance and exceptions in
one reviewable control model. An AI diagnosis does not authorize remediation;
a dashboard does not enforce a budget; a framework is not a compliance certificate.
