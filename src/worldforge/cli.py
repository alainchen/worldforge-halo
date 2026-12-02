"""Command-line interface for WorldForge-RL local verification, reward calibration, and secret-free offline eval."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from worldforge.halo_env import (
    WorldForgeHaloEnvironment,
    WorldForgeRLEnvironment,
    compute_episode_reward,
    export_halo_jsonl,
)
from worldforge.scenarios import HANDCRAFTED_SCENARIOS, SCENARIOS
from worldforge.verifier import RuleVerifier

EMPTY_NOOP_RULE = "```python\ndef on_tick(api):\n    pass\n```"


def cmd_demo() -> int:
    """Run a 2-turn demonstration showing unclipped turn-efficiency reward & temporal causal diagnostics."""
    print("=" * 76)
    print("WorldForge-RL: Physics- & Balance-Verified Open-Rule Runtime Compiler")
    print("=" * 76)
    env = WorldForgeRLEnvironment(max_turns=2)
    scenario_id = "S02_frost_puddle_charge"
    spec = SCENARIOS[scenario_id]
    env.reset(scenario_id)

    print(f"\nScenario: {spec.title}")
    print(f"Player Intent: {spec.player_intent}\n")

    print("--- Turn 1: Buggy Shortcut Attempt (ignores collision order & single-factor counterfactuals) ---")
    fb1, r1, done1, _ = env.step(spec.naive_buggy_rule)
    print(fb1)
    print(f"-> Turn 1 graded_reward={r1:.3f}, done={done1}\n")

    print("--- Turn 2: Simulator-Guided Refined Rule (passes 4 gates on final turn -> 0.900 vs Turn-1 1.000) ---")
    fb2, r2, done2, _ = env.step(spec.reference_rule)
    print(fb2)
    print(f"-> Turn 2 final_reward={r2:.3f}, done={done2}\n")
    return 0 if done2 and r2 >= 0.899 else 1


def cmd_calibrate_rewards(handcrafted_only: bool = False) -> int:
    """Calibrate reward ordering: empty < partial < Turn-2 pass (0.900) < Turn-1 pass (1.000)."""
    verifier = RuleVerifier()
    all_ok = True
    target_map = HANDCRAFTED_SCENARIOS if handcrafted_only else SCENARIOS
    print(
        f"{'Scenario':<38} | {'Empty':>6} | {'Buggy':>6} | {'Partial':>7} | {'T2-Pass':>7} | {'T1-Pass':>7} | Order"
    )
    print("-" * 96)
    for sid, spec in target_map.items():
        r_empty = compute_episode_reward(verifier.verify(spec, EMPTY_NOOP_RULE), turn_idx=1, max_turns=2)
        r_buggy = compute_episode_reward(verifier.verify(spec, spec.naive_buggy_rule), turn_idx=1, max_turns=2)
        r_part = compute_episode_reward(verifier.verify(spec, spec.partial_rule), turn_idx=1, max_turns=2)
        ref_res = verifier.verify(spec, spec.reference_rule)
        r_t2 = compute_episode_reward(ref_res, turn_idx=2, max_turns=2)
        r_t1 = compute_episode_reward(ref_res, turn_idx=1, max_turns=2)

        ordered = (r_empty < r_part < r_t2 < r_t1) and (r_buggy < r_t2) and ref_res.passed_all
        all_ok = all_ok and ordered
        status = "OK" if ordered else "FAIL"
        print(
            f"{sid:<38} | {r_empty:>6.3f} | {r_buggy:>6.3f} | {r_part:>7.3f} | {r_t2:>7.3f} | {r_t1:>7.3f} | {status}"
        )
    print(f"\nCalibrated {len(target_map)} scenarios | all_ok={all_ok}")
    return 0 if all_ok else 1


def cmd_eval(
    predictions_path: str | None,
    preset: str | None,
    split: str,
    seeds: tuple[int, ...],
    output_json: str | None,
) -> int:
    """Secret-free deterministic offline evaluator (no White Circle / Modal private tokens required)."""
    preds: dict[str, list[str]] = {}
    if predictions_path:
        raw_lines = Path(predictions_path).read_text(encoding="utf-8").splitlines()
        for line in raw_lines:
            if not line.strip():
                continue
            row = json.loads(line)
            sid = row["scenario_id"]
            turns = row.get("turns") or [row["completion"]]
            preds[sid] = turns

    target_specs = [
        spec for spec in SCENARIOS.values() if split == "all" or spec.split == split
    ]
    halo_env = WorldForgeHaloEnvironment(max_turns=2, seeds=seeds)

    rows = []
    pass_count = 0
    for spec in target_specs:
        if spec.scenario_id in preds:
            turns = preds[spec.scenario_id]
        elif preset == "reference":
            turns = [spec.reference_rule]
        elif preset == "partial":
            turns = [spec.partial_rule]
        elif preset == "buggy":
            turns = [spec.naive_buggy_rule]
        else:
            turns = [EMPTY_NOOP_RULE]

        traj = halo_env._reset_single(f"Scenario ID: {spec.scenario_id}", context={"scenario_id": spec.scenario_id})
        for action in turns[: halo_env.max_turns]:
            outcome = halo_env._step_single(traj, action)
            if outcome.done:
                break
        grade = halo_env._grade_episode(traj)
        info_bag = traj["info"] if isinstance(traj, dict) else traj.info
        last_res = info_bag.get("last_result")
        passed = bool(last_res.passed_all) if last_res is not None else False
        if passed:
            pass_count += 1
        rows.append(
            {
                "scenario_id": spec.scenario_id,
                "split": spec.split,
                "passed": passed,
                "reward": grade.reward,
                "objective": grade.objective,
                "shaping": grade.shaping,
                "turns_used": info_bag.get("turns_used", 0),
            }
        )

    summary = {
        "split": split,
        "seeds": list(seeds),
        "num_scenarios": len(rows),
        "passed_count": pass_count,
        "pass_rate": round(pass_count / max(1, len(rows)), 4),
        "mean_reward": round(sum(r["reward"] for r in rows) / max(1, len(rows)), 4),
        "results": rows,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    if output_json:
        out = Path(output_json)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    return 0


def cmd_export_dataset(output: str, split: str) -> int:
    path = Path(output)
    splits = None if split == "all" else (split,)
    n = export_halo_jsonl(path, splits=splits)
    print(f"Exported {n} WorldForgeBench prompts (split={split}) to {path.resolve()}")
    return 0


def _build_replay_entry(scenario_id: str) -> dict:
    spec = SCENARIOS[scenario_id]
    verifier = RuleVerifier()
    ref_res = verifier.verify(spec, spec.reference_rule, capture_replay=True)
    left_res = verifier.verify(spec, spec.partial_rule, capture_replay=True)
    return {
        "scenario_id": spec.scenario_id,
        "title": spec.title,
        "category": spec.category,
        "player_intent": spec.player_intent,
        "left": {
            "label": "Narrow Local Shortcut (Order-1 only)",
            "passed_all": left_res.passed_all,
            "reward": left_res.reward,
            "frames": left_res.replay_frames,
            "diagnostics": left_res.format_feedback(),
        },
        "right": {
            "label": "World-Law Substrate Rule (Order-1 + Order-2 Ripple)",
            "passed_all": ref_res.passed_all,
            "reward": ref_res.reward,
            "frames": ref_res.replay_frames,
            "diagnostics": ref_res.format_feedback(),
        },
    }


def cmd_export_replay(scenario_id: str, output: str) -> int:
    sids = [s.strip() for s in scenario_id.split(",") if s.strip()]
    for sid in sids:
        if sid not in SCENARIOS:
            print(f"Unknown scenario '{sid}'. Available: {', '.join(SCENARIOS)}", file=sys.stderr)
            return 1
    path = Path(output)
    path.parent.mkdir(parents=True, exist_ok=True)
    if len(sids) == 1:
        payload = _build_replay_entry(sids[0])
        if path.suffix == ".js":
            path.write_text("window.WORLDFORGE_REPLAY = " + json.dumps(payload, indent=2) + ";\n", encoding="utf-8")
        else:
            path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        print(f"Exported side-by-side replay ({len(payload['right']['frames'])} frames) for {sids[0]} to {path.resolve()}")
    else:
        pack = {"scenarios": [_build_replay_entry(sid) for sid in sids]}
        if path.suffix == ".js":
            path.write_text("window.WORLDFORGE_REPLAY_PACK = " + json.dumps(pack) + ";\n", encoding="utf-8")
        else:
            path.write_text(json.dumps(pack), encoding="utf-8")
        print(f"Exported {len(sids)}-scenario replay pack ({', '.join(sids)}) to {path.resolve()}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="worldforge", description="WorldForge-RL CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("demo", help="Run a 2-turn buggy -> verified refinement demo")
    p_cal = sub.add_parser("calibrate-rewards", help="Check monotonic reward ordering across all scenarios")
    p_cal.add_argument("--handcrafted-only", action="store_true", help="Calibrate only the 32 handcrafted scenarios")

    p_eval = sub.add_parser("eval", help="Run secret-free deterministic offline evaluation (3 seeds)")
    p_eval.add_argument("--predictions", default=None, help="Optional JSONL file with {scenario_id, turns:[...]}")
    p_eval.add_argument("--preset", choices=["reference", "partial", "buggy", "empty"], default="reference")
    p_eval.add_argument("--split", choices=["all", "train", "dev", "test"], default="all")
    p_eval.add_argument("--seeds", default="11,29,47", help="Comma-separated official eval seeds")
    p_eval.add_argument("--output", default=None, help="Optional path to save evaluation JSON")

    p_ds = sub.add_parser("export-dataset", help="Export Halo-ready prompt JSONL dataset")
    p_ds.add_argument("--split", choices=["all", "train", "dev", "test"], default="all")
    p_ds.add_argument("--output", default="data/worldforge_bench.jsonl")

    p_rep = sub.add_parser("export-replay", help="Export 60fps-ready JSON replay frames for web viewer")
    p_rep.add_argument("--scenario", default="S02_frost_puddle_charge")
    p_rep.add_argument("--output", default="replays/s02_replay.json")

    args = parser.parse_args(argv)
    if args.command == "demo":
        return cmd_demo()
    if args.command == "calibrate-rewards":
        return cmd_calibrate_rewards(handcrafted_only=args.handcrafted_only)
    if args.command == "eval":
        seeds = tuple(int(s.strip()) for s in args.seeds.split(",") if s.strip())
        return cmd_eval(args.predictions, args.preset, args.split, seeds, args.output)
    if args.command == "export-dataset":
        return cmd_export_dataset(args.output, args.split)
    if args.command == "export-replay":
        return cmd_export_replay(args.scenario, args.output)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
