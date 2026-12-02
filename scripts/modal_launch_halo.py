"""Serverless Modal launcher for WorldForge-RL on official Halo 1.3.0 Hopper/Blackwell images.

Modeled verbatim after `whitecircle/halo` (`competition` branch) `human-docs/modal.md`.
Zero local GPU or Docker needed: uses Amazon ECR Public `halo:hopper-1.3.0` on Modal Volumes v2.

Prerequisites:
  uv tool install modal
  modal setup

Commands:
  # Stage 1 — Official Halo 1.3.0 Cold-Start SFT + Paired Unseen Dev Eval (1x H100, ~3 min, ~$0.20):
  modal run scripts/modal_launch_halo.py::run_sft --model-id Qwen/Qwen2.5-Coder-7B-Instruct --epochs 2

  # Evaluate any saved checkpoint on unseen Dev (greedy + temp=0.7 G=4 variance probe):
  modal run scripts/modal_launch_halo.py::run_dev_eval --model-id Qwen/Qwen2.5-Coder-7B-Instruct --adapter-name worldforge-sft-qwen25-7b
"""

from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

import modal

REPO_URL = "https://github.com/alainchen/worldforge-halo.git"
HALO_IMAGE = "public.ecr.aws/whitecircle/halo:hopper-1.3.0"

app = modal.App("worldforge-halo-rl")

image = (
    modal.Image.from_registry(HALO_IMAGE)
    .entrypoint([])
    .run_commands("pip install --upgrade 'typing_extensions>=4.14' 'aiohttp>=3.12' 'whitehalo==1.3.0'")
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
        subprocess.run(["git", "-C", str(wf_dir), "fetch", "origin", "main"], check=True)
        subprocess.run(["git", "-C", str(wf_dir), "reset", "--hard", "origin/main"], check=True)
    else:
        subprocess.run(["git", "clone", REPO_URL, str(wf_dir)], check=True)
    return wf_dir


def _run_eval_in_container(
    wf_dir: Path,
    model_id: str,
    adapter_dir: str | None,
    out_json: str,
    split: str = "dev",
    temperature: float = 0.0,
    num_samples: int = 1,
    generic_feedback: bool = False,
) -> dict:
    env = dict(os.environ)
    env["PYTHONPATH"] = f"{wf_dir / 'src'}:/workspace"
    out_jsonl = str(Path(out_json).with_suffix(".jsonl"))
    cmd = [
        "python",
        str(wf_dir / "scripts/local_rollout_eval.py"),
        "--model",
        model_id,
        "--split",
        split,
        "--temperature",
        str(temperature),
        "--group-size",
        str(num_samples),
        "--max-new-tokens",
        "640",
        "--no-4bit",
        "--output",
        out_jsonl,
        "--summary-json",
        out_json,
    ]
    if adapter_dir:
        cmd.extend(["--adapter", adapter_dir])
    if generic_feedback:
        cmd.append("--only-generic")
    else:
        cmd.append("--skip-generic")
    print("Running WorldForge Dev Eval:", " ".join(cmd), flush=True)
    subprocess.run(cmd, env=env, cwd=str(wf_dir), check=True)
    return json.loads(Path(out_json).read_text(encoding="utf-8"))


@app.function(
    image=image,
    gpu="H100",
    volumes={"/mnt/halo": volume},
    timeout=2 * 3600,
)
def run_sft(
    model_id: str = "Qwen/Qwen2.5-Coder-7B-Instruct",
    epochs: float = 2.0,
    lr: float = 1.2e-4,
    lora_r: int = 32,
    lora_alpha: int = 64,
    output_name: str = "worldforge-sft-qwen25-7b",
    eval_base: bool = True,
    eval_sft: bool = True,
    probe_variance: bool = True,
) -> dict:
    """Official Halo 1.3.0 DistributedSFTTrainer (last-turn-masked LoRA) + Paired Unseen Dev Eval on 1x H100."""
    wf_dir = _sync_repo()
    out_dir = f"/mnt/halo/checkpoints/{output_name}"
    eval_dir = Path(f"/mnt/halo/outputs/{output_name}")
    eval_dir.mkdir(parents=True, exist_ok=True)

    # Write a clean resolved Halo 1.3.0 YAML config pointing at our synced 428-row Train-only JSONL
    cfg_path = eval_dir / "halo_sft_resolved.yaml"
    cfg_path.write_text(
        f"""model_name_or_path: {model_id}
dataset:
  - {wf_dir / 'data/worldforge_sft_train.jsonl'}
conversation_field: messages
test_size: 0.05
train_on_completions_only: true
train_on_last_assistant_only: true
assistant_message_template: "<|im_start|>assistant\\n"
use_peft: true
lora_r: {lora_r}
lora_alpha: {lora_alpha}
lora_target_modules:
  - q_proj
  - k_proj
  - v_proj
  - o_proj
  - gate_proj
  - up_proj
  - down_proj
per_device_train_batch_size: 2
per_device_eval_batch_size: 2
gradient_accumulation_steps: 4
num_train_epochs: {epochs}
learning_rate: {lr}
lr_scheduler_type: cosine
warmup_steps: 0.08
gradient_checkpointing: true
gradient_checkpointing_kwargs:
  use_reentrant: false
max_length: 3072
packing: false
output_dir: {out_dir}
eval_strategy: epoch
save_strategy: epoch
save_total_limit: 2
save_only_model: true
logging_steps: 1
logging_first_step: true
report_to: none
""",
        encoding="utf-8",
    )

    env = dict(os.environ)
    env["PYTHONPATH"] = f"{wf_dir / 'src'}:/workspace"

    report: dict = {"model_id": model_id, "output_dir": out_dir, "epochs": epochs, "lr": lr}

    if eval_base:
        print("\n=== [1/4] Pre-SFT Base Evaluation on Unseen Unhinted Dev (6 scenarios) ===", flush=True)
        report["base_dev"] = _run_eval_in_container(
            wf_dir, model_id, adapter_dir=None, out_json=str(eval_dir / "base_dev.json"), temperature=0.0, num_samples=1
        )

    print("\n=== [2/4] Launching Official Halo 1.3.0 DistributedSFTTrainer on 1x H100 ===", flush=True)
    cmd = ["python", "/workspace/scripts/training/sft.py", str(cfg_path)]
    print("CMD:", " ".join(cmd), flush=True)
    subprocess.run(cmd, env=env, cwd="/workspace", check=True)
    volume.commit()

    # Resolve saved adapter dir (Halo saves final adapter at out_dir or latest checkpoint-* subdir)
    adapter_path = Path(out_dir)
    if not (adapter_path / "adapter_config.json").exists():
        ckpts = sorted(adapter_path.glob("checkpoint-*"), key=lambda p: int(p.name.split("-")[-1]))
        if ckpts:
            adapter_path = ckpts[-1]
    report["resolved_adapter"] = str(adapter_path)

    if eval_sft:
        print("\n=== [3/4] Post-Halo-SFT Greedy Evaluation on Unseen Unhinted Dev (6 scenarios) ===", flush=True)
        report["sft_dev"] = _run_eval_in_container(
            wf_dir,
            model_id,
            adapter_dir=str(adapter_path),
            out_json=str(eval_dir / "sft_dev_greedy.json"),
            temperature=0.0,
            num_samples=1,
        )

    if probe_variance:
        print("\n=== [4/4] GRPO Variance Probe (temp=0.7, G=4) on Unseen Unhinted Dev ===", flush=True)
        report["sft_dev_probe_g4"] = _run_eval_in_container(
            wf_dir,
            model_id,
            adapter_dir=str(adapter_path),
            out_json=str(eval_dir / "sft_dev_probe_g4.json"),
            temperature=0.7,
            num_samples=4,
        )

    summary_path = eval_dir / "paired_halo_sft_report.json"
    summary_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    volume.commit()
    print(f"\nSaved full Halo SFT report -> {summary_path}", flush=True)
    return report


@app.function(
    image=image,
    gpu="H100",
    volumes={"/mnt/halo": volume},
    timeout=3600,
)
def run_dev_eval(
    model_id: str = "Qwen/Qwen2.5-Coder-7B-Instruct",
    adapter_name: str = "",
    temperature: float = 0.0,
    num_samples: int = 1,
    generic_feedback: bool = False,
) -> dict:
    """Evaluate a base model or saved Modal Volume LoRA adapter on unseen Dev scenarios."""
    wf_dir = _sync_repo()
    adapter_dir = f"/mnt/halo/checkpoints/{adapter_name}" if adapter_name else None
    if adapter_dir and not (Path(adapter_dir) / "adapter_config.json").exists():
        ckpts = sorted(Path(adapter_dir).glob("checkpoint-*"), key=lambda p: int(p.name.split("-")[-1]))
        if ckpts:
            adapter_dir = str(ckpts[-1])
    tag = f"{adapter_name or 'base'}_t{temperature}_g{num_samples}{'_gen' if generic_feedback else ''}"
    out_json = f"/mnt/halo/outputs/eval_{tag}.json"
    res = _run_eval_in_container(
        wf_dir,
        model_id,
        adapter_dir=adapter_dir,
        out_json=out_json,
        temperature=temperature,
        num_samples=num_samples,
        generic_feedback=generic_feedback,
    )
    volume.commit()
    return res


@app.function(
    image=image,
    gpu="H100",
    volumes={"/mnt/halo": volume},
    timeout=3600,
)
def run_q2_ablation(
    model_id: str = "Qwen/Qwen2.5-Coder-7B-Instruct",
    adapter_name: str = "worldforge-sft-qwen25-7b-v2",
    split: str = "dev",
    group_size: int = 4,
    temperature: float = 0.7,
) -> dict:
    """Q2 Ablation: Specific Simulator Diagnostics vs Generic Retry on same H100 & adapter (greedy + G=4)."""
    wf_dir = _sync_repo()
    adapter_dir = f"/mnt/halo/checkpoints/{adapter_name}" if adapter_name else None
    if adapter_dir and not (Path(adapter_dir) / "adapter_config.json").exists():
        ckpts = sorted(Path(adapter_dir).glob("checkpoint-*"), key=lambda p: int(p.name.split("-")[-1]))
        if ckpts:
            adapter_dir = str(ckpts[-1])

    out_dir = Path(f"/mnt/halo/outputs/q2_ablation_{adapter_name or 'base'}")
    out_dir.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ)
    env["PYTHONPATH"] = f"{wf_dir / 'src'}:/workspace"

    results: dict = {"model_id": model_id, "adapter_dir": adapter_dir, "split": split}

    # 1. Greedy (temp=0.0, G=1) — runs BOTH Mode A (Diagnostic) and Mode B (Generic) in one model load
    greedy_sum = out_dir / "q2_greedy_summary.json"
    cmd_greedy = [
        "python",
        str(wf_dir / "scripts/local_rollout_eval.py"),
        "--model", model_id,
        "--split", split,
        "--temperature", "0.0",
        "--group-size", "1",
        "--max-new-tokens", "640",
        "--no-4bit",
        "--output", str(out_dir / "q2_greedy_rollouts.jsonl"),
        "--summary-json", str(greedy_sum),
    ]
    if adapter_dir:
        cmd_greedy.extend(["--adapter", adapter_dir])
    print("\n=== Q2 Ablation [1/2]: Greedy (temp=0.0, G=1) — Diagnostic vs Generic ===", flush=True)
    subprocess.run(cmd_greedy, env=env, cwd=str(wf_dir), check=True)
    results["greedy"] = json.loads(greedy_sum.read_text(encoding="utf-8"))

    # 2. Sampled (temp=0.7, G=4) — runs BOTH Mode A (Diagnostic) and Mode B (Generic) in one model load
    samp_sum = out_dir / f"q2_t{temperature}_g{group_size}_summary.json"
    cmd_samp = [
        "python",
        str(wf_dir / "scripts/local_rollout_eval.py"),
        "--model", model_id,
        "--split", split,
        "--temperature", str(temperature),
        "--group-size", str(group_size),
        "--max-new-tokens", "640",
        "--no-4bit",
        "--output", str(out_dir / f"q2_t{temperature}_g{group_size}_rollouts.jsonl"),
        "--summary-json", str(samp_sum),
    ]
    if adapter_dir:
        cmd_samp.extend(["--adapter", adapter_dir])
    print(f"\n=== Q2 Ablation [2/2]: Sampled (temp={temperature}, G={group_size}) — Diagnostic vs Generic ===", flush=True)
    subprocess.run(cmd_samp, env=env, cwd=str(wf_dir), check=True)
    results["sampled"] = json.loads(samp_sum.read_text(encoding="utf-8"))

    (out_dir / "q2_full_report.json").write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    volume.commit()
    return results
