"""Zero-leakage Train-only Cold-Start SFT dataset generator for WorldForge-RL.

Strictly reads ONLY `split == "train"` scenarios (18 handcrafted + 128 procedural = 146 train scenarios)
and verifies every target completion through `RuleVerifier` (`passed_all=True`)
before exporting Halo-native multi-turn SFT JSONL (`conversation_field: messages`).

Every multi-turn repair trajectory is intended to be trained with
`train_on_last_assistant_only: true` so the model learns from real simulator
diagnostics without putting gradient weight on defective Turn-1 drafts.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from worldforge.halo_env import SYSTEM_PROMPT, build_scenario_prompt
from worldforge.scenarios import HANDCRAFTED_SCENARIOS, SCENARIOS, ScenarioSpec
from worldforge.verifier import RuleVerifier


def _make_index_error_draft(spec: ScenarioSpec) -> str:
    """Realistic base-model Turn-1 mistake: wrong tag='player' query causing line-2/3 IndexError."""
    if "zone" in spec.world_summary.lower():
        return (
            "```python\n"
            "def on_tick(api):\n"
            '    player = api.entities(tag="player")[0]\n'
            '    api.transform_zone("river", add_tags=["walkable_ice"])\n'
            "```"
        )
    return (
        "```python\n"
        "def on_tick(api):\n"
        '    player = api.entities(tag="player")[0]\n'
        '    for e in api.entities(kind="goblin"):\n'
        '        api.add_tag(e, "stunned")\n'
        "```"
    )


def _make_schema_hallucination_draft(spec: ScenarioSpec) -> str:
    """Realistic base-model Turn-1 mistake: disallowed tag hallucination (observed in Exp-004)."""
    return (
        "```python\n"
        "def on_tick(api):\n"
        '    for p in api.entities(kind="player"):\n'
        '        api.add_tag(p, "attached")\n'
        "```"
    )


def _make_precision_slip_draft(spec: ScenarioSpec, verifier: RuleVerifier) -> str:
    """Realistic general SafeWorldAPI precision mistakes (strictly synthesized on train scenarios):
    - Keying collision pairs by opaque `ev["actor_id"]` instead of `a.kind`
    - Passing nonexistent `contains=` kwarg to `api.zones(...)` instead of `z.contains(x, y)`
    - Swapping `(effect_id, kind)` arguments in `api.spawn_effect`
    - Forgetting `"wind_driven"` tag on drifting wind effects
    - Swapping `(child, parent)` order in `api.attach`
    - Omitting required state tag (`lured` / `distracted`) on movement rules
    """
    ref = spec.reference_rule
    candidates: list[str] = []

    if "a.kind: a, b.kind: b" in ref:
        candidates.append(ref.replace("{a.kind: a, b.kind: b}", '{ev["actor_id"]: a, ev["target_id"]: b}'))
    if "z.contains(" in ref:
        swapped, count = re.subn(
            r'api\.zones\(kind="([^"]+)"(?:,\s*tag="([^"]+)")?\)',
            r'api.zones(contains=(0.0, 0.0), kind="\1")',
            ref,
            count=1,
        )
        if count == 1 and swapped != ref:
            candidates.append(swapped)
    if "api.spawn_effect(" in ref:
        swapped, count = re.subn(
            r'api\.spawn_effect\(\s*"([^"]+)"\s*,\s*"([^"]+)"',
            r'api.spawn_effect("\2", "\1"',
            ref,
            count=1,
        )
        if count == 1 and swapped != ref:
            candidates.append(swapped)
    if '"wind_driven"' in ref:
        candidates.append(ref.replace(', "wind_driven"', "").replace('"wind_driven", ', ""))
    if "api.attach(" in ref:
        swapped, count = re.subn(
            r"api\.attach\(\s*([a-zA-Z_][\w\.]*)\s*,\s*([a-zA-Z_][\w\.]*)\s*\)",
            r"api.attach(\2, \1)",
            ref,
            count=1,
        )
        if count == 1 and swapped != ref:
            candidates.append(swapped)
    if 'api.add_tag(tgt, "lured")' in ref:
        candidates.append(ref.replace('api.add_tag(tgt, "lured")', "pass"))
    if 'api.add_tag(g, "distracted")' in ref:
        candidates.append(ref.replace('api.add_tag(g, "distracted")', "pass"))

    for cand in candidates:
        if cand != ref and not verifier.verify(spec, cand).passed_all:
            return cand
    return (
        "```python\n"
        "def on_tick(api):\n"
        '    for e in api.entities(kind="player"):\n'
        '        api.emit_event("noop_probe", e)\n'
        "```"
    )


def build_train_sft_rows(
    seeds: tuple[int, ...] = (11, 29, 47),
    include_procedural: bool = True,
) -> list[dict]:
    verifier = RuleVerifier(seeds=seeds)
    source_map = SCENARIOS if include_procedural else HANDCRAFTED_SCENARIOS
    train_specs = [spec for spec in source_map.values() if spec.split == "train"]
    if not train_specs:
        raise RuntimeError("No train scenarios found in SCENARIOS.")

    rows: list[dict] = []
    proc_idx = 0
    for spec in train_specs:
        # Hard leakage guard: NEVER allow dev or sealed test scenarios into SFT data
        assert spec.split == "train", f"Leakage blocked: {spec.scenario_id} has split={spec.split}"
        is_handcrafted = spec.scenario_id in HANDCRAFTED_SCENARIOS

        prompt = build_scenario_prompt(spec)

        # Verify target reference rule strictly passes all 4 gates
        ref_res = verifier.verify(spec, spec.reference_rule)
        if not ref_res.passed_all:
            raise RuntimeError(
                f"Reference rule failed verification for {spec.scenario_id}:\n{ref_res.format_feedback()}"
            )

        # 1. Clean Turn-1 compilation for every train scenario
        rows.append(
            {
                "scenario_id": spec.scenario_id,
                "split": "train",
                "source": "handcrafted" if is_handcrafted else "procedural",
                "category": spec.category,
                "trajectory_type": "turn1_clean",
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": prompt},
                    {"role": "assistant", "content": spec.reference_rule},
                ],
            }
        )

        # 2. Simulator-grounded Turn-2 repair curriculum (full 5 error types on handcrafted;
        # balanced stratified error mix on procedural variants to keep SFT compact & anti-overfit)
        if is_handcrafted:
            defective_drafts = [
                ("turn2_repair_partial", spec.partial_rule),
                ("turn2_repair_buggy", spec.naive_buggy_rule),
                ("turn2_repair_index_traceback", _make_index_error_draft(spec)),
                ("turn2_repair_schema_hallucination", _make_schema_hallucination_draft(spec)),
                ("turn2_repair_precision_slip", _make_precision_slip_draft(spec, verifier)),
            ]
        else:
            defective_drafts = []
            if proc_idx % 2 == 0:
                defective_drafts.append(("turn2_repair_partial", spec.partial_rule))
            else:
                defective_drafts.append(("turn2_repair_precision_slip", _make_precision_slip_draft(spec, verifier)))
            if proc_idx % 4 == 0:
                defective_drafts.append(("turn2_repair_buggy", spec.naive_buggy_rule))
            elif proc_idx % 4 == 2:
                defective_drafts.append(("turn2_repair_index_traceback", _make_index_error_draft(spec)))
            proc_idx += 1

        for traj_type, draft in defective_drafts:
            draft_res = verifier.verify(spec, draft)
            if draft_res.passed_all:
                raise RuntimeError(
                    f"Defective draft '{traj_type}' unexpectedly passed for {spec.scenario_id}!"
                )
            feedback = draft_res.format_feedback(generic_only=False)
            rows.append(
                {
                    "scenario_id": spec.scenario_id,
                    "split": "train",
                    "source": "handcrafted" if is_handcrafted else "procedural",
                    "category": spec.category,
                    "trajectory_type": traj_type,
                    "turn1_reward": round(draft_res.reward, 4),
                    "messages": [
                        {"role": "system", "content": SYSTEM_PROMPT},
                        {"role": "user", "content": prompt},
                        {"role": "assistant", "content": draft},
                        {"role": "user", "content": feedback},
                        {"role": "assistant", "content": spec.reference_rule},
                    ],
                }
            )

    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description="Build zero-leakage Train-only Cold-Start SFT JSONL.")
    parser.add_argument("--output", default="data/worldforge_sft_train.jsonl")
    parser.add_argument("--handcrafted-only", action="store_true", help="Export only 18 handcrafted train scenarios")
    args = parser.parse_args()

    rows = build_train_sft_rows(include_procedural=not args.handcrafted_only)
    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")

    n_train = len({r["scenario_id"] for r in rows})
    by_type: dict[str, int] = {}
    for r in rows:
        by_type[r["trajectory_type"]] = by_type.get(r["trajectory_type"], 0) + 1
    print(f"Exported {len(rows)} verified Train-only SFT trajectories across {n_train} train scenarios -> {out_path.resolve()}")
    print(f"Breakdown: {by_type}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
