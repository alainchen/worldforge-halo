"""GPU batched 2-turn rollout, GRPO variance probe, & Q2 diagnostic ablation runner.

Works identically both outside Halo and inside `public.ecr.aws/whitecircle/halo:hopper-1.3.0`
(no `bitsandbytes` needed when `--no-4bit` is passed on H100/H200/A100/L4).
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path

DEFAULT_HF_CACHE = Path(__file__).resolve().parents[1] / ".hf_cache"
os.environ.setdefault("HF_HOME", str(DEFAULT_HF_CACHE))

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

from worldforge.halo_env import SYSTEM_PROMPT, build_scenario_prompt, compute_episode_reward
from worldforge.scenarios import HANDCRAFTED_SCENARIOS, SCENARIOS
from worldforge.verifier import RuleVerifier

# Strictly Train-only diverse exemplars for Few-Shot ICL baseline (zero Dev/Test leakage)
FEW_SHOT_TRAIN_IDS: tuple[str, ...] = (
    "S01_torch_goblin_courier",
    "T08_frozen_ford_supply_mule",
    "T14_bell_echo_herd_scatter",
)


def build_few_shot_prefix(num_shots: int) -> list[dict[str, str]]:
    if num_shots <= 0:
        return []
    msgs: list[dict[str, str]] = []
    for sid in FEW_SHOT_TRAIN_IDS[:num_shots]:
        spec = HANDCRAFTED_SCENARIOS[sid]
        assert spec.split == "train", f"Leakage blocked in few-shot prefix: {sid}"
        msgs.append({"role": "user", "content": build_scenario_prompt(spec)})
        msgs.append({"role": "assistant", "content": spec.reference_rule})
    return msgs


def load_model(model_id: str, load_in_4bit: bool, adapter_path: str | None = None):
    print(
        f"Loading tokenizer & model: {model_id} (4bit={load_in_4bit}, adapter={adapter_path}, HF_HOME={os.environ['HF_HOME']})",
        flush=True,
    )
    tokenizer = AutoTokenizer.from_pretrained(model_id)
    tokenizer.padding_side = "left"
    if tokenizer.pad_token_id is None:
        tokenizer.pad_token_id = tokenizer.eos_token_id

    use_bf16 = torch.cuda.is_available() and torch.cuda.get_device_capability(0)[0] >= 8
    compute_dtype = torch.bfloat16 if use_bf16 else torch.float16

    if load_in_4bit:
        from transformers import BitsAndBytesConfig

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
        model = AutoModelForCausalLM.from_pretrained(
            model_id,
            torch_dtype=compute_dtype,
            device_map={"": 0},
        )
    if adapter_path:
        from peft import PeftModel

        model = PeftModel.from_pretrained(model, adapter_path)
    model.eval()
    vram_gb = torch.cuda.memory_allocated() / 1e9
    print(f"Loaded on {model.device} ({torch.cuda.get_device_name(0)}) | dtype={compute_dtype} | VRAM: {vram_gb:.2f} GB", flush=True)
    return tokenizer, model


def generate_batch(tokenizer, model, messages_list: list[list[dict[str, str]]], temperature: float, max_new_tokens: int):
    texts = [tokenizer.apply_chat_template(m, tokenize=False, add_generation_prompt=True) for m in messages_list]
    inputs = tokenizer(texts, return_tensors="pt", padding=True).to("cuda:0")
    in_len = inputs["input_ids"].shape[1]
    t0 = time.perf_counter()
    with torch.no_grad():
        gen_kwargs = dict(
            **inputs,
            max_new_tokens=max_new_tokens,
            do_sample=(temperature > 0.0),
            pad_token_id=tokenizer.pad_token_id,
        )
        if temperature > 0.0:
            gen_kwargs["temperature"] = temperature
            gen_kwargs["top_p"] = 0.95
        out = model.generate(**gen_kwargs)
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
    seeds: tuple[int, ...] = (11, 29, 47),
    rng_seed: int = 42,
    few_shot: int = 0,
) -> tuple[list[dict], dict]:
    torch.manual_seed(rng_seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(rng_seed)
    verifier = RuleVerifier(seeds=seeds)
    shot_prefix = build_few_shot_prefix(few_shot)
    records = []
    total_t1_pass = 0
    total_t2_fix = 0
    total_samples = 0
    order2_pass = 0
    order2_total = 0

    target_specs = [
        (sid, spec) for sid, spec in SCENARIOS.items() if split == "all" or spec.split == split
    ]

    for sid, spec in target_specs:
        prompt = build_scenario_prompt(spec)
        is_eco = "ecological" in spec.category or "capstone" in spec.category
        trajs = [
            {
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    *shot_prefix,
                    {"role": "user", "content": prompt},
                ],
                "turns": [],
                "turns_used": 0,
                "last_result": None,
                "done": False,
            }
            for _ in range(group_size)
        ]

        a1_list, dt1 = generate_batch(tokenizer, model, [t["messages"] for t in trajs], temperature, max_new_tokens)
        t1_pass = 0
        retry_indices = []
        for idx, (traj, a1) in enumerate(zip(trajs, a1_list)):
            res1 = verifier.verify(spec, a1)
            fb1 = res1.format_feedback(generic_only=generic_feedback_only)
            traj["messages"].append({"role": "assistant", "content": a1})
            traj["turns"].append(a1)
            traj["turns_used"] = 1
            traj["last_result"] = res1
            if res1.passed_all:
                traj["done"] = True
                t1_pass += 1
            else:
                traj["messages"].append({"role": "user", "content": fb1})
                retry_indices.append(idx)

        t2_fix = 0
        dt2 = 0.0
        if retry_indices:
            a2_list, dt2 = generate_batch(
                tokenizer, model, [trajs[i]["messages"] for i in retry_indices], temperature, max_new_tokens
            )
            for idx, a2 in zip(retry_indices, a2_list):
                traj = trajs[idx]
                res2 = verifier.verify(spec, a2)
                traj["messages"].append({"role": "assistant", "content": a2})
                traj["turns"].append(a2)
                traj["turns_used"] = 2
                traj["last_result"] = res2
                traj["done"] = True
                if res2.passed_all:
                    t2_fix += 1

        group_rewards = []
        for g, traj in enumerate(trajs):
            last_res = traj["last_result"]
            assert last_res is not None
            rew = compute_episode_reward(last_res, turn_idx=traj["turns_used"], max_turns=2)
            passed = bool(last_res.passed_all)
            if is_eco:
                order2_total += 1
                if passed:
                    order2_pass += 1
            group_rewards.append(rew)
            records.append(
                {
                    "scenario_id": sid,
                    "sample_idx": g,
                    "generic_feedback_only": generic_feedback_only,
                    "passed": passed,
                    "reward": rew,
                    "turns_used": traj["turns_used"],
                    "turns": traj["turns"],
                    "messages": traj["messages"],
                }
            )
        total_t1_pass += t1_pass
        total_t2_fix += t2_fix
        total_samples += group_size
        spread = max(group_rewards) - min(group_rewards)
        print(
            f"{sid:<34} | rewards={[round(r, 3) for r in group_rewards]} | spread={spread:.3f} "
            f"| T1={t1_pass}/{group_size} T2_fix={t2_fix} | {dt1 + dt2:.1f}s",
            flush=True,
        )

    final_pass = sum(1 for r in records if r["passed"])
    mean_reward = round(sum(r["reward"] for r in records) / max(1, len(records)), 4)
    summary = {
        "split": split,
        "group_size": group_size,
        "temperature": temperature,
        "generic_feedback_only": generic_feedback_only,
        "total_samples": total_samples,
        "t1_pass": total_t1_pass,
        "t2_fix": total_t2_fix,
        "final_pass": final_pass,
        "pass_rate": round(final_pass / max(1, total_samples), 4),
        "order2_pass": order2_pass,
        "order2_total": order2_total,
        "mean_reward": mean_reward,
    }
    print(
        f"--> SUMMARY (generic={generic_feedback_only}): "
        f"Pass={final_pass}/{total_samples} ({100*summary['pass_rate']:.1f}%) | "
        f"T1={total_t1_pass} T2_fix={total_t2_fix} | Order-2={order2_pass}/{order2_total} | MeanReward={mean_reward:.3f}",
        flush=True,
    )
    return records, summary


def main() -> int:
    parser = argparse.ArgumentParser(description="GPU 2-turn rollout, GRPO variance probe & Q2 ablation runner")
    parser.add_argument("--model", default="Qwen/Qwen2.5-Coder-7B-Instruct")
    parser.add_argument("--adapter", default=None, help="Optional LoRA adapter directory (for SFT / GRPO eval)")
    parser.add_argument("--split", choices=["dev", "train", "test", "all"], default="dev")
    parser.add_argument("--group-size", type=int, default=4)
    parser.add_argument("--max-new-tokens", type=int, default=640)
    parser.add_argument("--temperature", type=float, default=0.8)
    parser.add_argument("--load-in-4bit", action="store_true", default=True)
    parser.add_argument("--no-4bit", dest="load_in_4bit", action="store_false")
    parser.add_argument("--skip-generic", action="store_true", help="Skip Mode B generic-feedback ablation")
    parser.add_argument("--only-generic", action="store_true", help="Run ONLY Mode B generic-feedback ablation")
    parser.add_argument("--few-shot", type=int, default=0, help="Prepend N Train-only ICL exemplars (0..3)")
    parser.add_argument("--output", default="outputs/local_rollouts.jsonl")
    parser.add_argument("--summary-json", default=None, help="Optional path to save compact JSON summary")
    args = parser.parse_args()

    if not torch.cuda.is_available():
        print("ERROR: CUDA GPU not available in this Python environment.", file=sys.stderr)
        return 1

    tokenizer, model = load_model(args.model, load_in_4bit=args.load_in_4bit, adapter_path=args.adapter)

    all_records: list[dict] = []
    summary_payload: dict = {
        "model": args.model,
        "adapter": args.adapter,
        "split": args.split,
        "few_shot": args.few_shot,
    }

    if not args.only_generic:
        print(
            f"\n=== Mode A: Specific Simulator Diagnostics (split={args.split}, temp={args.temperature}, G={args.group_size}, shots={args.few_shot}) ===",
            flush=True,
        )
        diag_records, diag_sum = run_mode(
            tokenizer,
            model,
            args.split,
            args.group_size,
            args.max_new_tokens,
            args.temperature,
            generic_feedback_only=False,
            few_shot=args.few_shot,
        )
        all_records.extend(diag_records)
        summary_payload["diagnostic"] = diag_sum

    if not args.skip_generic:
        print(
            f"\n=== Mode B: Generic Retry Ablation (Q2, split={args.split}, temp={args.temperature}, G={args.group_size}, shots={args.few_shot}) ===",
            flush=True,
        )
        gen_records, gen_sum = run_mode(
            tokenizer,
            model,
            args.split,
            args.group_size,
            args.max_new_tokens,
            args.temperature,
            generic_feedback_only=True,
            few_shot=args.few_shot,
        )
        all_records.extend(gen_records)
        summary_payload["generic"] = gen_sum

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8") as f:
        for row in all_records:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"\nSaved {len(all_records)} rollouts to {out_path.resolve()}", flush=True)

    if args.summary_json:
        sp = Path(args.summary_json)
        sp.parent.mkdir(parents=True, exist_ok=True)
        sp.write_text(json.dumps(summary_payload, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"Saved summary JSON to {sp.resolve()}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
