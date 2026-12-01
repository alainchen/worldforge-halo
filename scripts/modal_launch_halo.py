"""Serverless Modal launcher for WorldForge-RL on official Halo 1.3.0 Hopper/Blackwell images.

Modeled verbatim after `whitecircle/halo` (`competition` branch) `human-docs/modal.md`.
Zero local GPU or Docker needed: uses Amazon ECR Public `halo:hopper-1.3.0` on Modal Volumes v2.

Prerequisites:
  uv tool install modal && modal setup
  modal secret create huggingface-secret HF_TOKEN=hf_...

Commands:
  # Stage 1 — Cold-Start SFT (1x H100, ~1 min):
  modal run scripts/modal_launch_halo.py::run_sft --model-id Qwen/Qwen3-4B-Instruct-2507

  # Stage 2 — Day-1 P0 Gate: 2-Turn Async Environmental GRPO (2x H100: GPU 0 vLLM, GPU 1 Halo Trainer):
  modal run scripts/modal_launch_halo.py::run_grpo --model-id /mnt/halo/checkpoints/worldforge-sft --max-steps 20
"""

from __future__ import annotations

import os
import subprocess
import time
from pathlib import Path

import modal

REPO_URL = "https://github.com/alainchen/worldforge-halo.git"
HALO_IMAGE = "public.ecr.aws/whitecircle/halo:hopper-1.3.0"

app = modal.App("worldforge-halo-rl")

image = (
    modal.Image.from_registry(HALO_IMAGE)
    .entrypoint([])
    .run_commands("pip install --upgrade 'typing_extensions>=4.14' 'aiohttp>=3.12'")
    .env(
        {
            "HALO_IN_CONTAINER": "1",
            "PYTHONPATH": "/mnt/halo/worldforge-halo/src:/workspace",
            "CUDA_DEVICE_MAX_CONNECTIONS": "1",
            "PYTORCH_CUDA_ALLOC_CONF": "expandable_segments:True",
            "HF_HOME": "/mnt/halo/hf",
            "HF_DATASETS_CACHE": "/mnt/halo/hf/datasets",
            "TMPDIR": "/mnt/halo/tmp",
            "HALO_DATA_ROOT": "/mnt/halo",
        }
    )
)

volume = modal.Volume.from_name("worldforge-halo-runs", create_if_missing=True, version=2)


def _sync_repo() -> Path:
    for sub in ("hf", "hf/datasets", "tmp", "checkpoints", "outputs"):
        (Path("/mnt/halo") / sub).mkdir(parents=True, exist_ok=True)
    wf_dir = Path("/mnt/halo/worldforge-halo")
    if wf_dir.exists():
        subprocess.run(["git", "-C", str(wf_dir), "pull", "--ff-only"], check=True)
    else:
        subprocess.run(["git", "clone", REPO_URL, str(wf_dir)], check=True)
    return wf_dir


@app.function(
    image=image,
    gpu="H100",
    volumes={"/mnt/halo": volume},
    secrets=[modal.Secret.from_name("huggingface-secret")],
    timeout=2 * 3600,
)
def run_sft(
    model_id: str = "Qwen/Qwen3-4B-Instruct-2507",
    epochs: float = 2.0,
    lr: float = 1.0e-4,
    output_name: str = "worldforge-sft-qwen3-4b",
) -> int:
    wf_dir = _sync_repo()
    out_dir = f"/mnt/halo/checkpoints/{output_name}"
    os.chdir("/workspace")
    cmd = [
        "python",
        "scripts/training/sft.py",
        str(wf_dir / "configs/halo_sft_coldstart.yaml"),
        f"--model_name_or_path={model_id}",
        f"--num_train_epochs={epochs}",
        f"--learning_rate={lr}",
        f"--output_dir={out_dir}",
        "--report_to=none",
    ]
    print("Launching Halo 1.3.0 SFT:", " ".join(cmd), flush=True)
    env = dict(os.environ)
    env["PYTHONPATH"] = f"{wf_dir / 'src'}:/workspace"
    rc = subprocess.run(cmd, env=env, cwd=str(wf_dir)).returncode
    volume.commit()
    return rc


@app.function(
    image=image,
    gpu="H100:2",
    volumes={"/mnt/halo": volume},
    secrets=[modal.Secret.from_name("huggingface-secret")],
    timeout=4 * 3600,
)
def run_grpo(
    model_id: str = "Qwen/Qwen3-4B-Instruct-2507",
    config_rel: str = "configs/halo_grpo_baseline_verified.yaml",
    max_steps: int = 20,
    output_name: str = "worldforge-grpo-run",
) -> int:
    """2x H100 Async GRPO: GPU 0 = dedicated vLLM rollout server, GPU 1 = Halo trainer."""
    wf_dir = _sync_repo()
    out_dir = f"/mnt/halo/checkpoints/{output_name}"
    env = dict(os.environ)
    env["PYTHONPATH"] = f"{wf_dir / 'src'}:/workspace"

    # 1. Start dedicated vLLM rollout server on GPU 0 (with --return-tokens-as-token-ids for Halo 1.3.0)
    vllm_env = dict(env, CUDA_VISIBLE_DEVICES="0")
    vllm_cmd = [
        "python",
        "-m",
        "vllm.entrypoints.openai.api_server",
        "--model",
        model_id,
        "--port",
        "8000",
        "--max-model-len",
        "4096",
        "--gpu-memory-utilization",
        "0.85",
        "--return-tokens-as-token-ids",
    ]
    print("Starting vLLM rollout server on GPU 0:", " ".join(vllm_cmd), flush=True)
    vllm_proc = subprocess.Popen(vllm_cmd, env=vllm_env)

    # Wait until vLLM /health responds
    import urllib.request

    ready = False
    for _ in range(120):
        try:
            with urllib.request.urlopen("http://localhost:8000/health", timeout=2) as resp:
                if resp.status == 200:
                    ready = True
                    break
        except Exception:
            time.sleep(2)
    if not ready:
        vllm_proc.terminate()
        raise RuntimeError("vLLM rollout server failed to become ready within 240s.")

    try:
        # 2. Launch Halo 1.3.0 DistributedAsyncEnvironmentalGRPOTrainer on GPU 1
        train_env = dict(env, CUDA_VISIBLE_DEVICES="1")
        train_cmd = [
            "torchrun",
            "--nproc_per_node=1",
            str(wf_dir / "scripts/train_worldforge_halo.py"),
            str(wf_dir / config_rel),
            f"--model_name_or_path={model_id}",
            f"--max_steps={max_steps}",
            f"--output_dir={out_dir}",
            "--report_to=none",
        ]
        print("Launching Halo 1.3.0 Async GRPO on GPU 1:", " ".join(train_cmd), flush=True)
        rc = subprocess.run(train_cmd, env=train_env, cwd=str(wf_dir)).returncode
        volume.commit()
        return rc
    finally:
        vllm_proc.terminate()
        vllm_proc.wait(timeout=15)
