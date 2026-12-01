"""Command-line interface for running WorldForge-RL local verification, demos, and exports."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from worldforge.halo_env import WorldForgeRLEnvironment, export_halo_jsonl
from worldforge.scenarios import SCENARIOS
from worldforge.verifier import RuleVerifier


def cmd_demo() -> int:
    """Run a side-by-side multi-turn demonstration (naive buggy attempt -> refined valid rule)."""
    print("=" * 72)
    print("WorldForge-RL: Physics- & Balance-Verified Open-Rule Runtime Compiler")
    print("=" * 72)
    env = WorldForgeRLEnvironment(max_turns=4)
    scenario_id = "S01_torch_goblin_courier"
    spec = SCENARIOS[scenario_id]
    env.reset(scenario_id)

    print(f"\nScenario: {spec.title}")
    print(f"Player Intent: {spec.player_intent}\n")

    print("--- Turn 1: Naive / God-Mode LLM Attempt ---")
    fb1, r1, done1, _ = env.step(spec.naive_buggy_rule)
    print(fb1)
    print(f"-> Turn 1 reward={r1:.3f}, done={done1}\n")

    print("--- Turn 2: Simulator-Guided Refined Rule ---")
    fb2, r2, done2, _ = env.step(spec.reference_rule)
    print(fb2)
    print(f"-> Turn 2 final_reward={r2:.3f}, done={done2}\n")
    return 0 if done2 and r2 >= 0.99 else 1


def cmd_verify_all() -> int:
    """Verify every benchmark scenario: reference rule must PASS (1.0), naive buggy rule must FAIL."""
    verifier = RuleVerifier()
    all_ok = True
    print(f"{'Scenario':<32} | {'Ref Score':>9} | {'Buggy Score':>11} | {'Avg Tick':>9} | Status")
    print("-" * 82)
    for sid, spec in SCENARIOS.items():
        ref_res = verifier.verify(spec, spec.reference_rule)
        bug_res = verifier.verify(spec, spec.naive_buggy_rule)
        ok = ref_res.passed_all and (not bug_res.passed_all)
        all_ok = all_ok and ok
        status = "OK" if ok else "MISMATCH"
        print(
            f"{sid:<32} | {ref_res.reward:>9.3f} | {bug_res.reward:>11.3f} | "
            f"{ref_res.avg_tick_ms:>7.3f}ms | {status}"
        )
        if not ok:
            print(ref_res.format_feedback())
            print(bug_res.format_feedback())
    return 0 if all_ok else 1


def cmd_export_dataset(output: str) -> int:
    path = Path(output)
    n = export_halo_jsonl(path)
    print(f"Exported {n} WorldForgeBench prompts to {path.resolve()}")
    return 0


def cmd_export_replay(scenario_id: str, output: str) -> int:
    if scenario_id not in SCENARIOS:
        print(f"Unknown scenario '{scenario_id}'. Available: {', '.join(SCENARIOS)}", file=sys.stderr)
        return 1
    spec = SCENARIOS[scenario_id]
    verifier = RuleVerifier()
    res = verifier.verify(spec, spec.reference_rule, capture_replay=True)
    payload = {
        "scenario_id": spec.scenario_id,
        "title": spec.title,
        "player_intent": spec.player_intent,
        "passed_all": res.passed_all,
        "reward": res.reward,
        "frames": res.replay_frames,
    }
    path = Path(output)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"Exported {len(res.replay_frames)} replay frames for {scenario_id} to {path.resolve()}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="worldforge", description="WorldForge-RL CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("demo", help="Run a multi-turn buggy -> verified refinement demo")
    sub.add_parser("verify-all", help="Verify all WorldForgeBench scenarios against reference and buggy rules")

    p_ds = sub.add_parser("export-dataset", help="Export Halo-ready prompt JSONL dataset")
    p_ds.add_argument("--output", default="data/worldforge_bench.jsonl")

    p_rep = sub.add_parser("export-replay", help="Export 60fps-ready JSON replay frames for web viewer")
    p_rep.add_argument("--scenario", default="S01_torch_goblin_courier")
    p_rep.add_argument("--output", default="replays/s01_replay.json")

    args = parser.parse_args(argv)
    if args.command == "demo":
        return cmd_demo()
    if args.command == "verify-all":
        return cmd_verify_all()
    if args.command == "export-dataset":
        return cmd_export_dataset(args.output)
    if args.command == "export-replay":
        return cmd_export_replay(args.scenario, args.output)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
