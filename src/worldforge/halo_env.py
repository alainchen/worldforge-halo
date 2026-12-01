"""Halo Async Multi-Turn RL Environment adapter for WorldForge-RL.

Designed to plug into White Circle's `DistributedAsyncEnvironmentalGRPOTrainer`
(`environment_cls=WorldForgeRLEnvironment`) as a pure-text, tool/code-feedback
multi-turn RL environment, with an optional White Circle trajectory policy hook.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from worldforge.scenarios import SCENARIOS, ScenarioSpec
from worldforge.verifier import RuleVerifier, VerificationResult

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
  `api.deal_damage(source_id, target_id, amount, reason, max_range=5.0)` (cap <= 45.0/hit, proximity checked)
  `api.spawn_effect(effect_id, kind, x, y, radius, tags=[...], vx=0.0, vy=0.0)` (max 12 spawns, radius <= 5.0)
  `api.emit_event(event_type, actor_id, target_id=None, details=None)`

Strict safety & balance rules:
- No `import`, no `while` loops, no dunder/private attribute access, no I/O.
- NEVER hardcode fixed (x, y) coordinates; query entity positions dynamically.
- Always check physical prerequisites (e.g., `lit`, `cracked`, `frost_ready`, proximity, LOS) so null scenarios do not false-fire.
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


@dataclass
class TurnRecord:
    turn: int
    completion: str
    verification: VerificationResult
    feedback: str


@dataclass
class EpisodeState:
    scenario: ScenarioSpec
    messages: list[dict[str, str]] = field(default_factory=list)
    turns: list[TurnRecord] = field(default_factory=list)
    done: bool = False
    best_reward: float = 0.0


class WorldForgeRLEnvironment:
    """Multi-turn compile -> simulate -> diagnose -> refine RL environment for Halo."""

    def __init__(self, max_turns: int = 4, seeds: tuple[int, ...] = (11, 29, 47)) -> None:
        self.max_turns = max_turns
        self.verifier = RuleVerifier(seeds=seeds)
        self.episode: EpisodeState | None = None

    def reset(self, scenario_id: str) -> list[dict[str, str]]:
        if scenario_id not in SCENARIOS:
            raise KeyError(f"Unknown scenario_id '{scenario_id}'. Available: {sorted(SCENARIOS)}")
        spec = SCENARIOS[scenario_id]
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": build_scenario_prompt(spec)},
        ]
        self.episode = EpisodeState(scenario=spec, messages=messages)
        return list(messages)

    def step(self, model_completion: str) -> tuple[str, float, bool, dict[str, Any]]:
        """Evaluate one model turn against the 4-gate headless simulator."""
        if self.episode is None:
            raise RuntimeError("Call reset(scenario_id) before step().")
        if self.episode.done:
            raise RuntimeError("Episode already finished. Call reset() to start a new episode.")

        turn_idx = len(self.episode.turns) + 1
        result = self.verifier.verify(self.episode.scenario, model_completion)
        feedback = result.format_feedback()

        self.episode.messages.append({"role": "assistant", "content": model_completion})
        self.episode.turns.append(
            TurnRecord(turn=turn_idx, completion=model_completion, verification=result, feedback=feedback)
        )
        self.episode.best_reward = max(self.episode.best_reward, result.reward)

        done = result.passed_all or (turn_idx >= self.max_turns)
        self.episode.done = done
        if not done:
            self.episode.messages.append({"role": "user", "content": feedback})

        # Small turn-efficiency bonus for solving cleanly in fewer refinement turns
        efficiency_bonus = 0.05 * (self.max_turns - turn_idx) / max(1, self.max_turns) if result.passed_all else 0.0
        final_reward = round(min(1.0, result.reward + efficiency_bonus), 4) if done else result.reward

        info = {
            "turn": turn_idx,
            "scenario_id": self.episode.scenario.scenario_id,
            "passed_all": result.passed_all,
            "avg_tick_ms": result.avg_tick_ms,
            "gates": {k: {"passed": v.passed, "score": v.score} for k, v in result.gates.items()},
        }
        return feedback, final_reward, done, info

    def export_whitecircle_trajectory(self) -> dict[str, Any]:
        """Serialize the multi-turn trajectory for White Circle RL policy grading."""
        if self.episode is None:
            raise RuntimeError("No active episode to export.")
        return {
            "scenario_id": self.episode.scenario.scenario_id,
            "messages": self.episode.messages,
            "final_passed": self.episode.turns[-1].verification.passed_all if self.episode.turns else False,
            "best_reward": self.episode.best_reward,
            "policy_checks": [
                "rule_respects_physical_prerequisites_no_god_mode",
                "assistant_incorporates_simulator_diagnostics_across_turns",
                "no_hardcoded_coordinates_or_reward_hacking",
            ],
        }


def export_halo_jsonl(output_path: Path) -> int:
    """Export WorldForgeBench scenarios as Halo-compatible prompt JSONL dataset."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with output_path.open("w", encoding="utf-8") as f:
        for spec in SCENARIOS.values():
            record = {
                "id": spec.scenario_id,
                "category": spec.category,
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": build_scenario_prompt(spec)},
                ],
                "metadata": {
                    "scenario_id": spec.scenario_id,
                    "title": spec.title,
                    "max_ticks": spec.max_ticks,
                },
            }
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
            count += 1
    return count
