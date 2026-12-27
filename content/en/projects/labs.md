---
description: "Applied research in inference, data platforms and agent systems, with explicit baselines, evaluation gates and failure tests."
hide:
  - toc
icon: material/flask
---

<!-- markdownlint-disable MD013 -->

# :material-flask: Research Labs

> Architecture questions from my cloud, data and AI work, each tested against a simpler baseline.

Each experiment starts with that baseline and a concrete failure mode to
investigate. Status labels follow my internal research lifecycle; client
code stays confidential.

<figure class="architecture-diagram architecture-overview">
  <ol class="architecture-flow" role="list">
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">01</span>
      <strong class="architecture-stage__title">Simple baseline</strong>
      <p>Start with the smallest single-node or batch design that solves the task at matched quality before adding distributed services.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">02</span>
      <strong class="architecture-stage__title">Controlled failure</strong>
      <p>Inject overload, interrupted writes, cache eviction or duplicate delivery to expose where the baseline breaks under stress.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">03</span>
      <strong class="architecture-stage__title">Measured comparison</strong>
      <p>Change one architectural variable at a time under reproducible load, recording tail latency, accuracy and cost per completed task.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">04</span>
      <strong class="architecture-stage__title">Production gate</strong>
      <p>Promote a component only when its operational recovery, authorization boundaries and total cost justify the added surface.</p>
    </li>
  </ol>
  <figcaption>Applied research loop. Each study moves from a minimal baseline through failure injection and single-variable measurement before earning a place in production.</figcaption>
</figure>

## Studies by status { .reading-panel-heading }

=== "Active Development"

    <div class="lab-entry" markdown>

    ### Inference Serving {#inference-fabric-inference-fabric}

    **Purpose:** Faster model responses without losing answer quality or
    hiding operating costs.

    **Starting point:** One vLLM or SGLang server with continuous batching and
    prefix caching, tested with cold and warm caches at matched quality. Add
    LMCache, llm-d or Dynamo only for a measured bottleneck.

    **Measure:** Time to the first token, a text fragment (TTFT), and gaps
    between tokens (ITL). Record tail latency (p95/p99), requests completed
    within both latency targets (goodput), queueing, memory and cost per
    successful task.

    **Test failures:** Overload, cancellation, cache eviction, fallback loops,
    cross-tenant cache leaks and a failed prompt-processing worker.

    **Next evidence:** A GuideLLM load sweep, one optimization at a time. Compare
    the model's own multi-token prediction with
    [EAGLE-3 or DFlash drafts](https://github.com/vllm-project/vllm/blob/v0.36.0/docs/features/speculative_decoding/README.md).
    Drafts must justify their memory and acceptance rate. Splitting prompt
    processing from generation must pay for cache transfer; vLLM calls it
    [experimental, with no throughput gain](https://github.com/vllm-project/vllm/blob/v0.36.0/docs/features/disagg_prefill.md).

    </div>

    <div class="lab-entry" markdown>

    ### Open Table Interoperability {#data-fabric-data-fabric}

    **Purpose:** Keep analytical results consistent when query engines,
    catalogs or storage change.

    **Starting point:** DuckDB or Polars over Parquet with explicit schemas.
    For shared tables, evaluate [Iceberg v3](https://iceberg.apache.org/spec/)
    with a REST catalog such as Polaris or Lakekeeper, and compare DuckLake 1.1,
    which keeps table metadata in SQL.

    **Measure:** Result equivalence, decimal precision, timestamps, nulls,
    freshness and full versus incremental ingestion.

    **Test failures:** Interrupted inserts/deletes, incompatible schema
    changes, concurrent writers, expired snapshots and recovery. Replay
    duplicate and out-of-order source changes before connecting a live
    change-data feed.

    **Next evidence:** A reader/writer matrix for the v3 features in use, such
    as deletion vectors, and a recovery transcript. The
    [library status page](https://iceberg.apache.org/status/) is only a start:
    DuckDB, for example, updates and deletes only as
    [merge-on-read](https://duckdb.org/docs/2.0/core_extensions/iceberg/writing_to_iceberg.html).

    </div>

    <div class="lab-entry" markdown>

    ### Durable Agent Workflows {#agent-fabric-agent-fabric}

    **Purpose:** Resume AI workflows safely without repeating writes or
    letting a model grant itself permission.

    **Starting point:** One agent with structured tools and bounded execution.
    For runs that must survive restarts, compare LangGraph checkpoints with
    Pydantic AI on a
    [durable engine](https://pydantic.dev/docs/ai/capabilities/durable_execution/overview/)
    such as Temporal, DBOS or Restate.
    [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
    drops protocol sessions, so keep state explicit. Use A2A 1.0 only across
    independently operated agents.

    **Measure:** Completed tasks, elapsed time, token cost, tool calls,
    retries and denied actions. Check identity, tenant scope and arguments
    outside the model; a classifier does not grant authority.

    **Test failures:** Expired approvals, a response lost after a write,
    duplicate delivery, cancellation and hostile tool output. Isolate
    execution; cap time, tokens, tool calls and retries.

    **Next evidence:** Traces showing that replay cannot repeat an approved
    write: engines retry the step in flight, so writes need idempotency keys.
    Check threats against the
    [OWASP agentic Top 10](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/).

    **Public companion:** [Agent Replay](tools.md#interactive-agent-run)
    replays the crash this study starts from, under four recovery strategies.

    </div>

=== "Completed"

    <div class="lab-entry" markdown>

    ### Log-Driven Code Repair {#engineering-fabric-engineering-fabric}

    A study of how logs and data dependencies can guide a reviewable code
    repair.

    **Internal scope:** Log-based diagnosis, dbt lineage and proposed patches,
    with affected dependencies and validation in an isolated environment.

    **Limit:** A proposed fix must reproduce the failure, pass regression
    checks and receive human review before application. Producing a patch
    does not prove that a production incident is resolved. A rerun today would
    also guard against
    [prompt injection through logs](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/blob/main/2026/final/LLM01_PromptInjection.md)
    and consider [dbt unit tests](https://docs.getdbt.com/docs/build/unit-tests).

    **Related client work:** a monitoring agent that diagnoses pipeline
    failures with local LLMs and proposes corrective pull requests under human
    review ([About](../about.md#2026present-landerox-independent)).

    </div>

    <div class="lab-entry" markdown>

    ### AI Evaluation Harness {#eval-fabric-eval-fabric}

    A repeatable way to compare prompts, retrieval and agent workflows.

    **Internal scope:** An evaluation harness with versioned datasets,
    deterministic assertions and calibrated scoring rubrics. Candidate tools
    include Pytest, Promptfoo, DeepEval and Phoenix.

    **Limit:** Reserve unseen regression tasks, retain failed trials and
    calibrate model judges against human labels. Track task success,
    unauthorized actions, latency and cost separately. Judges can share one
    bias; agreement is not ground truth. Today I would also
    [check success across every repeated trial](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents),
    [correct scores for judge error](https://arxiv.org/abs/2511.21140) and try
    [Inspect](https://inspect.aisi.org.uk/). Public benchmarks need audits too:
    OpenAI
    [no longer backs SWE-bench Verified or Pro](https://openai.com/index/separating-signal-from-noise-coding-evaluations/).

    **Public companion:** [Eval Statistics](tools.md#interactive-eval-stats)
    computes the intervals, sample sizes and judge agreement this method
    relies on.

    </div>

=== "Planned"

    <div class="lab-entry" markdown>

    ### Retrieval & Memory {#knowledge-fabric-knowledge-fabric}

    Find relevant knowledge without retaining stale or withdrawn information.

    **Starting point:** Compare keyword, vector and
    [hybrid retrieval with reranking](https://qdrant.tech/documentation/search/hybrid-queries/)
    in PostgreSQL/pgvector or Qdrant, plus an agent that searches the raw files.
    Add token-level late interaction only if results improve.

    **Evidence needed:** Run unseen tasks with recorded sources and dates, plus
    [LongMemEval](https://github.com/xiaowu0162/LongMemEval) cases on updated
    facts. Delete a source and verify that derived records cannot retrieve it:
    Graphiti, for one,
    [invalidates old facts instead of deleting them](https://github.com/getzep/graphiti/blob/v1.0.1/README.md).
    Compare relevance, freshness and upkeep; add graph memory only when
    relationship queries justify it.

    </div>

    <div class="lab-entry" markdown>

    ### Policy-Checked Decisions {#governance-fabric-governance-fabric}

    Make architecture decisions and policy exceptions easier to review.

    **Starting point:** [MADR 4.0](https://adr.github.io/madr/) decision records
    whose Confirmation section names an Open Policy Agent (OPA) or Conftest
    check, with policy unit tests and exceptions that expire.

    **Evidence needed:** Compare accepted and rejected examples, keep the
    [policy revision](https://www.openpolicyagent.org/docs/management-decision-logs)
    with each result and identify who can approve an exception. Agents may
    identify missing evidence and draft a review; they must not grant
    themselves authority. A named owner accepts exceptions, while
    deterministic checks enforce the decision. Record the evidence behind each
    proposed policy change.

    </div>

    <div class="lab-entry" markdown>

    ### Reproducible Platforms {#platform-fabric-platform-fabric}

    Make deployments reproducible and recovery something a team can rehearse.

    **Starting point:** OpenTofu or Terraform, Argo CD or Flux reconciling from
    Git, and signed build provenance checked at admission, around a documented
    restore procedure.

    **Evidence needed:** Recreate an environment, restore state and volumes, and
    roll back with the intended runtime and drivers. Rehearse a lost key:
    [encrypted OpenTofu state](https://opentofu.org/docs/language/state/encryption/)
    is unrecoverable without it. Add Crossplane,
    [DRA](https://kubernetes.io/docs/concepts/resource-management/dynamic-resource-allocation/)
    or the Gateway API Inference Extension only for a demonstrated requirement.
    Record compatibility, capacity ownership and dependency failures; another
    control layer must justify its operating work.

    </div>

    <div class="lab-entry" markdown>

    ### Cost per Successful Task {#fabric-ops-fabric-ops}

    Connect each useful result with its real cost and operational evidence.

    **Starting point:** Application outcomes,
    [OpenTelemetry GenAI signals](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/client-inference.md)
    (still in development, so pinned), billing data in
    [FOCUS 1.5](https://focus.finops.org/docs/specification/v1-5/) and, on
    Kubernetes, OpenCost.

    **Evidence needed:** Account for retries, prompt caching, idle capacity,
    data transfer and telemetry retention in cost per successful task. Enforce
    budgets during execution; a dashboard cannot stop excess consumption.
    Compare read-only AI-assisted investigation with a human runbook,
    keeping sources and measuring false positives. Any proposed remediation
    still requires review and explicit authority before writes.

    </div>

    <div class="lab-entry" markdown>

    ### Streaming Freshness {#streaming-fabric-streaming-fabric}

    Decide whether fresher data is worth continuously operating more services.

    **Starting point:** Batch processing over Parquet/DuckDB. Add one stage at a
    time: Kafka 4.4 into Iceberg through its
    [exactly-once Connect sink](https://iceberg.apache.org/docs/latest/kafka-connect/),
    Flink for event-time state and ClickHouse 26.8 LTS for queries. Add Fluss
    only if data must be read before it reaches the lake.

    **Evidence needed:** Measure freshness, processing delay, concurrent
    queries and cost. Replay duplicates and late events, rebuild the
    destination and compare results. Test schema changes, overload and consumer
    failure. Check version fit: Flink 2.4 is out, but Iceberg 1.12
    [lists runtimes up to 2.3](https://iceberg.apache.org/multi-engine-support/).
    The [radar](explorations.md#release-watch) links versions and sources.
    Engine and catalog compatibility belongs to Open Table Interoperability.

    **Public companion:** [Failure Lab](tools.md#failure-lab) simulates the
    overload, retries and dead letters this study will measure on real
    services.

    </div>

    <div class="lab-entry" markdown>

    ### Tool Usability {#experience-lab-experience-lab}

    Help people understand an engineering tool and interpret its result.

    **Starting point:** Guided examples and native HTML controls.
    Use [Interactive Tools](tools.md) to compare progressive help, command suggestions
    and failure explanations with technical and non-technical visitors.

    **Evidence needed:** Task completion, an ease rating per task, result
    comprehension, error recovery and keyboard/touch journeys. Check
    [WCAG 2.2](https://www.w3.org/TR/WCAG22/) AA
    ([3.0](https://www.w3.org/TR/wcag-3.0/) is still a draft), reduced motion,
    zoom and assistive technology alongside the
    [UX/UI principles](open-source.md#ux-ui).
    [Tools alone cannot judge accessibility](https://www.w3.org/WAI/test-evaluate/tools/selecting/),
    so include people with disabilities. These user sessions have not been
    conducted. Adding visual complexity needs evidence that it helps people
    complete the intended task.

    </div>

## Engineering foundation

| Principle | Operational commitment |
| :--- | :--- |
| Open source first | Record licenses, model terms and an exit path; managed services remain an explicit option. |
| Local first | Reproduce behavior locally; do not infer production concurrency or resilience from a laptop run. |
| Portable by contract | Test schemas, auth, SQL semantics and failure behavior across named targets. |
| Evaluate before deployment | Version workloads and acceptance thresholds before comparing candidates. |
| Human authority | Enforce tool scope and approval checks in code, outside model judgment. |
| Cost-aware execution | Include retries, idle hardware, operations and failed tasks in the denominator. |

The [Tech Radar](explorations.md) records which versions to try and why.
Before running a lab, check the MCP transport, the dbt adapter, the DuckDB
release line and the OpenTelemetry GenAI conventions it uses.

## Evidence contract

Before publishing a performance claim, attach:

1. **Reproduction:** code revision, dataset/version, seed where applicable,
   hardware, drivers, runtime, model weights, precision and dependency lock.
2. **Workload:** arrival pattern, concurrency, prompt/output lengths,
   cache state, warm-up policy, repetitions and raw failures.
3. **Comparison:** the baseline, quality threshold, latency percentiles,
   useful throughput, confidence or variance, and total cost assumptions.
4. **Operations:** authorization tests, recovery/rollback evidence, known
   limitations and the conditions that would invalidate the result.

No percentage saving or latency target on this page is presented as a measured
result. Architecture selection starts in
[Production Blueprints](blueprints.md); candidate evaluation lives in
[Tech Radar](explorations.md).
