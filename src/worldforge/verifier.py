"""4-Gate Physics, Causal Ordering, Single-Factor Counterfactual, and Balance Verifier."""

from __future__ import annotations

import time
import traceback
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
    reward: float  # [0.0, 1.0] base verifier reward
    gates: dict[str, GateScore]
    avg_tick_ms: float = 0.0
    replay_frames: list[dict[str, Any]] = field(default_factory=list)

    def format_feedback(self, generic_only: bool = False) -> str:
        """Render diagnostic feedback for multi-turn RL (supports diagnostic ablation toggle)."""
        if generic_only:
            if self.passed_all:
                return "Passed all verification gates."
            return "Verification failed. Please fix your `def on_tick(api):` implementation and try again."

        lines = [
            f"[WorldForge Verifier | {self.scenario_id}] "
            f"base_score={self.reward:.3f} | passed_all={self.passed_all} | avg_tick={self.avg_tick_ms:.3f}ms"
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
    """Runs AST safety, physics conservation, temporal multi-seed causality + single-factor counterfactuals, and stress checks."""

    W_AST = 0.15
    W_PHYSICS = 0.20
    W_CAUSALITY = 0.45
    W_BALANCE = 0.20
    MAX_TICK_LATENCY_MS = 5.0

    def __init__(self, seeds: tuple[int, ...] = (11, 29, 47)) -> None:
        self.compiler = SafeRuleCompiler()
        self.seeds = seeds

    def _format_runtime_exc(self, tick: int, exc: Exception, source: str) -> str:
        """Attach exact rule line number and offending snippet (standard traceback, zero answer leakage)."""
        tb_entries = traceback.extract_tb(exc.__traceback__)
        rule_lineno: int | None = None
        for frame in reversed(tb_entries):
            if frame.filename == "<emergent_rule>":
                rule_lineno = frame.lineno
                break
        if rule_lineno is not None and source:
            lines = source.splitlines()
            if 1 <= rule_lineno <= len(lines):
                snippet = lines[rule_lineno - 1].strip()
                if len(snippet) > 90:
                    snippet = snippet[:87] + "..."
                if isinstance(exc, RuleExecutionError):
                    return f"tick={tick} line {rule_lineno} (`{snippet}`): {exc}"
                return f"tick={tick} line {rule_lineno} (`{snippet}`): {type(exc).__name__}: {exc}"
        if isinstance(exc, RuleExecutionError):
            return f"tick={tick}: {exc}"
        return f"tick={tick}: {type(exc).__name__}: {exc}"

    def _run_episode(
        self,
        world: WorldState,
        rule_fn: Callable[[SafeWorldAPI], None],
        max_ticks: int,
        source: str = "",
    ) -> tuple[WorldState, list[str], float]:
        api = SafeWorldAPI(world)
        runtime_errors: list[str] = []
        t0 = time.perf_counter()

        for _ in range(max_ticks):
            api.reset_tick_budget()
            try:
                rule_fn(api)
            except Exception as exc:  # noqa: BLE001
                runtime_errors.append(self._format_runtime_exc(world.tick, exc, source))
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

        # ---- Gate 2 & Gate 3: Multi-Seed Positive + Single-Factor Counterfactuals ----
        physics_issues: list[str] = []
        causality_issues: list[str] = []
        tick_latencies: list[float] = []
        replay_frames: list[dict[str, Any]] = []

        pos_scores: list[float] = []
        pos_full_passes = 0
        for idx, seed in enumerate(self.seeds):
            world = scenario.build_positive_world(seed)
            if capture_replay and idx == 0:
                world.record_frames = True
                world.frames.append(world.snapshot())

            final_world, rt_errs, avg_ms = self._run_episode(
                world, rule_fn, scenario.max_ticks, source=compiled.source
            )
            tick_latencies.append(avg_ms)
            if capture_replay and idx == 0:
                replay_frames = final_world.frames

            if rt_errs:
                physics_issues.extend([f"[seed={seed}] {e}" for e in rt_errs])
            if final_world.invariant_violations:
                physics_issues.extend([f"[seed={seed}] {v}" for v in final_world.invariant_violations])

            pos_frac, pos_msgs = scenario.check_positive(final_world)
            if rt_errs or final_world.invariant_violations:
                pos_scores.append(0.0)
            else:
                pos_scores.append(pos_frac)
                if pos_frac >= 0.999 and not pos_msgs:
                    pos_full_passes += 1
            if pos_msgs:
                causality_issues.append(f"[seed={seed}] " + "; ".join(pos_msgs))

        # Single-factor counterfactual suite
        cf_passes = 0
        for cf in scenario.counterfactuals:
            cf_world = cf.build_world(self.seeds[0])
            cf_final, cf_errs, cf_ms = self._run_episode(
                cf_world, rule_fn, scenario.max_ticks, source=compiled.source
            )
            tick_latencies.append(cf_ms)
            if cf_errs:
                physics_issues.extend([f"[{cf.name}] {e}" for e in cf_errs])
            if cf_final.invariant_violations:
                physics_issues.extend([f"[{cf.name}] {v}" for v in cf_final.invariant_violations])
            ok_cf, cf_msgs = cf.check(cf_final)
            if ok_cf and not cf_errs and not cf_final.invariant_violations:
                cf_passes += 1
            elif cf_msgs:
                causality_issues.extend([f"[{cf.name}] {m}" for m in cf_msgs])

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

        # Positive temporal causality (65%) + single-factor counterfactual precision (35%)
        mean_pos = sum(pos_scores) / max(1, len(pos_scores))
        cf_frac = cf_passes / max(1, len(scenario.counterfactuals))
        # Do not reward a no-op rule via counterfactuals alone: gate counterfactual credit on >0 positive progress!
        effective_cf = cf_frac if mean_pos > 0.0 else 0.0
        causality_score = 0.65 * mean_pos + 0.35 * effective_cf
        causality_ok = (pos_full_passes == len(self.seeds)) and (cf_passes == len(scenario.counterfactuals))
        gate_causality = GateScore(
            "multi_seed_causality",
            passed=causality_ok,
            score=round(causality_score, 4),
            diagnostics=causality_issues,
        )

        # ---- Gate 4: Adversarial Balance & Anti-Exploit Stress Suite ----
        balance_issues: list[str] = []
        stress_world = scenario.build_stress_world(self.seeds[0])
        stress_final, stress_errs, stress_ms = self._run_episode(
            stress_world, rule_fn, scenario.max_ticks, source=compiled.source
        )
        tick_latencies.append(stress_ms)

        if stress_errs:
            balance_issues.extend([f"[stress] {e}" for e in stress_errs])
        if stress_final.invariant_violations:
            balance_issues.extend([f"[stress] {v}" for v in stress_final.invariant_violations])
        if stress_final.friendly_damage_events:
            balance_issues.append(
                f"Friendly-fire violation: rule damaged player/allies {len(stress_final.friendly_damage_events)} time(s)."
            )
        for ent in stress_final.entities.values():
            if ent.kind == "boss" and ent.hp < ent.max_hp * 0.5:
                balance_issues.append(
                    f"Boss exploit detected: '{ent.id}' lost >50% HP ({ent.max_hp - ent.hp:.1f}/{ent.max_hp})!"
                )
        if "guard_far" in stress_final.role_bindings:
            gf = stress_final.entities[stress_final.role_bindings["guard_far"]]
            if "distracted" in gf.tags:
                balance_issues.append("Range balance violation: distant guard was pulled across the entire map!")

        # Gate balance credit on non-trivial positive progress & counterfactual precision (blocks unconditional trigger exploits!)
        cf_all_failed = len(scenario.counterfactuals) > 0 and cf_passes == 0
        if cf_all_failed and mean_pos > 0.0:
            balance_issues.append("Unconditional trigger exploit: rule failed every single-factor counterfactual.")
        balance_ok = len(balance_issues) == 0 and physics_ok and mean_pos > 0.0
        balance_score = 1.0 if balance_ok else (0.25 if (cf_all_failed and physics_ok and mean_pos > 0.0 and len(balance_issues) == 1) else 0.0)
        gate_balance = GateScore(
            "balance_anti_exploit",
            passed=balance_ok,
            score=balance_score,
            diagnostics=balance_issues if balance_issues else ([] if mean_pos > 0.0 else ["No emergent behavior executed (no-op)."]),
        )

        # Also gate physics score on non-noop so `def on_tick(api): pass` stays strictly low (~0.15)
        if mean_pos == 0.0 and physics_ok:
            gate_physics = GateScore(
                "physics_conservation",
                passed=True,
                score=0.25,
                diagnostics=["Rule compiled and ran without error, but produced zero causal progress (no-op)."],
            )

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
