"""Train-only Cold-Start LoRA/QLoRA SFT + Paired Base-vs-SFT Dev Evaluator.

Implements exact `train_on_last_assistant_only` loss masking (matching Halo 1.3.0's
`DistributedSFTTrainer`), so multi-turn repair examples condition on defective Turn-1
code and simulator diagnostics while computing cross-entropy loss EXCLUSIVELY on the
final verifier-passing `assistant` turn.

Strict zero-leakage guarantee:
  - Asserts every training example has `split == "train"` (S01-S04, T01-T14).
  - Evaluates ONLY on the 6 unseen `dev` scenarios (S05-S07, D08-D10).
  - Never touches the 8 sealed `test` scenarios (X01-X08).

Usage (Colab T4 / L4 / A100 or local RTX 4090):
  PYTHONPATH=src python scripts/train_coldstart_sft.py \
      --model Qwen/Qwen2.5-Coder-7B-Instruct \
      --dataset data/worldforge_sft_train.jsonl \
      --output-dir checkpoints/sft_coldstart_lora \
      --epochs 3 --eval-dev
"""

from __future__ import annotations

import argparse
import json
import math
import os
import random
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

os.environ.setdefault("HF_HOME", str(ROOT / ".hf_cache"))

import torch
from peft import LoraConfig, get_peft_model
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig, get_cosine_schedule_with_warmup

from worldforge.halo_env import WorldForgeHaloEnvironment, build_scenario_prompt
from worldforge.scenarios import SCENARIOS


def encode_last_assistant_only(
    tokenizer,
    messages: list[dict[str, str]],
    max_length: int,
) -> dict[str, list[int]] | None:
    """Tokenize chat messages and mask loss on everything except the final assistant turn."""
    if len(messages) < 2 or messages[-1]["role"] != "assistant":
        raise ValueError("SFT conversation must end with an assistant turn.")

    prefix_text = tokenizer.apply_chat_template(
        messages[:-1], tokenize=False, add_generation_prompt=True
    )
    full_text = tokenizer.apply_chat_template(
        messages, tokenize=False, add_generation_prompt=False
    )

    prefix_ids = tokenizer(prefix_text, add_special_tokens=False)["input_ids"]
    full_ids = tokenizer(full_text, add_special_tokens=False)["input_ids"]

    if len(full_ids) > max_length:
        return None  # Match Halo rule: drop over-length rows instead of corrupt mid-turn truncation

    prefix_len = min(len(prefix_ids), len(full_ids))
    labels = [-100] * prefix_len + full_ids[prefix_len:]
    if all(lbl == -100 for lbl in labels):
        return None

    return {
        "input_ids": full_ids,
        "attention_mask": [1] * len(full_ids),
        "labels": labels,
    }


def load_train_samples(dataset_path: Path, tokenizer, max_length: int) -> list[dict[str, list[int]]]:
    rows = [
        json.loads(line)
        for line in dataset_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    encoded: list[dict[str, list[int]]] = []
    dropped = 0
    for row in rows:
        split = row.get("split", "")
        sid = row.get("scenario_id", "?")
        if split != "train":
            raise RuntimeError(f"Zero-leakage violation: refusing non-train row '{sid}' (split={split}).")
        item = encode_last_assistant_only(tokenizer, row["messages"], max_length=max_length)
        if item is None:
            dropped += 1
        else:
            encoded.append(item)
    print(f"Prepared {len(encoded)} masked Train-only SFT sequences (dropped_over_len={dropped})", flush=True)
    return encoded


@torch.no_grad()
def evaluate_dev_split(
    tokenizer,
    model,
    label: str,
    max_new_tokens: int = 512,
    temperature: float = 0.0,
) -> dict:
    """Run deterministic 2-turn evaluation on all 6 unseen Dev scenarios (never touches sealed test)."""
    model.eval()
    orig_padding = tokenizer.padding_side
    tokenizer.padding_side = "left"

    env = WorldForgeHaloEnvironment(max_turns=2, generic_feedback_only=False)
    dev_specs = [spec for spec in SCENARIOS.values() if spec.split == "dev"]

    results = []
    t1_pass = 0
    t2_fix = 0
    order2_pass = 0
    order2_total = 0

    for spec in dev_specs:
        prompt = build_scenario_prompt(spec)
        traj = env._reset_single(prompt, context={"scenario_id": spec.scenario_id})
        turns_text: list[str] = []

        for turn_idx in range(2):
            text = tokenizer.apply_chat_template(
                traj["messages"], tokenize=False, add_generation_prompt=True
            )
            inputs = tokenizer(text, return_tensors="pt").to(model.device)
            in_len = inputs["input_ids"].shape[1]
            out = model.generate(
                **inputs,
                max_new_tokens=max_new_tokens,
                do_sample=(temperature > 0.0),
                temperature=temperature if temperature > 0.0 else None,
                top_p=0.95 if temperature > 0.0 else None,
                pad_token_id=tokenizer.pad_token_id,
            )
            reply = tokenizer.decode(out[0][in_len:], skip_special_tokens=True)
            turns_text.append(reply)
            outcome = env._step_single(traj, reply)
            if outcome.done:
                if turn_idx == 0:
                    t1_pass += 1
                elif outcome.info.get("passed_all"):
                    t2_fix += 1
                break

        grade = env._grade_episode(traj)
        last_res = traj["info"].get("last_result")
        passed = bool(last_res.passed_all) if last_res is not None else False
        is_order2 = "ecological" in spec.category
        if is_order2:
            order2_total += 1
            if passed:
                order2_pass += 1

        results.append(
            {
                "scenario_id": spec.scenario_id,
                "category": spec.category,
                "passed": passed,
                "reward": grade.reward,
                "objective": grade.objective,
                "turns_used": traj["info"].get("turns_used", 0),
                "turns": turns_text,
            }
        )
        status = "PASS" if passed else "FAIL"
        print(
            f"  [{label}] {spec.scenario_id:<32} | {status} | reward={grade.reward:.3f} | turns={len(turns_text)}",
            flush=True,
        )

    tokenizer.padding_side = orig_padding
    total = len(results)
    final_pass = sum(1 for r in results if r["passed"])
    mean_reward = sum(r["reward"] for r in results) / max(1, total)
    summary = {
        "label": label,
        "split": "dev",
        "num_scenarios": total,
        "t1_pass": t1_pass,
        "t2_fix": t2_fix,
        "final_pass": final_pass,
        "pass_rate": round(final_pass / max(1, total), 4),
        "order2_pass": order2_pass,
        "order2_total": order2_total,
        "mean_reward": round(mean_reward, 4),
        "results": results,
    }
    print(
        f"--> [{label} DEV SUMMARY] Pass={final_pass}/{total} ({100*summary['pass_rate']:.1f}%) "
        f"| T1={t1_pass} T2_fix={t2_fix} | Order-2={order2_pass}/{order2_total} | MeanReward={mean_reward:.3f}",
        flush=True,
    )
    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description="Train-only Cold-Start LoRA SFT + Paired Dev Eval")
    parser.add_argument("--model", default="Qwen/Qwen2.5-Coder-7B-Instruct")
    parser.add_argument("--dataset", default="data/worldforge_sft_train.jsonl")
    parser.add_argument("--output-dir", default="checkpoints/sft_coldstart_lora")
    parser.add_argument("--epochs", type=int, default=3)
    parser.add_argument("--lr", type=float, default=1.5e-4)
    parser.add_argument("--grad-accum", type=int, default=4)
    parser.add_argument("--max-length", type=int, default=2560)
    parser.add_argument("--lora-r", type=int, default=16)
    parser.add_argument("--lora-alpha", type=int, default=32)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--load-in-4bit", action="store_true", default=True)
    parser.add_argument("--no-4bit", dest="load_in_4bit", action="store_false")
    parser.add_argument("--eval-dev", action="store_true", default=True)
    parser.add_argument("--skip-eval-dev", dest="eval_dev", action="store_false")
    parser.add_argument("--skip-pre-eval", action="store_true", default=False, help="Skip Pre-SFT Base Dev eval when already logged")
    parser.add_argument("--eval-each-epoch", action="store_true", default=False, help="Save & evaluate Dev after every epoch to pick best ckpt_sft")
    parser.add_argument("--log-every", type=int, default=15, help="Print intra-epoch progress every N sequences")
    parser.add_argument("--eval-max-new-tokens", type=int, default=512)
    args = parser.parse_args()

    if not torch.cuda.is_available():
        print("ERROR: CUDA GPU required for LoRA SFT training.", file=sys.stderr)
        return 1

    random.seed(args.seed)
    torch.manual_seed(args.seed)
    sm_major, sm_minor = torch.cuda.get_device_capability(0)
    # Only enable bf16 on Ampere+ (SM >= 8.0); T4 (SM 7.5) uses fast native fp16 Tensor Cores
    use_bf16 = (sm_major >= 8) and torch.cuda.is_bf16_supported()
    compute_dtype = torch.bfloat16 if use_bf16 else torch.float16
    print(
        f"GPU: {torch.cuda.get_device_name(0)} (SM {sm_major}.{sm_minor}) | bf16={use_bf16} | 4bit={args.load_in_4bit} | model={args.model}",
        flush=True,
    )

    tokenizer = AutoTokenizer.from_pretrained(args.model)
    if tokenizer.pad_token_id is None:
        tokenizer.pad_token_id = tokenizer.eos_token_id

    samples = load_train_samples(Path(args.dataset), tokenizer, max_length=args.max_length)
    if not samples:
        print("ERROR: Zero valid SFT samples loaded.", file=sys.stderr)
        return 1

    if args.load_in_4bit:
        bnb_cfg = BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_quant_type="nf4",
            bnb_4bit_compute_dtype=compute_dtype,
            bnb_4bit_use_double_quant=True,
        )
        base_model = AutoModelForCausalLM.from_pretrained(
            args.model,
            quantization_config=bnb_cfg,
            torch_dtype=compute_dtype,
            device_map={"": 0},
        )
        # Lightweight k-bit prep without upcasting the 2.1 GB lm_head/embed_tokens to fp32 on 15GB T4
        for param in base_model.parameters():
            param.requires_grad = False
        base_model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
        base_model.enable_input_require_grads()
    else:
        base_model = AutoModelForCausalLM.from_pretrained(
            args.model,
            torch_dtype=compute_dtype,
            device_map={"": 0},
        )
        base_model.gradient_checkpointing_enable()

    base_model.config.use_cache = False

    lora_cfg = LoraConfig(
        r=args.lora_r,
        lora_alpha=args.lora_alpha,
        lora_dropout=0.05,
        bias="none",
        task_type="CAUSAL_LM",
        target_modules=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"],
    )
    model = get_peft_model(base_model, lora_cfg)
    # Keep trainable LoRA weights (~160 MB) in fp32 for stable fp16 GradScaler unscaling on T4
    for p in model.parameters():
        if p.requires_grad and p.dtype != torch.float32:
            p.data = p.data.to(torch.float32)
    model.print_trainable_parameters()

    # Optional: Paired Base Dev Evaluation BEFORE training (adapter disabled -> exact same weights!)
    base_dev_summary = None
    if args.eval_dev and not args.skip_pre_eval:
        print("\n=== Pre-SFT Paired Baseline on Unseen Dev Split (6 scenarios) ===", flush=True)
        model.config.use_cache = True
        with model.disable_adapter():
            base_dev_summary = evaluate_dev_split(
                tokenizer, model, label="BASE", max_new_tokens=args.eval_max_new_tokens, temperature=0.0
            )
        model.config.use_cache = False

    # Training Loop (batch size 1 with grad_accum -> zero padding waste, works comfortably on 15GB T4!)
    optimizer = torch.optim.AdamW(model.parameters(), lr=args.lr, weight_decay=0.01)
    total_opt_steps = max(1, math.ceil(len(samples) * args.epochs / args.grad_accum))
    warmup_steps = max(2, int(0.08 * total_opt_steps))
    scheduler = get_cosine_schedule_with_warmup(optimizer, warmup_steps, total_opt_steps)

    print(
        f"\n=== Cold-Start LoRA SFT ({args.epochs} epochs, {len(samples)} train seqs, "
        f"grad_accum={args.grad_accum}, opt_steps={total_opt_steps}, lr={args.lr}) ===",
        flush=True,
    )
    model.train()
    scaler = torch.amp.GradScaler("cuda", enabled=(not use_bf16))
    t_start = time.perf_counter()
    opt_step = 0
    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    epoch_eval_history: list[dict] = []

    for epoch in range(1, args.epochs + 1):
        model.train()
        model.config.use_cache = False
        order = list(range(len(samples)))
        random.shuffle(order)
        epoch_loss = 0.0
        optimizer.zero_grad(set_to_none=True)

        for step_idx, sample_idx in enumerate(order, start=1):
            item = samples[sample_idx]
            input_ids = torch.tensor([item["input_ids"]], dtype=torch.long, device=model.device)
            attention_mask = torch.tensor([item["attention_mask"]], dtype=torch.long, device=model.device)
            labels = torch.tensor([item["labels"]], dtype=torch.long, device=model.device)

            with torch.amp.autocast("cuda", dtype=compute_dtype):
                out = model(input_ids=input_ids, attention_mask=attention_mask, labels=labels)
                loss = out.loss / args.grad_accum

            scaler.scale(loss).backward()
            step_loss_val = float(out.loss.detach().cpu())
            epoch_loss += step_loss_val

            if step_idx % args.grad_accum == 0 or step_idx == len(order):
                scaler.unscale_(optimizer)
                torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
                scaler.step(optimizer)
                scaler.update()
                scheduler.step()
                optimizer.zero_grad(set_to_none=True)
                opt_step += 1

            if args.log_every > 0 and (step_idx % args.log_every == 0) and step_idx < len(order):
                elapsed = time.perf_counter() - t_start
                print(
                    f"  [Epoch {epoch}/{args.epochs} | seq {step_idx:>3}/{len(order)} | "
                    f"avg_loss={epoch_loss / step_idx:.4f} | lr={scheduler.get_last_lr()[0]:.2e} | {elapsed:.0f}s]",
                    flush=True,
                )

        avg_loss = epoch_loss / len(order)
        elapsed = time.perf_counter() - t_start
        print(
            f"Epoch {epoch}/{args.epochs} | opt_step={opt_step}/{total_opt_steps} "
            f"| mean_last_turn_loss={avg_loss:.4f} | lr={scheduler.get_last_lr()[0]:.2e} | {elapsed:.1f}s",
            flush=True,
        )

        if args.eval_each_epoch and epoch < args.epochs:
            ep_dir = out_dir / f"epoch_{epoch}"
            ep_dir.mkdir(parents=True, exist_ok=True)
            model.save_pretrained(ep_dir)
            if args.eval_dev:
                model.config.use_cache = True
                ep_summary = evaluate_dev_split(
                    tokenizer, model, label=f"SFT-EP{epoch}", max_new_tokens=args.eval_max_new_tokens, temperature=0.0
                )
                epoch_eval_history.append({"epoch": epoch, "train_loss": round(avg_loss, 4), "dev": ep_summary})

    model.save_pretrained(out_dir)
    tokenizer.save_pretrained(out_dir)
    print(f"\nSaved Cold-Start SFT LoRA adapter -> {out_dir.resolve()}", flush=True)

    # Paired Post-SFT Dev Evaluation
    if args.eval_dev:
        print("\n=== Post-SFT Paired Evaluation on Unseen Dev Split (6 scenarios) ===", flush=True)
        model.config.use_cache = True
        sft_dev_summary = evaluate_dev_split(
            tokenizer, model, label="SFT", max_new_tokens=args.eval_max_new_tokens, temperature=0.0
        )

        # Paired Win / Tie / Loss Comparison
        wins = ties = losses = 0
        if base_dev_summary is not None:
            for b_row, s_row in zip(base_dev_summary["results"], sft_dev_summary["results"]):
                if s_row["reward"] > b_row["reward"] + 1e-4:
                    wins += 1
                elif b_row["reward"] > s_row["reward"] + 1e-4:
                    losses += 1
                else:
                    ties += 1
            print(
                f"\n=== PAIRED DEV COMPARISON (Base -> SFT) ===\n"
                f"  Pass Rate  : {base_dev_summary['final_pass']}/{base_dev_summary['num_scenarios']} "
                f"-> {sft_dev_summary['final_pass']}/{sft_dev_summary['num_scenarios']}\n"
                f"  Order-2    : {base_dev_summary['order2_pass']}/{base_dev_summary['order2_total']} "
                f"-> {sft_dev_summary['order2_pass']}/{sft_dev_summary['order2_total']}\n"
                f"  Mean Reward: {base_dev_summary['mean_reward']:.3f} -> {sft_dev_summary['mean_reward']:.3f}\n"
                f"  Paired W/T/L: {wins}W / {ties}T / {losses}L",
                flush=True,
            )

        report_path = out_dir / "dev_paired_eval.json"
        report_path.write_text(
            json.dumps(
                {
                    "base": base_dev_summary,
                    "sft": sft_dev_summary,
                    "epoch_history": epoch_eval_history,
                    "paired_wtl": {"wins": wins, "ties": ties, "losses": losses},
                },
                indent=2,
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )
        # Export predictions in `worldforge eval --predictions` format for independent secret-free verification
        preds_path = out_dir / "sft_dev_predictions.jsonl"
        with preds_path.open("w", encoding="utf-8") as fh:
            for r in sft_dev_summary["results"]:
                fh.write(json.dumps({"scenario_id": r["scenario_id"], "turns": r["turns"]}, ensure_ascii=False) + "\n")
        print(f"Saved paired report -> {report_path.resolve()}", flush=True)
        print(f"Saved offline-verifiable predictions -> {preds_path.resolve()}", flush=True)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
