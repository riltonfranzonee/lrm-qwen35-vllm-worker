from __future__ import annotations

import argparse
import os
import subprocess


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a RunPod Qwen3.5 endpoint from a custom template.")
    parser.add_argument("--template-id", required=True)
    parser.add_argument("--name", default="lrm-paper-qwen3.5-9b")
    parser.add_argument("--gpu-id", default="ADA_80_PRO")
    parser.add_argument("--workers-max", type=int, default=2)
    parser.add_argument("--runpodctl", default=os.getenv("RUNPODCTL", "/tmp/runpodctl"))
    args = parser.parse_args()

    command = [
        args.runpodctl,
        "serverless",
        "create",
        "--template-id",
        args.template_id,
        "--name",
        args.name,
        "--gpu-id",
        args.gpu_id,
        "--gpu-count",
        "1",
        "--workers-min",
        "0",
        "--workers-max",
        str(args.workers_max),
        "--idle-timeout",
        "300",
        "--execution-timeout",
        "900",
        "--scale-by",
        "requests",
        "--scale-threshold",
        "10",
        "--output",
        "json",
    ]
    subprocess.run(command, check=True)


if __name__ == "__main__":
    main()
