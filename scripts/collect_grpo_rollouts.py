"""Batched 2-Turn Train-Only On-Policy Rollout Collector for Official Halo 1.3.0 Offline GRPO (DAPO).

Strictly reads ONLY `split == "train"` scenarios (146 scenarios: 18 handcrafted + 128 procedural;
hard assertion blocks any Dev/Test leakage) and exports Halo 1.3.0 `scripts/training/grpo/offline.py`
JSONL rows:
    {"prompt": [...messages...], "completions": [[{"role": "assistant", "content": ...}], ...], "rewards": [...]}

Collects BOTH:
  1. Turn-1 groups (G candidates per prompt, scored by 4-gate physics/counterfactual/Order-2 verifier)
  2. Turn-2 Diagnostic Self-Repair groups (branches failed Turn-1 drafts + pinpoint simulator diagnostics
     into G on-policy Turn-2 repair candidates, with an explicit anti-copy penalty `-0.10` when a Turn-2
     candidate copies the failing Turn-1 code verbatim).
"""

from __future__ import annotations

import argparse
import json
import os
import random
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

DEFAULT_HF_CACHE = ROOT / ".hf_cache"
os.environ.setdefault("HF_HOME", str(DEFAULT_HF_CACHE))

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

from worldforge.halo_env import SYSTEM_PROMPT, build_scenario_prompt, compute_episode_reward
from worldforge.sandbox_compiler import extract_code_block
from worldforge.scenarios import SCENARIOS, ScenarioSpec
from worldforge.verifier import RuleVerifier


def _normalize_code(text: str) -> str:
    return "\n".join(ln.rstrip() for ln in extract_code_block(text).strip().splitlines())


def _make_nearmiss_seed_draft(spec: ScenarioSpec, rng: random.Random) -> str:
    """Create a realistic Train-only Turn-1 near-miss draft so Turn-2 GRPO practices real repair."""
    ref = spec.reference_rule
    cands: list[str] = [spec.partial_rule]
    # Realistic near-miss: omit deal_damage line (exact failure mode observed on unseen combos!)
    if "api.deal_damage(" in ref:
        dropped = re.sub(r"[ \t]*api\.deal_damage\([^\n]*\)\n?", "", ref)
        if dropped != ref:
            cands.append(dropped)
    # Realistic near-miss: omit transform_zone line (Order-1 only shortcut)
    if "api.transform_zone(" in ref:
        dropped_z = re.sub(r"[ \t]*api\.transform_zone\([^\n]*\)\n?", "", ref)
        if dropped_z != ref:
            cands.append(dropped_z)
    return rng.choice(cands)


def load_policy(model_id: str, adapter_path: str | None = None):
    print(f"Loading policy for rollout collection: model={model_id}, adapter={adapter_path}", flush=True)
    tokenizer = AutoTokenizer.from_pretrained(model_id)
    tokenizer.padding_side = "left"
    if tokenizer.pad_token_id is None:
        tokenizer.pad_token_id = tokenizer.eos_token_id
    use_bf16 = torch.cuda.is_available() and torch.cuda.get_device_capability(0)[0] >= 8
    dtype = torch.bfloat16 if use_bf16 else torch.float16
    model = AutoModelForCausalLM.from_pretrained(model_id, torch_dtype=dtype, device_map={"": 0})
    if adapter_path:
        from peft import PeftModel

        model = PeftModel.from_pretrained(model, adapter_path)
        model = model.merge_and_unload()
    model.eval()
    vram_gb = torch.cuda.memory_allocated() / 1e9
    print(f"Loaded on {model.device} ({torch.cuda.get_device_name(0)}) | dtype={dtype} | VRAM={vram_gb:.2f} GB", flush=True)
    return tokenizer, model


def generate_batched(
    tokenizer,
    model,
    messages_batch: list[list[dict[str, str]]],
    temperature: float,
    top_p: float,
    max_new_tokens: int,
    chunk_size: int = 16,
) -> list[str]:
    outputs: list[str] = []
    for start in range(0, len(messages_batch), chunk_size):
        sub = messages_batch[start : start + chunk_size]
        texts = [tokenizer.apply_chat_template(m, tokenize=False, add_generation_prompt=True) for m in sub]
        inputs = tokenizer(texts, return_tensors="pt", padding=True).to("cuda:0")
        in_len = inputs["input_ids"].shape[1]
        with torch.no_grad():
            out = model.generate(
                **inputs,
                max_new_tokens=max_new_tokens,
                do_sample=True,
                temperature=temperature,
                top_p=top_p,
                pad_token_id=tokenizer.pad_token_id,
            )
        for i in range(len(sub)):
            outputs.append(tokenizer.decode(out[i][in_len:], skip_special_tokens=True))
    return outputs


def collect_offline_grpo_dataset(
    model_id: str,
    adapter_path: str | None,
    output_path: Path,
    group_size: int = 4,
    temperature: float = 0.85,
    top_p: float = 0.95,
    max_new_tokens: int = 640,
    batch_size: int = 16,
    min_spread: float = 0.02,
    copy_penalty: float = 0.10,
    nearmiss_fraction: float = 0.45,
    seed: int = 42,
    seeds: tuple[int, ...] = (11, 29, 47),
) -> dict:
    rng = random.Random(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)

    train_specs = [spec for spec in SCENARIOS.values() if spec.split == "train"]
    for sp in train_specs:
        assert sp.split == "train", f"Leakage blocked: {sp.scenario_id} has split={sp.split}"

    verifier = RuleVerifier(seeds=seeds)
    tokenizer, model = load_policy(model_id, adapter_path=adapter_path)

    t0 = time.perf_counter()

    # --- Phase 1: Collect G on-policy Turn-1 completions across all 146 Train scenarios ---
    t1_prompts_flat: list[list[dict[str, str]]] = []
    t1_meta: list[tuple[ScenarioSpec, list[dict[str, str]]]] = []
    for spec in train_specs:
        base_prompt = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": build_scenario_prompt(spec)},
        ]
        t1_meta.append((spec, base_prompt))
        for _ in range(group_size):
            t1_prompts_flat.append(base_prompt)

    print(
        f"[Phase 1] Sampling Turn-1 rollouts: {len(train_specs)} train scenarios x G={group_size} = {len(t1_prompts_flat)} gens...",
        flush=True,
    )
    t1_texts = generate_batched(
        tokenizer, model, t1_prompts_flat, temperature, top_p, max_new_tokens, chunk_size=batch_size
    )

    grpo_rows: list[dict] = []
    t2_seeds: list[tuple[ScenarioSpec, list[dict[str, str]], str]] = []  # (spec, t2_prompt_msgs, norm_t1_code)
    t1_groups_kept = 0
    t1_total_pass = 0
    t1_all_rewards: list[float] = []

    for s_idx, (spec, base_prompt) in enumerate(t1_meta):
        comps = t1_texts[s_idx * group_size : (s_idx + 1) * group_size]
        rewards: list[float] = []
        failed_candidates: list[tuple[float, str, str]] = []  # (reward, raw_text, feedback)
        for comp in comps:
            res = verifier.verify(spec, comp)
            rew = compute_episode_reward(res, turn_idx=1, max_turns=2)
            rewards.append(float(rew))
            t1_all_rewards.append(float(rew))
            if res.passed_all:
                t1_total_pass += 1
            else:
                failed_candidates.append((float(rew), comp, res.format_feedback(generic_only=False)))

        spread = max(rewards) - min(rewards)
        if spread >= min_spread:
            grpo_rows.append(
                {
                    "prompt": base_prompt,
                    "completions": [[{"role": "assistant", "content": c}] for c in comps],
                    "rewards": rewards,
                }
            )
            t1_groups_kept += 1

        # Select 1 failed Turn-1 trajectory to branch into G Turn-2 diagnostic self-repair candidates
        if failed_candidates:
            # Prefer highest-reward failing draft (near-misses yield richest Turn-2 repair signal!)
            failed_candidates.sort(key=lambda x: x[0], reverse=True)
            _, chosen_t1, chosen_fb = failed_candidates[0]
            t2_prompt = base_prompt + [
                {"role": "assistant", "content": chosen_t1},
                {"role": "user", "content": chosen_fb},
            ]
            t2_seeds.append((spec, t2_prompt, _normalize_code(chosen_t1)))
        elif rng.random() < nearmiss_fraction:
            # Even when Turn-1 passed 4/4, practice Turn-2 repair from a Train-only near-miss draft
            nm_draft = _make_nearmiss_seed_draft(spec, rng)
            nm_res = verifier.verify(spec, nm_draft)
            if not nm_res.passed_all:
                t2_prompt = base_prompt + [
                    {"role": "assistant", "content": nm_draft},
                    {"role": "user", "content": nm_res.format_feedback(generic_only=False)},
                ]
                t2_seeds.append((spec, t2_prompt, _normalize_code(nm_draft)))

    t1_dt = time.perf_counter() - t0
    print(
        f"[Phase 1 Done | {t1_dt:.1f}s] T1 Pass={t1_total_pass}/{len(t1_all_rewards)} "
        f"({100*t1_total_pass/max(1,len(t1_all_rewards)):.1f}%) | MeanR={sum(t1_all_rewards)/max(1,len(t1_all_rewards)):.3f} | "
        f"Kept T1 groups={t1_groups_kept}/{len(train_specs)} | Queued T2 repair branches={len(t2_seeds)}",
        flush=True,
    )

    # --- Phase 2: Collect G on-policy Turn-2 diagnostic repair completions ---
    t2_prompts_flat: list[list[dict[str, str]]] = []
    for _, t2_prompt, _ in t2_seeds:
        for _ in range(group_size):
            t2_prompts_flat.append(t2_prompt)

    print(
        f"[Phase 2] Sampling Turn-2 repair rollouts: {len(t2_seeds)} failed branches x G={group_size} = {len(t2_prompts_flat)} gens...",
        flush=True,
    )
    t2_t0 = time.perf_counter()
    t2_texts = generate_batched(
        tokenizer, model, t2_prompts_flat, temperature, top_p, max_new_tokens, chunk_size=batch_size
    )

    t2_groups_kept = 0
    t2_fixed = 0
    t2_copy_penalized = 0
    t2_all_rewards: list[float] = []

    for b_idx, (spec, t2_prompt, norm_t1) in enumerate(t2_seeds):
        comps = t2_texts[b_idx * group_size : (b_idx + 1) * group_size]
        rewards = []
        for comp in comps:
            res = verifier.verify(spec, comp)
            rew = float(compute_episode_reward(res, turn_idx=2, max_turns=2))
            if res.passed_all:
                t2_fixed += 1
            elif _normalize_code(comp) == norm_t1:
                rew = round(max(0.0, rew - copy_penalty), 4)
                t2_copy_penalized += 1
            rewards.append(rew)
            t2_all_rewards.append(rew)

        spread = max(rewards) - min(rewards)
        if spread >= min_spread:
            grpo_rows.append(
                {
                    "prompt": t2_prompt,
                    "completions": [[{"role": "assistant", "content": c}] for c in comps],
                    "rewards": rewards,
                }
            )
            t2_groups_kept += 1

    # Shuffle combined Turn-1 + Turn-2 GRPO groups deterministically
    rng.shuffle(grpo_rows)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as fh:
        for row in grpo_rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")

    t2_dt = time.perf_counter() - t2_t0
    total_dt = time.perf_counter() - t0
    stats = {
        "train_scenarios": len(train_specs),
        "group_size": group_size,
        "temperature": temperature,
        "t1_pass_rate": round(t1_total_pass / max(1, len(t1_all_rewards)), 4),
        "t1_mean_reward": round(sum(t1_all_rewards) / max(1, len(t1_all_rewards)), 4),
        "t1_groups_kept": t1_groups_kept,
        "t2_branches": len(t2_seeds),
        "t2_repair_rate": round(t2_fixed / max(1, len(t2_all_rewards)), 4),
        "t2_copy_penalized": t2_copy_penalized,
        "t2_groups_kept": t2_groups_kept,
        "total_grpo_groups": len(grpo_rows),
        "total_completions_in_dataset": len(grpo_rows) * group_size,
        "elapsed_s": round(total_dt, 1),
        "output_path": str(output_path),
    }
    print(
        f"[Phase 2 Done | {t2_dt:.1f}s] T2 Fix={t2_fixed}/{len(t2_all_rewards)} ({100*stats['t2_repair_rate']:.1f}%) | "
        f"CopyPenalized={t2_copy_penalized} | Kept T2 groups={t2_groups_kept}/{len(t2_seeds)}\n"
        f"--> Exported {len(grpo_rows)} non-degenerate Halo Offline GRPO groups ({len(grpo_rows)*group_size} completions) -> {output_path}",
        flush=True,
    )
    return stats


def main() -> int:
    parser = argparse.ArgumentParser(description="Collect 2-Turn Train-only Rollouts for Halo 1.3.0 Offline GRPO.")
    parser.add_argument("--model", required=True, help="Base or merged HuggingFace model path")
    parser.add_argument("--adapter", default=None, help="Optional LoRA adapter to merge before sampling")
    parser.add_argument("--output", required=True, help="Output Halo offline_grpo JSONL path")
    parser.add_argument("--stats-json", default=None, help="Optional JSON path for rollout stats")
    parser.add_argument("--group-size", type=int, default=4)
    parser.add_argument("--temperature", type=float, default=0.85)
    parser.add_argument("--top-p", type=float, default=0.95)
    parser.add_argument("--max-new-tokens", type=int, default=640)
    parser.add_argument("--batch-size", type=int, default=16)
    parser.add_argument("--min-spread", type=float, default=0.02)
    parser.add_argument("--copy-penalty", type=float, default=0.10)
    parser.add_argument("--nearmiss-fraction", type=float, default=0.45)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    stats = collect_offline_grpo_dataset(
        model_id=args.model,
        adapter_path=args.adapter,
        output_path=Path(args.output),
        group_size=args.group_size,
        temperature=args.temperature,
        top_p=args.top_p,
        max_new_tokens=args.max_new_tokens,
        batch_size=args.batch_size,
        min_spread=args.min_spread,
        copy_penalty=args.copy_penalty,
        nearmiss_fraction=args.nearmiss_fraction,
        seed=args.seed,
    )
    if args.stats_json:
        sp = Path(args.stats_json)
        sp.parent.mkdir(parents=True, exist_ok=True)
        sp.write_text(json.dumps(stats, indent=2, ensure_ascii=False), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
