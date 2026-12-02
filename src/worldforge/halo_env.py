"""Halo 1.3.0 `EnvironmentBase`-aligned multi-turn RL adapter for WorldForge-RL.

Matches `agent-docs/training-methods/async-grpo/environments/custom.md` on the
`whitecircle/halo` `competition` branch:
  - Subclasses `halo.environments.environment_base.EnvironmentBase` when Halo is installed
  - Implements `_reset_single`, `_step_single` (returning `StepOutcome`), `_grade_episode` (returning `EpisodeGrade`)
  - Declares `DEFAULT_MAX_TURNS`, `SHAPING_COMPONENTS`, `LENGTH_CUTOFF_NUDGE`, `EMPTY_TURN_NUDGE`
  - Never hand-appends assistant messages when running inside Halo (preserving sampled token IDs/logprobs)
  - Provides a lightweight local shim so offline tests & secret-free `worldforge eval` run with zero dependencies.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, NamedTuple

from worldforge.scenarios import SCENARIOS, ScenarioSpec
from worldforge.verifier import RuleVerifier, VerificationResult

try:  # Native Halo 1.3.0 imports inside `whitecircle/halo` container
    from halo.environments.environment_base import EnvironmentBase as _HaloEnvironmentBase  # type: ignore[import-not-found]
    from halo.environments.episodes.episode_scoring import EpisodeGrade as _HaloEpisodeGrade  # type: ignore[import-not-found]
    from halo.environments.episodes.messages import Message as _HaloMessage  # type: ignore[import-not-found]
    from halo.environments.episodes.messages import StepOutcome as _HaloStepOutcome  # type: ignore[import-not-found]
    from halo.environments.registry import register_environment as _register_halo_environment  # type: ignore[import-not-found]
    _HAS_HALO = True
except Exception:  # noqa: BLE001
    _HAS_HALO = False
    _HaloMessage = None
    _register_halo_environment = None

    class _HaloEnvironmentBase:  # type: ignore[no-redef]
        """Local stand-in mirroring Halo 1.3.0's EnvironmentBase interface."""

        def _init_trajectory(
            self,
            prompt: str,
            context: dict[str, Any] | None = None,
            system_prompt: str | None = None,
            extra_info: dict[str, Any] | None = None,
        ) -> dict[str, Any]:
            messages: list[dict[str, str]] = []
            if system_prompt:
                messages.append({"role": "system", "content": system_prompt})
            messages.append({"role": "user", "content": prompt})
            info = dict(extra_info or {})
            return {
                "prompt": prompt,
                "context": dict(context or {}),
                "messages": messages,
                "info": info,
                "turns": [],
                "done": False,
                "final_result": None,
            }

    @dataclass
    class _HaloEpisodeGrade:  # type: ignore[no-redef]
        objective: float
        shaping: dict[str, float] = field(default_factory=dict)

        @property
        def reward(self) -> float:
            return round(self.objective + sum(self.shaping.values()), 4)

    class _HaloStepOutcome(NamedTuple):  # type: ignore[no-redef]
        trajectory: Any
        reward: float
        done: bool
        truncated: bool = False
        info: dict[str, Any] = {}


SYSTEM_PROMPT = """You are WorldForge, a Runtime Emergent Mechanic Compiler for a 60fps game engine.

Write a concise, deterministic Python function `def on_tick(api):` implementing the player's unscripted idea.
Output ONLY a single ```python ... ``` code block (under 35 lines, minimal comments, no prose outside the block).

`api.entities(kind=None, tag=None)` returns `EntityView` objects with read-only attributes:
  `e.id, e.kind, e.x, e.y, e.vx, e.vy, e.radius, e.hp, e.max_hp, e.friction, e.alive, e.tags`
`api.zones(kind=None, tag=None)` returns `ZoneView` objects with read-only attributes and helper:
  `z.id, z.kind, z.x_min, z.y_min, z.x_max, z.y_max, z.friction, z.tags, z.contains(x, y)`
All API methods accept either an ID string or an `EntityView`/`ZoneView` directly.

Engine world-substrate laws (perceived automatically by autonomous background actors — never hardcode background actors):
- Freezing water/wet terrain zones: `api.transform_zone(z, add_tags=["walkable_ice"], remove_tags=["impassable_water"], friction=0.05)`
- Illuminating dark zones: `api.transform_zone(z, add_tags=["lit_zone"], remove_tags=["dark_zone"])`
- Sealing passages with collapsed rubble: `api.transform_zone(z, add_tags=["blocked_path", "solid_cover"])`
- Filling open zones with smoke cover: `api.transform_zone(z, add_tags=["smoke_zone"])`
- Emitting physical sound pulses: `api.spawn_effect(effect_id, "sound_wave", x, y, radius, tags=["acoustic"])`

Available `SafeWorldAPI` methods:
- Queries:
  `api.tick`, `api.dt`, `api.wind`, `api.state` (persistent dict across ticks),
  `api.get(e)`, `api.entities(kind=None, tag=None)`, `api.zones(kind=None, tag=None)`, `api.distance(a, b)`,
  `api.has_tag(e, tag)`, `api.has_line_of_sight(a, b)`,
  `api.recent_events(event_type=None, lookback=2)`
    (e.g. `collision` events have `ev["actor_id"], ev["target_id"], ev["details"]["impact_speed"]`)
- Bounded actuators:
  `api.transform_zone(zone, add_tags=[...], remove_tags=[...], friction=None)` (updates shared world terrain substrate perceived by ALL autonomous ecosystem agents, e.g. `impassable_water`->`walkable_ice`, `dark_zone`->`lit_zone`, `blocked_path`/`solid_cover`, `smoke_zone`)
  `api.attach(child, parent)` (range <= 3.0, non-static; attached child follows parent each tick)
  `api.add_tag(e, tag)` / `api.remove_tag(e, tag)`
    (allowed tags: lit, burning, wet, frozen, conductive, sliding, stunned, blinded, distracted, lured, triggered, collapsed, ignited, destroyed, fleeing, smoke, opaque, wind_driven, acoustic, alerted, flanked, tied, walkable_ice, impassable_water, solid_cover, blocked_path, dark_zone, lit_zone, smoke_zone, hazard_zone, conductive_zone)
  `api.set_friction(e, friction)` (clamped [0.02, 5.0])
  `api.apply_impulse(e, dvx, dvy)` (mag <= 8.0)
  `api.move_toward(e, x, y, speed)` (speed <= 6.5)
  `api.deal_damage(src, tgt, amount, reason, max_range=5.0)` (cap <= 45/hit, <= 90/target/episode, proximity checked)
  `api.spawn_effect(effect_id, kind, x, y, radius, tags=[...], vx=0.0, vy=0.0)` (max 12 spawns, radius <= 5.0)
  `api.emit_event(event_type, actor_id, target_id=None, details=None)`

Strict rules:
- Use ONLY the listed methods above (do NOT invent methods like `api.stun()`, `api.destroy()`, `api.vx()`). Represent state changes via `api.add_tag(e, "<tag>")` (e.g. `"ignited"`, `"frozen"`, `"sliding"`, `"collapsed"`, `"stunned"`, `"blinded"`, `"lured"`, `"triggered"`, `"distracted"`) and attribute damage to the physical hazard source (e.g. `barrel`, `pillar`, `boulder`, `puddle`).
- No `import`, no `while` loops, no `_`/`__` private attributes, no I/O or `print`.
- NEVER hardcode entity or zone IDs or fixed (x, y) positions (IDs are randomized per seed); query via `api.entities(kind=..., tag=...)` and `api.zones(kind=..., tag=...)`.
- Check every prerequisite (`lit`, `cracked`, `frost_ready`, `armed`, `shock_ready`, `fire_ready`, `bow_ready`, `sling_ready`, proximity, LOS, collision speed) so counterfactuals preserve valid intermediate actions without false-firing final effects.
- Do not deal friendly-fire damage or remove required tags prematurely (e.g., keep a torch `lit` so it can ignite targets).
"""


def build_scenario_prompt(spec: ScenarioSpec) -> str:
    return (
        f"Scenario ID: {spec.scenario_id}\n"
        f"Title: {spec.title}\n"
        f"Unscripted Player Intent: {spec.player_intent}\n"
        f"World Entities & Smart Objects: {spec.world_summary}\n"
        f"Physics & Balance Constraints: {spec.constraints}\n\n"
        "Output ONLY a concise ```python ... ``` block defining `def on_tick(api):`."
    )


def compute_episode_reward(result: VerificationResult, turn_idx: int, max_turns: int) -> float:
    """Unclipped, strictly monotonic scalar reward: [0.0, 0.90] base + up to +0.10 turn efficiency on full pass."""
    base = 0.90 * result.reward
    if not result.passed_all:
        return round(base, 4)
    if max_turns <= 1:
        return 1.0
    turn_factor = max(0.0, (max_turns - turn_idx) / (max_turns - 1))
    return round(base + 0.10 * turn_factor, 4)


class WorldForgeHaloEnvironment(_HaloEnvironmentBase):
    """Halo 1.3.0 `EnvironmentBase` implementation for multi-turn WorldForge-RL."""

    DEFAULT_MAX_TURNS = 2
    requires_answer = False
    system_prompt: str | None = SYSTEM_PROMPT
    SHAPING_COMPONENTS = ("turn_efficiency",)
    LENGTH_CUTOFF_NUDGE = "Your previous response was cut off before finishing `def on_tick(api):`. Output a shorter, complete ```python ... ``` block."
    LENGTH_CUTOFF_NUDGE_NO_REASONING = LENGTH_CUTOFF_NUDGE
    EMPTY_TURN_NUDGE = "Empty turn detected. Output a complete ```python ... ``` block defining `def on_tick(api):`."
    EMPTY_TURN_NUDGE_NO_REASONING = EMPTY_TURN_NUDGE

    def __init__(
        self,
        max_turns: int | None = None,
        seeds: tuple[int, ...] | list[int] = (11, 29, 47),
        generic_feedback_only: bool = False,
        **kwargs: Any,
    ) -> None:
        resolved_turns = max_turns if max_turns is not None else self.DEFAULT_MAX_TURNS
        if _HAS_HALO:
            super().__init__(max_turns=resolved_turns, **kwargs)
        self.max_turns = resolved_turns
        self.verifier = RuleVerifier(seeds=tuple(int(s) for s in seeds))
        self.generic_feedback_only = bool(generic_feedback_only)

    @staticmethod
    def _prompt_to_text(prompt: str | list[dict[str, Any]]) -> str:
        if isinstance(prompt, str):
            return prompt
        if isinstance(prompt, list):
            for msg in reversed(prompt):
                if isinstance(msg, dict) and msg.get("role") == "user":
                    content = msg.get("content", "")
                    if isinstance(content, str):
                        return content
                    if isinstance(content, list):
                        return "".join(p.get("text", "") for p in content if isinstance(p, dict))
        return ""

    def _resolve_scenario(
        self,
        prompt: str | list[dict[str, Any]],
        context: dict[str, Any] | None,
        info_bag: dict[str, Any] | None = None,
    ) -> ScenarioSpec:
        sid: str | None = None
        for bag in (info_bag, context):
            if not isinstance(bag, dict):
                continue
            cand = bag.get("scenario_id")
            if isinstance(cand, str) and cand in SCENARIOS:
                sid = cand
                break
            for nested_key in ("context", "metadata"):
                nested = bag.get(nested_key)
                if isinstance(nested, dict):
                    nc = nested.get("scenario_id")
                    if isinstance(nc, str) and nc in SCENARIOS:
                        sid = nc
                        break
            if sid is not None:
                break
        if sid is None:
            for line in self._prompt_to_text(prompt).splitlines():
                if line.startswith("Scenario ID:"):
                    sid = line.split(":", 1)[1].strip()
                    break
        if sid not in SCENARIOS:
            raise KeyError(f"Could not resolve scenario_id '{sid}'. Available: {sorted(SCENARIOS)}")
        return SCENARIOS[sid]

    def _reset_single(self, prompt: str | list[dict[str, Any]], context: dict[str, Any] | None = None) -> Any:
        spec = self._resolve_scenario(prompt, context)
        merged_ctx = dict(context or {})
        merged_ctx["scenario_id"] = spec.scenario_id
        return self._init_trajectory(
            prompt,
            merged_ctx,
            system_prompt=SYSTEM_PROMPT,
            extra_info={
                "scenario_id": spec.scenario_id,
                "category": spec.category,
                "turns_used": 0,
                "last_result": None,
            },
        )

    def _step_single(
        self,
        trajectory: Any,
        action: str,
        context: dict[str, Any] | None = None,
    ) -> Any:
        # Handle both Halo Trajectory objects (attribute `.info`/`.messages`) and local dict shim
        is_dict = isinstance(trajectory, dict)
        info_bag = trajectory["info"] if is_dict else trajectory.info
        prompt = trajectory["prompt"] if is_dict else ""

        # Always resolve via info_bag FIRST because Halo passes step telemetry (token_ids/finish_reason) in `context`
        spec = self._resolve_scenario(prompt, context, info_bag=info_bag)
        turn_idx = int(info_bag.get("turns_used", 0)) + 1
        result = self.verifier.verify(spec, action)
        feedback = result.format_feedback(generic_only=self.generic_feedback_only)

        info_bag["turns_used"] = turn_idx
        info_bag["last_result"] = result
        info_bag["completed"] = result.passed_all

        done = result.passed_all or (turn_idx >= self.max_turns)

        if is_dict:
            trajectory["messages"].append({"role": "assistant", "content": action})
            trajectory["turns"].append({"turn": turn_idx, "action": action, "result": result, "feedback": feedback})
            trajectory["final_result"] = result
            trajectory["done"] = done
            if not done:
                trajectory["messages"].append({"role": "user", "content": feedback})
        else:
            # Inside native Halo: NEVER hand-append assistant message (Halo's step() appends it with token IDs/logprobs)
            if not done and _HaloMessage is not None:
                trajectory.add_message(_HaloMessage.user(feedback))

        step_info = {
            "turn": turn_idx,
            "scenario_id": spec.scenario_id,
            "category": spec.category,
            "passed_all": result.passed_all,
            "base_reward": result.reward,
            "avg_tick_ms": result.avg_tick_ms,
            "feedback": feedback,
            "gates": {k: {"passed": v.passed, "score": v.score} for k, v in result.gates.items()},
        }
        return _HaloStepOutcome(trajectory, 0.0, done, False, step_info)

    def _grade_episode(
        self,
        trajectory: Any,
        context: dict[str, Any] | None = None,
    ) -> _HaloEpisodeGrade:
        info_bag = trajectory["info"] if isinstance(trajectory, dict) else trajectory.info
        result: VerificationResult | None = info_bag.get("last_result")
        turn_idx: int = int(info_bag.get("turns_used", 0))
        if result is None:
            return _HaloEpisodeGrade(objective=0.0, shaping={"turn_efficiency": 0.0})

        objective = round(0.90 * result.reward, 4)
        turn_eff = 0.0
        if result.passed_all:
            if self.max_turns <= 1:
                turn_eff = 0.10
            else:
                turn_eff = round(0.10 * max(0.0, (self.max_turns - turn_idx) / (self.max_turns - 1)), 4)
        return _HaloEpisodeGrade(objective=objective, shaping={"turn_efficiency": turn_eff})

    def rollout_metrics(self, trajectory: Any) -> dict[str, float]:
        """Expose per-gate and Order-2 Living-World telemetry to Halo's training/W&B logger."""
        metrics = super().rollout_metrics(trajectory) if _HAS_HALO else {}
        info_bag = trajectory["info"] if isinstance(trajectory, dict) else trajectory.info
        result: VerificationResult | None = info_bag.get("last_result")
        if result is not None:
            metrics["outcome/passed_all"] = 1.0 if result.passed_all else 0.0
            metrics["outcome/avg_tick_ms"] = float(result.avg_tick_ms)
            metrics["outcome/turns_used"] = float(info_bag.get("turns_used", 0))
            for gname, gscore in result.gates.items():
                metrics[f"outcome/gate_{gname}"] = float(gscore.score)
            if "ecological" in str(info_bag.get("category", "")):
                metrics["outcome/order2_passed"] = 1.0 if result.passed_all else 0.0
        return metrics


def register_worldforge_environment(name: str = "worldforge") -> bool:
    """Register `WorldForgeHaloEnvironment` in Halo's environment registry when running inside Halo."""
    if _register_halo_environment is None:
        return False
    _register_halo_environment(name, lambda env_config: WorldForgeHaloEnvironment(**env_config))
    return True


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
        outcome = self.halo_env._step_single(self.trajectory, model_completion)
        grade = self.halo_env._grade_episode(self.trajectory)
        return outcome.info["feedback"], grade.reward, outcome.done, outcome.info

    def export_whitecircle_trajectory(self) -> dict[str, Any]:
        if self.trajectory is None:
            raise RuntimeError("No active episode to export.")
        grade = self.halo_env._grade_episode(self.trajectory)
        last_res: VerificationResult | None = self.trajectory["info"].get("last_result")
        return {
            "scenario_id": self.trajectory["context"]["scenario_id"],
            "messages": self.trajectory["messages"],
            "final_passed": bool(last_res.passed_all) if last_res else False,
            "final_reward": grade.reward,
            "objective": grade.objective,
            "shaping": grade.shaping,
        }


def export_halo_jsonl(output_path: Path, splits: tuple[str, ...] | None = None) -> int:
    """Export WorldForgeBench scenarios as Halo 1.3.0-compatible prompt JSONL dataset."""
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
                "scenario_id": spec.scenario_id,
                "answer": spec.scenario_id,
            }
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
            count += 1
    return count
