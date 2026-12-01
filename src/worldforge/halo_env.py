"""Halo `EnvironmentBase`-compatible multi-turn RL adapter for WorldForge-RL.

Implements Halo's official custom environment lifecycle hooks:
  - `_reset_single(self, prompt, context=None)`
  - `_step_single(self, trajectory, action, context=None)`
  - `_grade_episode(self, trajectory, context=None)` -> `EpisodeGrade`

When `halo` is installed (e.g. on cloud GPUs inside a fork of `whitecircle/halo`'s
`competition` branch), `WorldForgeHaloEnvironment` automatically subclasses Halo's
native `EnvironmentBase` and emits native `EpisodeGrade` objects. Locally without
`halo` installed, it uses a lightweight compatible shim so offline unit tests and
secret-free evaluation run identically.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from worldforge.scenarios import SCENARIOS, ScenarioSpec
from worldforge.verifier import RuleVerifier, VerificationResult

try:  # Optional native Halo imports when running inside the `whitecircle/halo` runtime
    from halo.environments.base import EnvironmentBase as _HaloEnvironmentBase  # type: ignore[import-not-found]
    from halo.environments.base import EpisodeGrade as _HaloEpisodeGrade  # type: ignore[import-not-found]
    _HAS_HALO = True
except Exception:  # noqa: BLE001
    _HAS_HALO = False

    class _HaloEnvironmentBase:  # type: ignore[no-redef]
        """Local stand-in matching Halo's EnvironmentBase lifecycle signature."""

        def _init_trajectory(
            self,
            prompt: str,
            context: dict[str, Any] | None = None,
            system_prompt: str | None = None,
        ) -> dict[str, Any]:
            messages: list[dict[str, str]] = []
            if system_prompt:
                messages.append({"role": "system", "content": system_prompt})
            messages.append({"role": "user", "content": prompt})
            return {
                "prompt": prompt,
                "context": dict(context or {}),
                "messages": messages,
                "turns": [],
                "done": False,
                "final_result": None,
            }

    @dataclass
    class _HaloEpisodeGrade:  # type: ignore[no-redef]
        reward: float
        passed: bool = False
        metrics: dict[str, Any] = field(default_factory=dict)


SYSTEM_PROMPT = """You are WorldForge, a Runtime Emergent Mechanic Compiler for a 60fps game engine.

Given an unscripted player idea and the world's Smart-Object entities, synthesize a deterministic,
physics- and balance-safe Python hook `def on_tick(api):` that implements the mechanic cleanly.

Available `SafeWorldAPI` methods:
- Read-only queries:
  `api.tick`, `api.dt`, `api.wind`, `api.state` (persistent dict),
  `api.get(entity_id)`, `api.entities(kind=None, tag=None, alive_only=True)`,
  `api.distance(a_id, b_id)`, `api.has_tag(entity_id, tag)`,
  `api.has_line_of_sight(a_id, b_id)`, `api.recent_events(event_type=None, lookback=2)`
- Bounded physical actuators:
  `api.attach(child_id, parent_id)` (range <= 3.0, non-static only)
  `api.add_tag(entity_id, tag)` / `api.remove_tag(entity_id, tag)`
  `api.set_friction(entity_id, friction)` (clamped to [0.02, 5.0])
  `api.apply_impulse(entity_id, dvx, dvy)` (clamped mag <= 8.0)
  `api.move_toward(entity_id, x, y, speed)` (clamped speed <= 6.5)
  `api.deal_damage(source_id, target_id, amount, reason, max_range=5.0)` (cap <= 45.0/hit, <= 90.0/target/episode)
  `api.spawn_effect(effect_id, kind, x, y, radius, tags=[...], vx=0.0, vy=0.0)` (max 12 spawns, radius <= 5.0)
  `api.emit_event(event_type, actor_id, target_id=None, details=None)`

Strict safety & balance rules:
- No `import`, no `while` loops, no dunder/private attribute access, no I/O.
- NEVER hardcode entity IDs or fixed (x, y) coordinates; entities use randomized opaque IDs per seed. Query via `kind` and `tag`.
- Always check every physical prerequisite (e.g., `lit`, `cracked`, `frost_ready`, proximity, LOS, collision speed) so single-factor counterfactuals preserve valid intermediate behavior without false-firing final effects.
- Never deal friendly-fire damage or exceed balance damage caps.

Output your code inside a single ```python ... ``` block.
"""


def build_scenario_prompt(spec: ScenarioSpec) -> str:
    return (
        f"Scenario ID: {spec.scenario_id}\n"
        f"Title: {spec.title}\n"
        f"Unscripted Player Intent: {spec.player_intent}\n"
        f"World Entities & Smart Objects: {spec.world_summary}\n"
        f"Physics & Balance Constraints: {spec.constraints}\n\n"
        "Write `def on_tick(api):` to compile this unscripted mechanic safely."
    )


def compute_episode_reward(result: VerificationResult, turn_idx: int, max_turns: int) -> float:
    """Unclipped, strictly monotonic reward reserving [0.0, 0.90] for 4-gate score and +0.10 for turn efficiency.

    Guarantees:
      - AST failure: 0.000
      - Empty no-op (`pass`): 0.180 (0.90 * 0.20)
      - Exploit / physics violation: <= 0.225 (0.90 * 0.25)
      - Partial causal rule: strictly between no-op and full pass
      - Full 4-gate pass on final turn: 0.900
      - Full 4-gate pass on Turn 1: 1.000
    """
    base = 0.90 * result.reward
    if not result.passed_all:
        return round(base, 4)
    if max_turns <= 1:
        return 1.0
    turn_factor = max(0.0, (max_turns - turn_idx) / (max_turns - 1))
    return round(base + 0.10 * turn_factor, 4)


class WorldForgeHaloEnvironment(_HaloEnvironmentBase):
    """Halo `EnvironmentBase` implementation for multi-turn WorldForge-RL episodes."""

    def __init__(
        self,
        max_turns: int = 2,
        seeds: tuple[int, ...] = (11, 29, 47),
        generic_feedback_only: bool = False,
        **kwargs: Any,
    ) -> None:
        if _HAS_HALO:
            super().__init__(**kwargs)
        self.max_turns = max_turns
        self.verifier = RuleVerifier(seeds=seeds)
        self.generic_feedback_only = generic_feedback_only

    def _resolve_scenario(self, prompt: str, context: dict[str, Any] | None) -> ScenarioSpec:
        ctx = context or {}
        sid = ctx.get("scenario_id")
        if sid is None and isinstance(ctx.get("metadata"), dict):
            sid = ctx["metadata"].get("scenario_id")
        if sid is None:
            for line in prompt.splitlines():
                if line.startswith("Scenario ID:"):
                    sid = line.split(":", 1)[1].strip()
                    break
        if sid not in SCENARIOS:
            raise KeyError(f"Could not resolve scenario_id '{sid}'. Available: {sorted(SCENARIOS)}")
        return SCENARIOS[sid]

    def _reset_single(self, prompt: str, context: dict[str, Any] | None = None) -> dict[str, Any]:
        spec = self._resolve_scenario(prompt, context)
        merged_ctx = dict(context or {})
        merged_ctx["scenario_id"] = spec.scenario_id
        if hasattr(self, "_init_trajectory"):
            traj = self._init_trajectory(prompt=prompt, context=merged_ctx, system_prompt=SYSTEM_PROMPT)
        else:
            traj = {
                "prompt": prompt,
                "context": merged_ctx,
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": prompt},
                ],
                "turns": [],
                "done": False,
                "final_result": None,
            }
        return traj

    def _step_single(
        self,
        trajectory: dict[str, Any],
        action: str,
        context: dict[str, Any] | None = None,
    ) -> tuple[str, bool, dict[str, Any]]:
        spec = self._resolve_scenario(trajectory["prompt"], context or trajectory.get("context"))
        turn_idx = len(trajectory["turns"]) + 1
        result = self.verifier.verify(spec, action)
        feedback = result.format_feedback(generic_only=self.generic_feedback_only)

        trajectory["messages"].append({"role": "assistant", "content": action})
        trajectory["turns"].append({"turn": turn_idx, "action": action, "result": result, "feedback": feedback})
        trajectory["final_result"] = result

        done = result.passed_all or (turn_idx >= self.max_turns)
        trajectory["done"] = done
        if not done:
            trajectory["messages"].append({"role": "user", "content": feedback})

        step_info = {
            "turn": turn_idx,
            "scenario_id": spec.scenario_id,
            "passed_all": result.passed_all,
            "base_reward": result.reward,
            "avg_tick_ms": result.avg_tick_ms,
            "gates": {k: {"passed": v.passed, "score": v.score} for k, v in result.gates.items()},
        }
        return feedback, done, step_info

    def _grade_episode(
        self,
        trajectory: dict[str, Any],
        context: dict[str, Any] | None = None,
    ) -> _HaloEpisodeGrade:
        turns = trajectory.get("turns", [])
        if not turns:
            return _HaloEpisodeGrade(reward=0.0, passed=False, metrics={"turns": 0})

        last = turns[-1]
        result: VerificationResult = last["result"]
        turn_idx: int = last["turn"]
        reward = compute_episode_reward(result, turn_idx=turn_idx, max_turns=self.max_turns)
        metrics = {
            "turns_used": turn_idx,
            "passed_all": result.passed_all,
            "base_verifier_score": result.reward,
            "avg_tick_ms": result.avg_tick_ms,
            **{f"gate_{k}": v.score for k, v in result.gates.items()},
        }
        return _HaloEpisodeGrade(reward=reward, passed=result.passed_all, metrics=metrics)


class WorldForgeRLEnvironment:
    """Convenience standalone wrapper built directly on `WorldForgeHaloEnvironment`."""

    def __init__(
        self,
        max_turns: int = 2,
        seeds: tuple[int, ...] = (11, 29, 47),
        generic_feedback_only: bool = False,
    ) -> None:
        self.halo_env = WorldForgeHaloEnvironment(
            max_turns=max_turns,
            seeds=seeds,
            generic_feedback_only=generic_feedback_only,
        )
        self.trajectory: dict[str, Any] | None = None

    def reset(self, scenario_id: str) -> list[dict[str, str]]:
        if scenario_id not in SCENARIOS:
            raise KeyError(f"Unknown scenario_id '{scenario_id}'.")
        spec = SCENARIOS[scenario_id]
        prompt = build_scenario_prompt(spec)
        self.trajectory = self.halo_env._reset_single(prompt, context={"scenario_id": scenario_id})
        return list(self.trajectory["messages"])

    def step(self, model_completion: str) -> tuple[str, float, bool, dict[str, Any]]:
        if self.trajectory is None:
            raise RuntimeError("Call reset(scenario_id) before step().")
        if self.trajectory["done"]:
            raise RuntimeError("Episode already finished. Call reset() first.")
        feedback, done, info = self.halo_env._step_single(self.trajectory, model_completion)
        grade = self.halo_env._grade_episode(self.trajectory)
        return feedback, grade.reward, done, info

    def export_whitecircle_trajectory(self) -> dict[str, Any]:
        if self.trajectory is None:
            raise RuntimeError("No active episode to export.")
        grade = self.halo_env._grade_episode(self.trajectory)
        return {
            "scenario_id": self.trajectory["context"]["scenario_id"],
            "messages": self.trajectory["messages"],
            "final_passed": grade.passed,
            "final_reward": grade.reward,
            "metrics": grade.metrics,
        }


def export_halo_jsonl(output_path: Path, splits: tuple[str, ...] | None = None) -> int:
    """Export WorldForgeBench scenarios as Halo-compatible prompt JSONL dataset."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with output_path.open("w", encoding="utf-8") as f:
        for spec in SCENARIOS.values():
            if splits is not None and spec.split not in splits:
                continue
            record = {
                "id": spec.scenario_id,
                "split": spec.split,
                "category": spec.category,
                "prompt": build_scenario_prompt(spec),
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": build_scenario_prompt(spec)},
                ],
                "context": {
                    "scenario_id": spec.scenario_id,
                    "title": spec.title,
                    "max_ticks": spec.max_ticks,
                },
            }
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
            count += 1
    return count
