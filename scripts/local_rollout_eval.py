"""Local RTX 4090 / Linux GPU batched 2-turn rollout & Q2 diagnostic ablation runner.

Usage (from repo root):
  PYTHONPATH=src .venv/Scripts/python.exe scripts/local_rollout_eval.py --model Qwen/Qwen2.5-Coder-7B-Instruct --group-size 4 --load-in-4bit
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path

# Keep HuggingFace cache inside repo/D: drive by default so C: is never filled
DEFAULT_HF_CACHE = Path(__file__).resolve().parents[1] / ".hf_cache"
os.environ.setdefault("HF_HOME", str(DEFAULT_HF_CACHE))

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig

from worldforge.halo_env import WorldForgeHaloEnvironment, build_scenario_prompt
from worldforge.scenarios import SCENARIOS


def load_model(model_id: str, load_in_4bit: bool, adapter_path: str | None = None):
    print(
        f"Loading tokenizer & model: {model_id} (4bit={load_in_4bit}, adapter={adapter_path}, HF_HOME={os.environ['HF_HOME']})",
        flush=True,
    )
    tokenizer = AutoTokenizer.from_pretrained(model_id)
    tokenizer.padding_side = "left"
    if tokenizer.pad_token_id is None:
        tokenizer.pad_token_id = tokenizer.eos_token_id

    if load_in_4bit:
        compute_dtype = torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16
        bnb_cfg = BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_quant_type="nf4",
            bnb_4bit_compute_dtype=compute_dtype,
            bnb_4bit_use_double_quant=True,
        )
        model = AutoModelForCausalLM.from_pretrained(
            model_id,
            quantization_config=bnb_cfg,
            device_map={"": 0},
        )
    else:
        dtype = torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16
        model = AutoModelForCausalLM.from_pretrained(
            model_id,
            torch_dtype=dtype,
            device_map={"": 0},
        )
    if adapter_path:
        from peft import PeftModel

        model = PeftModel.from_pretrained(model, adapter_path)
    model.eval()
    vram_gb = torch.cuda.memory_allocated() / 1e9
    print(f"Loaded on {model.device} ({torch.cuda.get_device_name(0)}) | VRAM: {vram_gb:.2f} GB", flush=True)
    return tokenizer, model


def generate_batch(tokenizer, model, messages_list: list[list[dict[str, str]]], temperature: float, max_new_tokens: int):
    texts = [tokenizer.apply_chat_template(m, tokenize=False, add_generation_prompt=True) for m in messages_list]
    inputs = tokenizer(texts, return_tensors="pt", padding=True).to("cuda:0")
    in_len = inputs["input_ids"].shape[1]
    t0 = time.perf_counter()
    with torch.no_grad():
        out = model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            do_sample=(temperature > 0.0),
            temperature=temperature if temperature > 0.0 else None,
            top_p=0.95 if temperature > 0.0 else None,
            pad_token_id=tokenizer.pad_token_id,
        )
    dt = time.perf_counter() - t0
    replies = [tokenizer.decode(out[i][in_len:], skip_special_tokens=True) for i in range(len(texts))]
    return replies, dt


def run_mode(
    tokenizer,
    model,
    split: str,
    group_size: int,
    max_new_tokens: int,
    temperature: float,
    generic_feedback_only: bool,
) -> list[dict]:
    env = WorldForgeHaloEnvironment(max_turns=2, generic_feedback_only=generic_feedback_only)
    records = []
    total_t1_pass = 0
    total_t2_fix = 0
    total_samples = 0

    target_specs = [
        (sid, spec) for sid, spec in SCENARIOS.items() if split == "all" or spec.split == split
    ]

    for sid, spec in target_specs:
        prompt = build_scenario_prompt(spec)
        trajs = [env._reset_single(prompt, context={"scenario_id": sid}) for _ in range(group_size)]

        a1_list, dt1 = generate_batch(tokenizer, model, [t["messages"] for t in trajs], temperature, max_new_tokens)
        t1_pass = 0
        retry_indices = []
        for idx, (traj, a1) in enumerate(zip(trajs, a1_list)):
            out1 = env._step_single(traj, a1)
            if out1.done:
                t1_pass += 1
            else:
                retry_indices.append(idx)

        t2_fix = 0
        dt2 = 0.0
        if retry_indices:
            a2_list, dt2 = generate_batch(
                tokenizer, model, [trajs[i]["messages"] for i in retry_indices], temperature, max_new_tokens
            )
            for idx, a2 in zip(retry_indices, a2_list):
                out2 = env._step_single(trajs[idx], a2)
                if out2.info["passed_all"]:
                    t2_fix += 1

        group_rewards = []
        for g, traj in enumerate(trajs):
            grade = env._grade_episode(traj)
            last_res = traj["info"].get("last_result")
            passed = bool(last_res.passed_all) if last_res is not None else False
            group_rewards.append(grade.reward)
            records.append(
                {
                    "scenario_id": sid,
                    "sample_idx": g,
                    "generic_feedback_only": generic_feedback_only,
                    "passed": passed,
                    "reward": grade.reward,
                    "objective": grade.objective,
                    "shaping": grade.shaping,
                    "messages": traj["messages"],
                }
            )
        total_t1_pass += t1_pass
        total_t2_fix += t2_fix
        total_samples += group_size
        spread = max(group_rewards) - min(group_rewards)
        print(
            f"{sid:<30} | rewards={[round(r, 2) for r in group_rewards]} | spread={spread:.2f} "
            f"| T1={t1_pass}/{group_size} T2_fix={t2_fix} | {dt1 + dt2:.1f}s",
            flush=True,
        )

    final_pass = sum(1 for r in records if r["passed"])
    print(
        f"--> SUMMARY (generic={generic_feedback_only}): "
        f"T1={total_t1_pass}/{total_samples} ({100*total_t1_pass/max(1,total_samples):.1f}%) | "
        f"T2_fix={total_t2_fix} | Final={final_pass}/{total_samples} ({100*final_pass/max(1,total_samples):.1f}%)",
        flush=True,
    )
    return records


def main() -> int:
    parser = argparse.ArgumentParser(description="Local GPU 2-turn rollout & Q2 ablation runner")
    parser.add_argument("--model", default="Qwen/Qwen2.5-Coder-7B-Instruct")
    parser.add_argument("--adapter", default=None, help="Optional LoRA adapter directory (for SFT / GRPO eval)")
    parser.add_argument("--split", choices=["dev", "train", "test", "all"], default="dev")
    parser.add_argument("--group-size", type=int, default=4)
    parser.add_argument("--max-new-tokens", type=int, default=512)
    parser.add_argument("--temperature", type=float, default=0.8)
    parser.add_argument("--load-in-4bit", action="store_true", default=True)
    parser.add_argument("--no-4bit", dest="load_in_4bit", action="store_false")
    parser.add_argument("--output", default="outputs/local_rollouts.jsonl")
    args = parser.parse_args()

    if not torch.cuda.is_available():
        print("ERROR: CUDA GPU not available in this Python environment.", file=sys.stderr)
        return 1

    tokenizer, model = load_model(args.model, load_in_4bit=args.load_in_4bit, adapter_path=args.adapter)

    print(f"\n=== Mode A: Specific Simulator Diagnostics (split={args.split}) ===", flush=True)
    diag_records = run_mode(
        tokenizer, model, args.split, args.group_size, args.max_new_tokens, args.temperature, generic_feedback_only=False
    )

    print(f"\n=== Mode B: Generic Retry Ablation (Q2, split={args.split}) ===", flush=True)
    generic_records = run_mode(
        tokenizer, model, args.split, args.group_size, args.max_new_tokens, args.temperature, generic_feedback_only=True
    )

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8") as f:
        for row in diag_records + generic_records:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"\nSaved {len(diag_records) + len(generic_records)} rollouts to {out_path.resolve()}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
