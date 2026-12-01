"""Unit and end-to-end verification tests for WorldForge-RL."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from worldforge.halo_env import WorldForgeRLEnvironment, export_halo_jsonl
from worldforge.sandbox_compiler import SafeRuleCompiler
from worldforge.scenarios import SCENARIOS
from worldforge.verifier import RuleVerifier


class TestWorldForgeSafetyAndVerifier(unittest.TestCase):
    def setUp(self) -> None:
        self.compiler = SafeRuleCompiler()
        self.verifier = RuleVerifier()

    def test_ast_blocks_imports_dunders_and_while(self) -> None:
        bad_snippets = [
            "import os\ndef on_tick(api):\n    pass",
            "def on_tick(api):\n    x = ().__class__.__mro__",
            "def on_tick(api):\n    while True:\n        pass",
            "def on_tick(api):\n    eval('1+1')",
            "def on_tick(api):\n    open('secret.txt')",
        ]
        for snippet in bad_snippets:
            res = self.compiler.compile(snippet)
            self.assertFalse(res.ok, f"Expected AST rejection for:\n{snippet}")

    def test_all_reference_rules_pass_all_four_gates(self) -> None:
        for sid, spec in SCENARIOS.items():
            res = self.verifier.verify(spec, spec.reference_rule)
            self.assertTrue(
                res.passed_all,
                f"Reference rule failed for {sid}:\n{res.format_feedback()}",
            )
            self.assertAlmostEqual(res.reward, 1.0, places=3)
            self.assertLess(res.avg_tick_ms, 5.0)

    def test_all_naive_buggy_rules_fail(self) -> None:
        for sid, spec in SCENARIOS.items():
            res = self.verifier.verify(spec, spec.naive_buggy_rule)
            self.assertFalse(
                res.passed_all,
                f"Expected naive buggy rule to fail for {sid}, but it passed!",
            )
            self.assertLess(res.reward, 0.8)

    def test_remote_god_mode_exploit_is_capped(self) -> None:
        spec = SCENARIOS["S01_torch_goblin_courier"]
        res = self.verifier.verify(spec, spec.naive_buggy_rule)
        self.assertFalse(res.gates["physics_conservation"].passed)
        self.assertLessEqual(res.reward, 0.25)

    def test_multiturn_rl_env_recovery_and_whitecircle_export(self) -> None:
        env = WorldForgeRLEnvironment(max_turns=4)
        spec = SCENARIOS["S02_frost_puddle_charge"]
        messages = env.reset(spec.scenario_id)
        self.assertEqual(len(messages), 2)

        fb1, r1, done1, info1 = env.step(spec.naive_buggy_rule)
        self.assertFalse(done1)
        self.assertFalse(info1["passed_all"])
        self.assertIn("FAIL", fb1)
        self.assertLess(r1, 0.9)

        fb2, r2, done2, info2 = env.step(spec.reference_rule)
        self.assertTrue(done2)
        self.assertTrue(info2["passed_all"])
        self.assertGreaterEqual(r2, 0.99)
        self.assertIn("PASS", fb2)

        traj = env.export_whitecircle_trajectory()
        self.assertTrue(traj["final_passed"])
        self.assertEqual(traj["scenario_id"], spec.scenario_id)
        self.assertGreaterEqual(len(traj["messages"]), 4)

    def test_export_halo_jsonl_and_replay_capture(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "prompts.jsonl"
            n = export_halo_jsonl(out)
            self.assertEqual(n, len(SCENARIOS))
            lines = out.read_text(encoding="utf-8").strip().splitlines()
            self.assertEqual(len(lines), len(SCENARIOS))
            first = json.loads(lines[0])
            self.assertIn("messages", first)

        spec = SCENARIOS["S01_torch_goblin_courier"]
        res = self.verifier.verify(spec, spec.reference_rule, capture_replay=True)
        self.assertTrue(res.passed_all)
        self.assertGreater(len(res.replay_frames), 10)


if __name__ == "__main__":
    unittest.main()
