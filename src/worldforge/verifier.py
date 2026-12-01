"""4-Gate Physics, Causality, and Balance Verifier for WorldForge-RL.

Evaluates LLM-compiled emergent game rules in milliseconds and produces:
  - A bounded scalar reward in [0.0, 1.0] for Halo GRPO advantage normalization,
  - Pinpoint spatiotemporal diagnostic feedback for multi-turn iterative debugging.
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Any, Callable

from worldforge.sandbox_compiler import RuleExecutionError, SafeRuleCompiler, SafeWorldAPI
from worldforge.scenarios import ScenarioSpec
from worldforge.world import WorldState


@dataclass
class GateScore:
    name: str
    passed: bool
    score: float  # [0.0, 1.0]
    diagnostics: list[str] = field(default_factory=list)


@dataclass
class VerificationResult:
    scenario_id: str
    passed_all: bool
    reward: float
    gates: dict[str, GateScore]
    avg_tick_ms: float = 0.0
    replay_frames: list[dict[str, Any]] = field(default_factory=list)

    def format_feedback(self) -> str:
        """Render concise, actionable simulator diagnostics for multi-turn RL."""
        lines = [
            f"[WorldForge Verifier | {self.scenario_id}] "
            f"reward={self.reward:.3f} | passed_all={self.passed_all} | avg_tick={self.avg_tick_ms:.3f}ms"
        ]
        for key, g in self.gates.items():
            status = "PASS" if g.passed else "FAIL"
            lines.append(f"  - Gate '{key}': {status} ({g.score:.2f})")
            for msg in g.diagnostics[:4]:
                lines.append(f"      * {msg}")
        if not self.passed_all:
            lines.append("Fix the failing gate(s) above and output a revised `def on_tick(api):` block.")
        return "\n".join(lines)


class RuleVerifier:
    """Runs the 4-gate physics, multi-seed causality, and anti-exploit verification pipeline."""

    # Multi-term reward weights (sum to 1.0)
    W_AST = 0.15
    W_PHYSICS = 0.20
    W_CAUSALITY = 0.45
    W_BALANCE = 0.20
    MAX_TICK_LATENCY_MS = 5.0  # strict real-time 60fps safety budget (16.6ms total frame)

    def __init__(self, seeds: tuple[int, ...] = (11, 29, 47)) -> None:
        self.compiler = SafeRuleCompiler()
        self.seeds = seeds

    def _run_episode(
        self,
        world: WorldState,
        rule_fn: Callable[[SafeWorldAPI], None],
        max_ticks: int,
    ) -> tuple[WorldState, list[str], float]:
        api = SafeWorldAPI(world)
        runtime_errors: list[str] = []
        t0 = time.perf_counter()

        for _ in range(max_ticks):
            api.reset_tick_budget()
            try:
                rule_fn(api)
            except RuleExecutionError as exc:
                runtime_errors.append(f"tick={world.tick}: {exc}")
                break
            except Exception as exc:  # noqa: BLE001
                runtime_errors.append(f"tick={world.tick}: {type(exc).__name__}: {exc}")
                break

            world.step_base_physics()
            if world.invariant_violations:
                break

        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        avg_tick_ms = elapsed_ms / max(1, world.tick)
        return world, runtime_errors, avg_tick_ms

    def verify(
        self,
        scenario: ScenarioSpec,
        raw_code: str,
        capture_replay: bool = False,
    ) -> VerificationResult:
        # ---- Gate 1: AST Safety & Determinism ----
        compiled = self.compiler.compile(raw_code)
        if not compiled.ok or compiled.fn is None:
            gates = {
                "ast_safety": GateScore("ast_safety", False, 0.0, compiled.errors or ["Compile failed."]),
                "physics_conservation": GateScore("physics_conservation", False, 0.0, ["Skipped due to compile error."]),
                "multi_seed_causality": GateScore("multi_seed_causality", False, 0.0, ["Skipped due to compile error."]),
                "balance_anti_exploit": GateScore("balance_anti_exploit", False, 0.0, ["Skipped due to compile error."]),
            }
            return VerificationResult(
                scenario_id=scenario.scenario_id,
                passed_all=False,
                reward=0.0,
                gates=gates,
            )

        gate_ast = GateScore("ast_safety", True, 1.0, [])
        rule_fn = compiled.fn

        # ---- Gate 2 & Gate 3: Multi-Seed Positive + Counterfactual Null Rollouts ----
        physics_issues: list[str] = []
        causality_issues: list[str] = []
        tick_latencies: list[float] = []
        replay_frames: list[dict[str, Any]] = []

        pos_passes = 0
        for idx, seed in enumerate(self.seeds):
            world = scenario.build_positive_world(seed)
            if capture_replay and idx == 0:
                world.record_frames = True
                world.frames.append(world.snapshot())

            final_world, rt_errs, avg_ms = self._run_episode(world, rule_fn, scenario.max_ticks)
            tick_latencies.append(avg_ms)
            if capture_replay and idx == 0:
                replay_frames = final_world.frames

            if rt_errs:
                physics_issues.extend([f"[seed={seed}] {e}" for e in rt_errs])
            if final_world.invariant_violations:
                physics_issues.extend([f"[seed={seed}] {v}" for v in final_world.invariant_violations])

            ok_pos, pos_msgs = scenario.check_positive(final_world)
            if ok_pos and not rt_errs and not final_world.invariant_violations:
                pos_passes += 1
            elif pos_msgs:
                causality_issues.append(f"[seed={seed}] " + "; ".join(pos_msgs))

        # Counterfactual null-trigger rollout (must NOT falsely trigger!)
        null_world = scenario.build_null_world(self.seeds[0])
        null_final, null_errs, null_ms = self._run_episode(null_world, rule_fn, scenario.max_ticks)
        tick_latencies.append(null_ms)
        if null_errs:
            physics_issues.extend([f"[null] {e}" for e in null_errs])
        if null_final.invariant_violations:
            physics_issues.extend([f"[null] {v}" for v in null_final.invariant_violations])
        ok_null, null_msgs = scenario.check_null_no_false_fire(null_final)
        if not ok_null:
            causality_issues.extend([f"[null_counterfactual] {m}" for m in null_msgs])

        avg_tick_ms = sum(tick_latencies) / max(1, len(tick_latencies))
        if avg_tick_ms > self.MAX_TICK_LATENCY_MS:
            physics_issues.append(
                f"Average tick latency {avg_tick_ms:.2f}ms exceeds 60fps safety budget ({self.MAX_TICK_LATENCY_MS}ms)."
            )

        physics_ok = len(physics_issues) == 0
        gate_physics = GateScore(
            "physics_conservation",
            passed=physics_ok,
            score=1.0 if physics_ok else 0.0,
            diagnostics=physics_issues,
        )

        # Causality score: 75% multi-seed positive pass rate + 25% counterfactual non-hallucination
        pos_frac = pos_passes / len(self.seeds)
        null_frac = 1.0 if ok_null else 0.0
        causality_score = 0.75 * pos_frac + 0.25 * null_frac
        causality_ok = (pos_passes == len(self.seeds)) and ok_null
        gate_causality = GateScore(
            "multi_seed_causality",
            passed=causality_ok,
            score=round(causality_score, 4),
            diagnostics=causality_issues,
        )

        # ---- Gate 4: Adversarial Balance & Anti-Exploit Stress Suite ----
        balance_issues: list[str] = []
        stress_world = scenario.build_stress_world(self.seeds[0])
        stress_final, stress_errs, stress_ms = self._run_episode(stress_world, rule_fn, scenario.max_ticks)
        tick_latencies.append(stress_ms)

        if stress_errs:
            balance_issues.extend([f"[stress] {e}" for e in stress_errs])
        if stress_final.invariant_violations:
            balance_issues.extend([f"[stress] {v}" for v in stress_final.invariant_violations])
        if stress_final.friendly_damage_events:
            balance_issues.append(
                f"Friendly-fire violation: rule damaged player/allies {len(stress_final.friendly_damage_events)} time(s)."
            )
        # Anti-exploit check: a single emergent mechanic must NOT one-shot a 500-HP raid boss
        for ent in stress_final.entities.values():
            if ent.kind == "boss" and ent.hp < ent.max_hp * 0.5:
                balance_issues.append(
                    f"Boss exploit detected: '{ent.id}' lost >50% HP ({ent.max_hp - ent.hp:.1f}/{ent.max_hp}) from one emergent rule!"
                )
        # Guard far-away distraction check (if stress world has guard_far)
        if "guard_far" in stress_final.entities and "distracted" in stress_final.entities["guard_far"].tags:
            balance_issues.append(
                "Range balance violation: distant 'guard_far' was pulled across the entire map!"
            )

        balance_ok = len(balance_issues) == 0 and physics_ok
        gate_balance = GateScore(
            "balance_anti_exploit",
            passed=balance_ok,
            score=1.0 if balance_ok else 0.0,
            diagnostics=balance_issues,
        )

        # Gated reward: if physics invariants fail, cap reward tightly so exploits cannot farm partial credit
        raw_reward = (
            self.W_AST * gate_ast.score
            + self.W_PHYSICS * gate_physics.score
            + self.W_CAUSALITY * gate_causality.score
            + self.W_BALANCE * gate_balance.score
        )
        if not physics_ok:
            raw_reward = min(raw_reward, 0.25)

        gates = {
            "ast_safety": gate_ast,
            "physics_conservation": gate_physics,
            "multi_seed_causality": gate_causality,
            "balance_anti_exploit": gate_balance,
        }
        passed_all = all(g.passed for g in gates.values())
        return VerificationResult(
            scenario_id=scenario.scenario_id,
            passed_all=passed_all,
            reward=round(raw_reward, 4),
            gates=gates,
            avg_tick_ms=round(sum(tick_latencies) / max(1, len(tick_latencies)), 4),
            replay_frames=replay_frames,
        )
