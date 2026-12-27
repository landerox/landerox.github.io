---
title: "Open-source LLM inference servers"
reviewed: 2026-12-27
description: "Compare vLLM, SGLang, llama.cpp and Ollama behind an OpenAI-compatible API on your own GPUs: memory, concurrency, model formats, upgrades and endpoint security."
tags:
  - AI
  - Operations
icon: material/expansion-card
---

<!-- markdownlint-disable MD013 -->

# :material-expansion-card: Open-source LLM inference servers

> Which server should run an open-weight model behind an OpenAI-compatible API on your own GPUs?
> [:material-arrow-down: Jump to the table](#at-a-glance){ .comparison-jump }

A model that answers one person on a workstation tells you little about a
shared, private endpoint. Once a team or an application depends on it,
requests overlap, prompts grow and someone has to upgrade the GPU driver.
Before comparing speed, I would write down how many requests are in flight
at once, how long prompts and answers are, which model files you have and
who will operate the server.

<figure class="architecture-diagram architecture-overview">
  <ol class="architecture-flow" role="list">
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">01</span>
      <strong class="architecture-stage__title">Model files</strong>
      <p>Fix the model revision, weight format, quantization and chat template. Every later result depends on them.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">02</span>
      <strong class="architecture-stage__title">GPU memory</strong>
      <p>Weights take a fixed share. The KV cache uses part of the rest and limits how many tokens can be in flight.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">03</span>
      <strong class="architecture-stage__title">Scheduling</strong>
      <p>The server batches requests. At its limits it can queue, recompute, truncate or reject them.</p>
    </li>
    <li class="architecture-stage">
      <span class="architecture-stage__number" aria-hidden="true">04</span>
      <strong class="architecture-stage__title">Endpoint</strong>
      <p>A gateway in front of the server identifies callers, applies quotas and exposes only the routes they need.</p>
    </li>
  </ol>
  <figcaption>A trial with one request at a time exercises the first two stages and says little about the other two.</figcaption>
</figure>

## At a glance

**Sources reviewed in December 2026.**{ .review-date }
The scores cover one server with NVIDIA GPUs that runs an [open-weight model](../glossary.md#open-weights) for other people through an OpenAI-compatible API. See
[how I rate tools](index.md#how-i-rate-tools).

| Project | Rating | License | Use case | Main constraint |
| :--- | :--- | :--- | :--- | :--- |
| [vLLM 0.36.0](https://github.com/vllm-project/vllm/releases/tag/v0.36.0) | <span class="tool-rating" data-rating="4.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4.5/5</span></span> | [Apache-2.0](https://github.com/vllm-project/vllm/blob/v0.36.0/LICENSE) | A shared endpoint with many requests in flight | Its API key protects only some routes on the server port. |
| [SGLang 1.0.1](https://github.com/sgl-project/sglang/releases/tag/v1.0.1) | <span class="tool-rating" data-rating="4.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4.5/5</span></span> | [Apache-2.0](https://github.com/sgl-project/sglang/blob/v1.0.1/LICENSE) | A second engine for the same shared endpoint and model files | It requires CUDA 13, so check the host driver first. |
| [llama.cpp 1.2.0](https://github.com/ggml-org/llama.cpp/releases/tag/v1.2.0) | <span class="tool-rating" data-rating="4"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">4/5</span></span> | [MIT](https://github.com/ggml-org/llama.cpp/blob/v1.2.0/LICENSE) | GGUF models with direct control of slots, context and offload | Models in other formats must be converted to GGUF. |
| [Ollama 0.40.26](https://github.com/ollama/ollama/releases/tag/v0.40.26) | <span class="tool-rating" data-rating="3.5"><span class="tool-rating__stars" aria-hidden="true">★★★★★</span><span class="tool-rating__value">3.5/5</span></span> | [MIT](https://github.com/ollama/ollama/blob/v0.40.26/LICENSE) | Workstation trials and a few trusted users who switch models | The local API has no authentication. |

??? info faq-item "How each rating was computed"
    Each criterion contributes 0, 0.5 or 1 point under the
    [Blog rubric](index.md#how-i-rate-tools).

    | Project | Maintenance | Open edition | Maturity | Operations | Interoperability | Rating |
    | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
    | vLLM | 1 | 1 | 0.5 | 1 | 1 | 4.5 |
    | SGLang | 1 | 1 | 0.5 | 1 | 1 | 4.5 |
    | llama.cpp | 1 | 1 | 0.5 | 1 | 0.5 | 4 |
    | Ollama | 1 | 0.5 | 0.5 | 1 | 0.5 | 3.5 |

    - **Maintenance.** All four published a stable release in December
      2026 and had more than 400 commits in the previous 90 days.
    - **Open edition.** vLLM, SGLang and llama.cpp have no paid tier that
      gates serving features. None replaces a gateway for users and quotas.
      Ollama scores 0.5 because its
      [local API has no authentication](https://github.com/ollama/ollama/blob/v0.40.26/docs/api/authentication.mdx),
      while API keys and
      [team management](https://github.com/ollama/ollama/blob/v0.40.26/docs/teams.mdx)
      belong to the hosted ollama.com service.
    - **Maturity.** All four have more than 40,000 GitHub stars, but their
      public releases began in 2023 or 2024. That is under five years.
    - **Operations.** Each runs on one server without a database or a
      queue service. The state to protect is the model revision, the
      container image or binary and the launch configuration. Recovery means
      rebuilding from those.
    - **Interoperability.** vLLM and SGLang serve the OpenAI API from
      Hugging Face weights. llama.cpp needs GGUF and its server reference
      makes
      [no strong claim of OpenAI compatibility](https://github.com/ggml-org/llama.cpp/blob/v1.2.0/tools/server/README.md).
      Ollama supports
      [a subset of the OpenAI API](https://github.com/ollama/ollama/blob/v0.40.26/docs/api/openai-compatibility.mdx).

    **Versions below 1.0.** The vLLM governance page states that it
    [runs in production](https://github.com/vllm-project/vllm/blob/v0.36.0/docs/governance/process.md).
    Ollama publishes no production readiness statement in its repository
    or documentation. Its release is not marked as a pre-release, so the
    2.5 cap is not applied. If your adoption rule requires such a statement,
    treat 2.5 as its ceiling.

## Start with the workload

**What I use.** I run vLLM on a pre-production server with four H100 GPUs,
so I know it better than the other three. The scores come from the sources
above, not from that server.

- **Shared endpoint with many requests at once.** Start with vLLM and run
  SGLang through the same trial. Choose on your own results: model support,
  answer quality, latency at the target concurrency and behavior at
  saturation.
- **Workstation trial or a few trusted users.** Start with Ollama. It
  downloads, loads and unloads models for you.
- **[GGUF](../glossary.md#gguf) files, or a model that does not fit in GPU memory.** Use llama.cpp
  directly. It can keep part of a model in system memory, and you set
  slots and context yourself.

**Ollama and llama.cpp are not two independent engines.** Since
[pull request #16031](https://github.com/ollama/ollama/pull/16031), merged
on 2026-05-29, Ollama has run GGUF models on llama.cpp's `llama-server`.
Ollama 0.40.26 pins
[build b13665](https://github.com/ollama/ollama/blob/v0.40.26/LLAMA_CPP_VERSION).
Compare them on packaging, model management and request handling. If the
same GGUF file runs at a different speed, check the build and the launch
flags first.

## GPU memory: weights and KV cache

Weights have a fixed size. The [KV cache](../glossary.md#kv-cache) grows
with every token of every request in flight. Activations and other buffers
need room too.

Take an illustrative dense model with 32 billion parameters at 16 bits.
The weights alone are about **60 GiB**. With 32 layers, 8 key/value heads
of 128 dimensions and a 16-bit cache, each token adds 128 KiB:

| Requests in flight × tokens each | KV cache |
| :--- | ---: |
| 4 × 8,192 | 4 GiB |
| 32 × 8,192 | 32 GiB |
| 32 × 32,768 | 128 GiB |

This is arithmetic, not a sizing recommendation. Mixture of experts,
[hybrid attention](../glossary.md#hybrid-attention), a quantized cache and [shared prefixes](../glossary.md#prompt-caching)
change the numbers. The useful question is what each server
does at its limit.

| Server | What happens at the limit | Queue limit |
| :--- | :--- | :--- |
| vLLM | [Preempts requests and recomputes them](https://github.com/vllm-project/vllm/blob/v0.36.0/docs/configuration/optimization.md) when the cache has room. | [None by default](https://github.com/vllm-project/vllm/blob/v0.36.0/vllm/config/scheduler.py#L124-L135). `--max-num-queued-reqs` returns HTTP 503. |
| SGLang | [Retracts running requests](https://github.com/sgl-project/sglang/blob/v1.0.1/docs/docs/advanced_features/hyperparameter_tuning.mdx) when the cache pool is full. | [`--max-queued-requests`](https://github.com/sgl-project/sglang/blob/v1.0.1/docs/docs/advanced_features/server_arguments.mdx) is unset by default. |
| llama.cpp | Defers requests without a free slot. If a shared cache fills, it clears idle slots and shrinks the batch. If that is not enough, [every request in progress fails](https://github.com/ggml-org/llama.cpp/blob/v1.2.0/tools/server/server-context.cpp#L4705-L4745). | The server reference lists no queue limit option. |
| Ollama | Queues requests while it is busy. By default, when a chat exceeds the context, it [drops the oldest messages](https://github.com/ollama/ollama/blob/v0.40.26/server/prompt.go#L32-L34) and keeps the system messages and the latest one. | [512, then HTTP 503](https://github.com/ollama/ollama/blob/v0.40.26/docs/faq.mdx). |

The last row deserves a test. A truncated chat still gets an answer. System
instructions stay, but the answer may miss a document or a request from an
earlier turn.

## Concurrency and batching

All four can work on several requests in the same batch. Their defaults
differ:

- **vLLM** applies [continuous batching](../glossary.md#continuous-batching):
  [new requests join](https://github.com/vllm-project/vllm/blob/v0.36.0/README.md) while others are still generating.
- **SGLang** admits waiting requests while the batch runs. Its
  [tuning guide](https://github.com/sgl-project/sglang/blob/v1.0.1/docs/docs/advanced_features/hyperparameter_tuning.mdx)
  uses queued requests and cache usage to set how cautious admission is.
- **llama.cpp** uses
  [four slots and a shared cache](https://github.com/ggml-org/llama.cpp/blob/v1.2.0/tools/server/server.cpp#L153-L157)
  when you leave `-np` on automatic. Set `-np` yourself without
  `--kv-unified` and the context is
  [divided between slots](https://github.com/ggml-org/llama.cpp/blob/v1.2.0/src/llama-context.cpp#L443-L447):
  `-c 32768 -np 8` leaves 4,096 tokens for each request.
- **Ollama** processes
  [one request per model at a time](https://github.com/ollama/ollama/blob/v0.40.26/docs/faq.mdx)
  on GPUs other than Apple's, unless you raise `OLLAMA_NUM_PARALLEL`. The
  context allocation is multiplied by that number. With 48 GiB of GPU
  memory or more, the
  [default context](https://github.com/ollama/ollama/blob/v0.40.26/docs/context-length.mdx)
  is 256k tokens, so set both values together.

## Model format and quantization

| Server | What you load |
| :--- | :--- |
| vLLM | Hugging Face safetensors. GGUF support lives in a [plugin](https://github.com/vllm-project/vllm/blob/v0.36.0/docs/features/quantization/gguf.md) that the project calls highly experimental. |
| SGLang | Safetensors by default. It also has a [GGUF load format](https://github.com/sgl-project/sglang/blob/v1.0.1/docs/docs/advanced_features/server_arguments.mdx). |
| llama.cpp | [GGUF only](https://github.com/ggml-org/llama.cpp/blob/v1.2.0/docs/models.md), with scripts to convert other formats. |
| Ollama | GGUF on `llama-server`. Safetensors models use a [separate MLX engine](https://github.com/ollama/ollama/pull/16031), so treat them as a different test. |

[Quantization](../glossary.md#quantization) changes the model you deploy. A
4-bit GGUF file and a 4-bit safetensors checkpoint are different artifacts
with different errors. If one server runs 16-bit weights and another 4-bit
weights, the result measures quantization as much as the server. Compare
the answers on your own prompts before comparing tokens per second.

## Several GPUs in one server

[Tensor parallelism](../glossary.md#tensor-parallelism) splits each layer across GPUs. Each GPU then has more
room for cache, and the GPUs have to synchronize at every step. If the
model already fits on one GPU, independent replicas are the alternative.

- **vLLM** takes
  [`--tensor-parallel-size`](https://github.com/vllm-project/vllm/blob/v0.36.0/docs/serving/parallelism_scaling.md).
- **SGLang** takes `--tp`, `--dp` or both. Its documentation says data
  parallelism gives
  [better throughput when memory is enough](https://github.com/sgl-project/sglang/blob/v1.0.1/docs/docs/advanced_features/server_arguments.mdx).
- **llama.cpp** splits by layer by default. Its tensor split is
  [experimental](https://github.com/ggml-org/llama.cpp/blob/v1.2.0/docs/multi-gpu.md).
- **Ollama** keeps a model on
  [one GPU when it fits](https://github.com/ollama/ollama/blob/v0.40.26/docs/faq.mdx)
  and spreads it across all of them when it does not.

With four GPUs and a model that fits on two, I would compare one four-way
tensor-parallel instance with two two-way replicas.

## Drivers and CUDA at upgrade time

A new server release can require a new host driver. Containers carry the
CUDA libraries, but they use the driver of the host.

- **vLLM** published its last CUDA 12.9 binaries with 0.32.0. Later releases
  [need a driver that supports CUDA 13](https://github.com/vllm-project/vllm/blob/v0.36.0/docs/getting_started/installation/gpu.cuda.inc.md).
  Its images have a compatibility mode for some data center GPUs on older
  drivers.
- **SGLang** 1.0.1
  [requires CUDA 13](https://github.com/sgl-project/sglang/blob/v1.0.1/docs/docs/get-started/install.mdx).
  Version 0.5.19 was the last with CUDA 12.
- **llama.cpp** offers CUDA 12 and CUDA 13 server images. The project says
  its [GPU images are built but not otherwise tested in CI](https://github.com/ggml-org/llama.cpp/blob/v1.2.0/docs/docker.md).
- **Ollama** asks for
  [NVIDIA driver 550 or newer](https://github.com/ollama/ollama/blob/v0.40.26/docs/gpu.mdx),
  and 570 for some older GPUs.

Record the image digest, host driver, model revision and launch flags as
one release. Keep the previous set, and rehearse the return to it on a
spare GPU or host.

## Secure the endpoint

| Server | Listens on by default | Built-in key |
| :--- | :--- | :--- |
| vLLM | [All interfaces](https://github.com/vllm-project/vllm/blob/v0.36.0/vllm/entrypoints/launchers/launcher.py#L428) | `--api-key`, for [some path prefixes](https://github.com/vllm-project/vllm/blob/v0.36.0/docs/usage/security.md) |
| SGLang | [`127.0.0.1`](https://github.com/sgl-project/sglang/blob/v1.0.1/docs/docs/advanced_features/server_arguments.mdx) | `--api-key`; [health and metrics stay open](https://github.com/sgl-project/sglang/blob/v1.0.1/python/sglang/srt/utils/auth.py) |
| llama.cpp | [`127.0.0.1`](https://github.com/ggml-org/llama.cpp/blob/v1.2.0/common/common.h#L680) | `--api-key`, [one or several keys](https://github.com/ggml-org/llama.cpp/blob/v1.2.0/tools/server/README.md) |
| Ollama | [`127.0.0.1`](https://github.com/ollama/ollama/blob/v0.40.26/docs/faq.mdx) | None for the local API |

An API key is not multi-tenant access control. A shared key does not say
who sent a request, limit what they use or keep an audit trail. I would put
a gateway in front for that, expose only the routes clients need and block
direct access to the server port.

- With `--api-key`, vLLM still serves inference on `/invocations` without a
  key. Its
  [security guide](https://github.com/vllm-project/vllm/blob/v0.36.0/docs/usage/security.md)
  also warns that `torch.distributed` can listen on all interfaces, even on
  a single host. Use a firewall as well.
- The llama.cpp
  [security policy](https://github.com/ggml-org/llama.cpp/blob/v1.2.0/SECURITY.md)
  tells operators not to use `llama-server` functionality when the model has
  to be exposed to an untrusted network.
- The Ollama API can also
  [pull and delete models](https://github.com/ollama/ollama/blob/v0.40.26/server/routes.go#L2460-L2465).
  A signed-in server can send requests for `:cloud` models off your GPUs.
  For a private endpoint,
  [disable cloud features](https://github.com/ollama/ollama/blob/v0.40.26/docs/faq.mdx)
  with `OLLAMA_NO_CLOUD=1`.

## The chat interface is another layer

An inference server gives applications an API. People need a front end with
accounts and history: a separate choice, with its own data to protect and
back up. llama.cpp's server also has a
[built-in chat app](https://github.com/ggml-org/llama.cpp/blob/v1.2.0/tools/server/README.md), on by default.
The next two do not serve models, so they are not rated.

- **[Open WebUI](https://github.com/open-webui/open-webui)**
  [connects to OpenAI-compatible APIs](https://docs.openwebui.com/getting-started/quick-start/connect-a-provider/starting-with-openai-compatible),
  has [accounts and roles](https://docs.openwebui.com/features/authentication-access/) and stores
  [users and chats](https://docs.openwebui.com/tutorials/maintenance/backups/). Its
  [own license](https://github.com/open-webui/open-webui/blob/v0.14.3/LICENSE)
  is not OSI-approved: removing or altering the "Open WebUI" branding needs
  written permission or an enterprise license, unless there are at most
  50 end users in a rolling 30 days.
- **[LibreChat](https://github.com/LibreChat-AI/LibreChat)** is
  [MIT-licensed](https://github.com/LibreChat-AI/LibreChat/blob/main/LICENSE).
  It accepts
  [OpenAI-compatible endpoints](https://www.librechat.ai/docs/quick_start/custom_endpoints),
  requires [sign-in](https://www.librechat.ai/docs/features/authentication) and stores
  [users and conversations in MongoDB](https://www.librechat.ai/docs/local/docker).

## What to measure

Measure at the client, so that all four are judged the same way:

- **[Time to first token](../glossary.md#ttft).** How long the caller waits before anything
  appears, queue time included.
- **Inter-token latency.** The gap between tokens once the answer starts.
- **Throughput at a fixed concurrency.** Output tokens per second with the
  number of requests held constant.
- **Behavior at saturation.** Queue time, rejections, preemptions, errors
  and truncated inputs.

Report the median and [p95 or p99](../glossary.md#tail-latency). On the
server side, vLLM exports
[latency histograms](https://github.com/vllm-project/vllm/blob/v0.36.0/docs/design/metrics.md)
and SGLang does so with
[`--enable-metrics`](https://github.com/sgl-project/sglang/blob/v1.0.1/docs/docs/advanced_features/observability.mdx).
llama.cpp's
[`--metrics`](https://github.com/ggml-org/llama.cpp/blob/v1.2.0/tools/server/README.md)
reports throughput and deferred requests. Ollama has
[no Prometheus route](https://github.com/ollama/ollama/blob/v0.40.26/server/routes.go);
its native API returns
[durations per response](https://github.com/ollama/ollama/blob/v0.40.26/docs/api/usage.mdx).

## Version and operating notes

??? info faq-item "vLLM — plan for frequent upgrades"
    The project aims for a
    [regular release every two weeks](https://github.com/vllm-project/vllm/blob/v0.36.0/docs/contributing/release_process.md)
    and guarantees backward compatibility only for a limited number of minor
    releases. Read the
    [deprecation policy](https://github.com/vllm-project/vllm/blob/v0.36.0/docs/contributing/deprecation_policy.md)
    before you skip several versions.

    Dashboards can break too. I would include the metric names your alerts
    use in the upgrade check, next to the API requests your clients send.

??? info faq-item "SGLang — test the stack you will run"
    The [install guide](https://github.com/sgl-project/sglang/blob/v1.0.1/docs/docs/get-started/install.mdx)
    warns that the PyTorch build on PyPI uses CUDA 13.2, while SGLang is
    built and tested with 13.4. Use the tested container image or package
    index.

    A first launch can spend minutes downloading weights, compiling kernels
    and capturing CUDA graphs. Time a cold restart before you promise a
    recovery time. Keep `--admin-api-key` separate from the key your clients
    use.

??? info faq-item "llama.cpp — versions and router mode"
    llama.cpp now tags
    [semantic versions](https://github.com/ggml-org/llama.cpp/blob/v1.2.0/docs/release.md)
    next to its rolling `bNNNN` builds. The major number tracks breaking
    changes to the C API. Read the release notes for changes in server
    behavior.

    One `llama-server` can also load and route several models. The security
    policy does not recommend that router mode for untrusted environments.

??? info faq-item "Ollama — check what is loaded"
    Run `ollama ps` under load. It shows the
    [allocated context and the CPU/GPU split](https://github.com/ollama/ollama/blob/v0.40.26/docs/context-length.mdx).
    A model that spills to the CPU can change the result of a trial.

    By default an idle model is
    [unloaded after five minutes](https://github.com/ollama/ollama/blob/v0.40.26/docs/faq.mdx),
    so the next request pays the load time. Set `OLLAMA_KEEP_ALIVE` for a
    shared endpoint and record which model and quantization each name runs.

## Where TensorRT-LLM, TGI and Dynamo fit

- **TensorRT-LLM** is outside the table. The
  [license file of 1.3.0](https://github.com/NVIDIA/TensorRT-LLM/blob/v1.3.0/LICENSE)
  places several kernel directories under NVIDIA's proprietary software
  license, so the distribution is not entirely under an OSI-approved one.
- **Text Generation Inference** was
  [archived on 2026-03-21](https://github.com/huggingface/text-generation-inference).
  Its README points to vLLM, SGLang, llama.cpp or MLX. To migrate, replay a
  recorded set of requests and compare answers, stop sequences, tool calls
  and error codes before moving traffic.
- **NVIDIA Dynamo**
  [coordinates inference engines](https://github.com/ai-dynamo/dynamo/blob/v1.8.0/README.md)
  across GPUs and nodes. It is a different layer. Look at it when one server
  no longer holds the model or the load.

## A trial that can change the decision

Keep the model revision, GPUs, context length and sampling settings the same
for every candidate. Write the acceptance limits before the first run.

1. **Answers first.** Send the same prompts with temperature zero and check
   task results, tool calls and chat template handling. Speed does not help
   if the answers change.
2. **Your own prompts.** Use real input and output lengths and repeat shared
   system prompts at their real rate. One prompt repeated many times
   flatters the prefix cache.
3. **A concurrency sweep.** Run one request, the expected load, twice that
   load and then more until errors or latency limits appear.
   [GuideLLM](https://github.com/vllm-project/guidellm) can drive
   OpenAI-compatible endpoints.
4. **The limits.** Send long prompts that fill the cache and cancel clients
   mid-answer. Confirm that memory is released and that callers get an
   error they can act on.
5. **Restart and rollback.** Time a cold start. Upgrade, then return to the
   previous image, driver and flags.

## Follow the data

Keep the original weights and their checksums in
[object storage](object-storage.md) or another store you control. When the
endpoint answers from your documents, [vector databases](vector-databases.md)
cover the retrieval side. Use [observability](observability.md) to follow one
request from the gateway to the server, so that queue time is not mistaken
for model speed.
