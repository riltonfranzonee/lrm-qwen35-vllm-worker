# Qwen3.5 RunPod Worker

Custom RunPod serverless worker for `Qwen/Qwen3.5-9B`.

Why this exists: the stock RunPod vLLM/SGLang hub workers start but hang or fail for
`Qwen3_5ForConditionalGeneration`. Qwen's model card recommends current vLLM and
`--language-model-only` for text-only serving. This worker keeps RunPod's official
`worker-vllm` handler, but installs vLLM nightly and Transformers from main.

## Build

Preferred path: run the `Build Qwen3.5 RunPod worker` GitHub Action. It pushes:

```text
ghcr.io/oxai/legal-reward-modelling/qwen35-vllm-worker:qwen35-nightly
```

Local build is possible, but slow on Apple Silicon because RunPod needs a Linux
amd64 CUDA image.

Build for RunPod's Linux workers:

```bash
docker build --platform linux/amd64 \
  -t <registry>/lrm-qwen35-vllm-worker:qwen35-nightly \
  infra/runpod/qwen35-vllm-worker
```

Push the image:

```bash
docker push <registry>/lrm-qwen35-vllm-worker:qwen35-nightly
```

## Create RunPod template

```bash
uv run python infra/runpod/qwen35-vllm-worker/scripts/create_template.py \
  --image <registry>/lrm-qwen35-vllm-worker:qwen35-nightly
```

## Create Qwen endpoint

```bash
uv run python infra/runpod/qwen35-vllm-worker/scripts/create_endpoint.py \
  --template-id <template-id>
```

The endpoint is configured to serve the model as `qwen3.5-9b`, so the pipeline can
keep using:

```text
runpod/qwen3.5-9b
```

## Key environment

The endpoint sets:

```text
MODEL_NAME=Qwen/Qwen3.5-9B
OPENAI_SERVED_MODEL_NAME_OVERRIDE=qwen3.5-9b
LANGUAGE_MODEL_ONLY=true
REASONING_PARSER=qwen3
MAX_MODEL_LEN=32768
MAX_CONCURRENCY=100
```
