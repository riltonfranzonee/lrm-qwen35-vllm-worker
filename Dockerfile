FROM nvidia/cuda:12.9.1-base-ubuntu22.04

ARG WORKER_VLLM_COMMIT=87d7365126fe59fde1561fca55f03dc5837043dc

ENV DEBIAN_FRONTEND=noninteractive \
    PATH="/root/.local/bin:$PATH" \
    BASE_PATH="/runpod-volume" \
    HF_DATASETS_CACHE="/runpod-volume/huggingface-cache/datasets" \
    HUGGINGFACE_HUB_CACHE="/runpod-volume/huggingface-cache/hub" \
    HF_HOME="/runpod-volume/huggingface-cache/hub" \
    HF_HUB_ENABLE_HF_TRANSFER=0 \
    RAY_METRICS_EXPORT_ENABLED=0 \
    RAY_DISABLE_USAGE_STATS=1 \
    TOKENIZERS_PARALLELISM=false \
    RAYON_NUM_THREADS=4 \
    PYTHONPATH="/:/opt/worker-vllm:/opt/worker-vllm/src"

RUN apt-get update -y \
    && apt-get install -y --no-install-recommends python3-pip curl git ca-certificates \
    && rm -rf /var/lib/apt/lists/* \
    && curl -LsSf https://astral.sh/uv/install.sh | sh \
    && ldconfig /usr/local/cuda-12.9/compat/

RUN git clone https://github.com/runpod-workers/worker-vllm.git /opt/worker-vllm \
    && cd /opt/worker-vllm \
    && git checkout "${WORKER_VLLM_COMMIT}" \
    && chmod +x /opt/worker-vllm/src/start.sh \
    && ln -s /opt/worker-vllm/src /src

RUN uv pip install --system "packaging>=24.2" \
    && uv pip install --system --pre "vllm[flashinfer]" \
        --index-url https://pypi.org/simple \
        --extra-index-url https://wheels.vllm.ai/nightly \
        --extra-index-url https://download.pytorch.org/whl/cu129 \
    && uv pip install --system -r /opt/worker-vllm/builder/requirements.txt \
    && uv pip install --system --force-reinstall git+https://github.com/huggingface/transformers.git

CMD ["/bin/bash", "/opt/worker-vllm/src/start.sh"]
