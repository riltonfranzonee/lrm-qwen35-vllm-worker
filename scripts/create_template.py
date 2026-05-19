from __future__ import annotations

import argparse
import json
import os
import subprocess


DEFAULT_ENV = {
    "MODEL_NAME": "Qwen/Qwen3.5-9B",
    "OPENAI_SERVED_MODEL_NAME_OVERRIDE": "qwen3.5-9b",
    "DTYPE": "bfloat16",
    "MAX_MODEL_LEN": "32768",
    "LANGUAGE_MODEL_ONLY": "true",
    "REASONING_PARSER": "qwen3",
    "MAX_NUM_SEQS": "32",
    "MAX_CONCURRENCY": "100",
    "ENABLE_PREFIX_CACHING": "true",
    "GPU_MEMORY_UTILIZATION": "0.90",
}


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a RunPod serverless template for Qwen3.5.")
    parser.add_argument("--image", required=True, help="Pushed Docker image, e.g. user/lrm-qwen35-vllm-worker:tag")
    parser.add_argument("--name", default="lrm-qwen35-vllm-nightly")
    parser.add_argument("--runpodctl", default=os.getenv("RUNPODCTL", "/tmp/runpodctl"))
    args = parser.parse_args()

    command = [
        args.runpodctl,
        "template",
        "create",
        "--serverless",
        "--name",
        args.name,
        "--image",
        args.image,
        "--container-disk-in-gb",
        "150",
        "--env",
        json.dumps(DEFAULT_ENV, separators=(",", ":")),
        "--readme",
        "Qwen3.5 text-only vLLM nightly worker for legal reward modeling.",
        "--output",
        "json",
    ]
    subprocess.run(command, check=True)


if __name__ == "__main__":
    main()
