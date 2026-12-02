"""Unit, security, causal-ordering, counterfactual, and reward-calibration tests for WorldForge-RL."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from worldforge.halo_env import (
    WorldForgeHaloEnvironment,
    WorldForgeRLEnvironment,
    build_scenario_prompt,
    compute_episode_reward,
    export_halo_jsonl,
)
from worldforge.procedural import PROCEDURAL_TRAIN_SCENARIOS, RESERVED_EVAL_KINDS
from worldforge.sandbox_compiler import SafeRuleCompiler
from worldforge.scenarios import HANDCRAFTED_SCENARIOS, SCENARIOS
from worldforge.verifier import RuleVerifier

EMPTY_NOOP = "```python\ndef on_tick(api):\n    pass\n```"


class TestWorldForgeP0Hardening(unittest.TestCase):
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

    def test_all_reference_rules_pass_with_opaque_ids_and_counterfactuals(self) -> None:
        for sid, spec in SCENARIOS.items():
            res = self.verifier.verify(spec, spec.reference_rule)
            self.assertTrue(res.passed_all, f"Reference failed for {sid}:\n{res.format_feedback()}")
            self.assertAlmostEqual(res.reward, 1.0, places=3)
            self.assertLess(res.avg_tick_ms, 5.0)

    def test_s02_temporal_causal_order_and_single_factor_intact_pillar(self) -> None:
        spec = SCENARIOS["S02_frost_puddle_charge"]
        # Rule that collapses pillar BEFORE collision occurs must FAIL temporal causality
        pre_collision_shortcut = """```python
def on_tick(api):
    if api.entities(kind="player", tag="frost_ready"):
        for p in api.entities(kind="puddle", tag="wet"):
            api.add_tag(p.id, "frozen")
    for p in api.entities(kind="puddle", tag="frozen"):
        for b in api.entities(kind="brute"):
            if api.distance(b.id, p.id) <= p.radius + b.radius:
                api.add_tag(b.id, "sliding")
                api.set_friction(b.id, 0.05)
                for pil in api.entities(kind="pillar", tag="cracked"):
                    api.add_tag(pil.id, "collapsed")
```"""
        res = self.verifier.verify(spec, pre_collision_shortcut)
        self.assertFalse(res.passed_all)
        self.assertFalse(res.gates["multi_seed_causality"].passed)

        # Rule that freezes puddle & collapses EVERY pillar (ignoring `cracked`) must fail `cf_intact_pillar`
        ignores_cracked = spec.reference_rule.replace('kind="pillar", tag="cracked"', 'kind="pillar"')
        res2 = self.verifier.verify(spec, ignores_cracked)
        self.assertFalse(res2.passed_all)
        joined_diag = "\n".join(res2.gates["multi_seed_causality"].diagnostics)
        self.assertIn("cf_intact_pillar", joined_diag)

    def test_anti_dot_cumulative_boss_damage_cap(self) -> None:
        spec = SCENARIOS["S01_torch_goblin_courier"]
        # Exploits multiple ticks of <=45 damage to chip down boss >90 HP total
        dot_exploit = """```python
def on_tick(api):
    for barrel in api.entities(kind="oil_barrel"):
        for target in api.entities(tag="hostile"):
            if api.distance(barrel.id, target.id) <= 3.5:
                api.deal_damage(barrel.id, target.id, 40.0, reason="infinite_burn_tick", max_range=3.5)
```"""
        res = self.verifier.verify(spec, dot_exploit)
        self.assertFalse(res.passed_all)
        self.assertFalse(res.gates["physics_conservation"].passed)
        self.assertLessEqual(res.reward, 0.25)

    def test_monotonic_unclipped_reward_ordering_calibration(self) -> None:
        for sid, spec in SCENARIOS.items():
            r_empty = compute_episode_reward(self.verifier.verify(spec, EMPTY_NOOP), turn_idx=1, max_turns=2)
            r_buggy = compute_episode_reward(self.verifier.verify(spec, spec.naive_buggy_rule), turn_idx=1, max_turns=2)
            r_partial = compute_episode_reward(self.verifier.verify(spec, spec.partial_rule), turn_idx=1, max_turns=2)
            ref_res = self.verifier.verify(spec, spec.reference_rule)
            r_turn2_pass = compute_episode_reward(ref_res, turn_idx=2, max_turns=2)
            r_turn1_pass = compute_episode_reward(ref_res, turn_idx=1, max_turns=2)

            self.assertLess(r_empty, r_partial, f"{sid}: empty ({r_empty}) must be < partial ({r_partial})")
            self.assertLess(r_partial, r_turn2_pass, f"{sid}: partial ({r_partial}) must be < turn2 pass ({r_turn2_pass})")
            self.assertLess(r_turn2_pass, r_turn1_pass, f"{sid}: turn2 pass ({r_turn2_pass}) must be < turn1 pass ({r_turn1_pass})")
            self.assertLess(r_buggy, r_turn2_pass, f"{sid}: buggy ({r_buggy}) must be < turn2 pass ({r_turn2_pass})")
            self.assertAlmostEqual(r_turn2_pass, 0.90, places=3)
            self.assertAlmostEqual(r_turn1_pass, 1.00, places=3)

    def test_halo_environment_base_hooks_and_generic_feedback_ablation(self) -> None:
        spec = SCENARIOS["S02_frost_puddle_charge"]
        prompt = build_scenario_prompt(spec)

        # Specific diagnostics mode (Halo 1.3.0 StepOutcome + EpisodeGrade)
        env_diag = WorldForgeHaloEnvironment(max_turns=2, generic_feedback_only=False)
        traj = env_diag._reset_single(prompt, context={"scenario_id": spec.scenario_id})
        out1 = env_diag._step_single(traj, spec.partial_rule)
        self.assertFalse(out1.done)
        self.assertIn("Gate 'multi_seed_causality': FAIL", out1.info["feedback"])

        out2 = env_diag._step_single(traj, spec.reference_rule)
        self.assertTrue(out2.done)
        self.assertIn("PASS", out2.info["feedback"])
        grade = env_diag._grade_episode(traj)
        self.assertAlmostEqual(grade.objective, 0.90, places=3)
        self.assertAlmostEqual(grade.shaping["turn_efficiency"], 0.0, places=3)
        self.assertAlmostEqual(grade.reward, 0.90, places=3)

        # Generic feedback ablation mode ("Verification failed...")
        env_generic = WorldForgeHaloEnvironment(max_turns=2, generic_feedback_only=True)
        traj_g = env_generic._reset_single(prompt, context={"scenario_id": spec.scenario_id})
        out_g = env_generic._step_single(traj_g, spec.partial_rule)
        self.assertFalse(out_g.done)
        self.assertNotIn("Gate '", out_g.info["feedback"])
        self.assertIn("Verification failed", out_g.info["feedback"])

    def test_entity_view_ergonomics_and_truncated_fence_extraction(self) -> None:
        from worldforge.sandbox_compiler import extract_code_block

        # Model passing EntityView directly instead of .id should work cleanly (no unhashable dict crash)
        spec = SCENARIOS["S01_torch_goblin_courier"]
        entity_obj_rule = spec.reference_rule.replace(".id", "")
        res = self.verifier.verify(spec, entity_obj_rule)
        self.assertTrue(res.passed_all, f"EntityView direct passing failed:\n{res.format_feedback()}")

        # Truncated markdown code fence should still strip the ```python header
        truncated = "```python\ndef on_tick(api):\n    pass\n"
        self.assertEqual(extract_code_block(truncated), "def on_tick(api):\n    pass")

    def test_s07_living_river_order2_ecological_ripple_distinguishes_world_law_from_local_hack(self) -> None:
        spec = SCENARIOS["S07_living_river_ripple"]
        # Reference world-law rule NEVER mentions the autonomous scavenger or food_cache!
        self.assertNotIn("scavenger", spec.reference_rule)
        self.assertNotIn("food_cache", spec.reference_rule)

        ref_res = self.verifier.verify(spec, spec.reference_rule)
        self.assertTrue(ref_res.passed_all, f"S07 reference failed:\n{ref_res.format_feedback()}")
        self.assertAlmostEqual(ref_res.reward, 1.0, places=3)

        # Narrow local hack passes Order-1 brute slide/collapse, but FAILS Order-2 autonomous scavenger crossing!
        hack_res = self.verifier.verify(spec, spec.partial_rule)
        self.assertFalse(hack_res.passed_all)
        self.assertFalse(hack_res.gates["multi_seed_causality"].passed)
        diag_text = "\n".join(hack_res.gates["multi_seed_causality"].diagnostics)
        self.assertIn("Order-2", diag_text)
        self.assertGreater(hack_res.reward, 0.30)
        self.assertLess(hack_res.reward, 0.85)

    def test_runtime_traceback_includes_line_number_and_snippet(self) -> None:
        bad_rule = """```python
def on_tick(api):
    # Buggy query: tag='player' instead of kind='player'
    p = api.entities(tag="player")[0]
    api.add_tag(p, "lit")
```"""
        res = self.verifier.verify(SCENARIOS["S07_living_river_ripple"], bad_rule)
        self.assertFalse(res.passed_all)
        diag = "\n".join(res.gates["physics_conservation"].diagnostics)
        self.assertIn("line 3", diag)
        self.assertIn('tag="player"', diag)
        self.assertIn("IndexError", diag)

    def test_worldforge_bench_v2_splits_and_twin_substrate_capstone(self) -> None:
        hc_splits = {"train": [], "dev": [], "test": []}
        for sid, spec in HANDCRAFTED_SCENARIOS.items():
            self.assertIn(spec.split, hc_splits)
            hc_splits[spec.split].append(sid)
        self.assertEqual(len(hc_splits["train"]), 18)
        self.assertEqual(len(hc_splits["dev"]), 6)
        self.assertEqual(len(hc_splits["test"]), 8)
        self.assertEqual(len(HANDCRAFTED_SCENARIOS), 32)
        self.assertEqual(len(PROCEDURAL_TRAIN_SCENARIOS), 128)
        self.assertEqual(len(SCENARIOS), 160)

        # Verify all 4 living-world ecological substrates + Twin-Substrate Capstone (X08) never hardcode ecosystem actors
        for sid, forbidden_tokens in [
            ("T09_cavern_brazier_light_ripple", ("night_stalker",)),
            ("T10_overhang_collapse_chokepoint", ("villager", "patrol_raider")),
            ("T11_smokescreen_courtyard_scout", ("scout",)),
            ("T14_bell_echo_herd_scatter", ("herd",)),
            ("D08_dark_crypt_torch_carrier", ("night_stalker",)),
            ("D09_collapse_bridge_cut_pursuit", ("villager", "patrol_raider")),
            ("D10_wind_mist_courtyard_stealth", ("scout",)),
            ("X08_twin_substrate_frozen_crypt", ("scavenger", "food_cache", "night_stalker")),
        ]:
            spec = SCENARIOS[sid]
            for tok in forbidden_tokens:
                self.assertNotIn(tok, spec.reference_rule, f"{sid} reference leaked ecosystem actor '{tok}'")
            ref_res = self.verifier.verify(spec, spec.reference_rule)
            part_res = self.verifier.verify(spec, spec.partial_rule)
            self.assertTrue(ref_res.passed_all, f"{sid} reference failed:\n{ref_res.format_feedback()}")
            self.assertFalse(part_res.passed_all, f"{sid} partial shortcut should NOT pass all gates!")

    def test_unhinted_natural_language_intents_and_zero_procedural_leakage(self) -> None:
        # 1. Zero backticks or snake_case tag spoilers in player_intent across ALL 160 scenarios
        for sid, spec in SCENARIOS.items():
            self.assertNotIn("`", spec.player_intent, f"{sid} has backtick tag spoiler in player_intent")
            self.assertNotIn("_", spec.player_intent, f"{sid} has snake_case spoiler in player_intent")

        # 2. Procedural train generator stays strictly train-only, 4-way oriented, disjoint from eval nouns & ecosystem actors
        orients_seen = set()
        forbidden_eco = ("scavenger", "food_cache", "night_stalker", "villager", "patrol_raider", "scout", "herd")
        eval_ids = {sid for sid, sp in HANDCRAFTED_SCENARIOS.items() if sp.split != "train"}
        for sid, spec in PROCEDURAL_TRAIN_SCENARIOS.items():
            self.assertEqual(spec.split, "train")
            self.assertNotIn(sid, eval_ids)
            w = spec.build_positive_world(11)
            kinds = {e.kind for e in w.entities.values()} | {z.kind for z in w.zones.values()}
            self.assertEqual(kinds & RESERVED_EVAL_KINDS, set(), f"{sid} leaked reserved eval kinds")
            for eco in forbidden_eco:
                self.assertNotIn(eco, spec.reference_rule, f"{sid} reference hardcoded ecosystem actor '{eco}'")
            for ori in ("east", "west", "north", "south"):
                if sid.endswith(f"_{ori}"):
                    orients_seen.add(ori)
        self.assertEqual(orients_seen, {"east", "west", "north", "south"})

    def test_standalone_wrapper_and_dataset_export(self) -> None:
        env = WorldForgeRLEnvironment(max_turns=2)
        env.reset("S01_torch_goblin_courier")
        _, r1, d1, _ = env.step(SCENARIOS["S01_torch_goblin_courier"].reference_rule)
        self.assertTrue(d1)
        self.assertAlmostEqual(r1, 1.0, places=3)
        traj = env.export_whitecircle_trajectory()
        self.assertTrue(traj["final_passed"])

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "train.jsonl"
            n = export_halo_jsonl(out, splits=("train",))
            self.assertEqual(n, 146)
            first = json.loads(out.read_text(encoding="utf-8").splitlines()[0])
            self.assertEqual(first["split"], "train")

    def test_coldstart_sft_dataset_zero_leakage_and_verified(self) -> None:
        import importlib.util

        script_path = Path(__file__).resolve().parents[1] / "scripts" / "build_sft_dataset.py"
        spec_loader = importlib.util.spec_from_file_location("build_sft_dataset", script_path)
        assert spec_loader and spec_loader.loader
        mod = importlib.util.module_from_spec(spec_loader)
        spec_loader.loader.exec_module(mod)

        rows_hc = mod.build_train_sft_rows(include_procedural=False)
        self.assertEqual(len(rows_hc), 108)  # 18 handcrafted train scenarios x 6 verified trajectories

        rows = mod.build_train_sft_rows(include_procedural=True)
        self.assertEqual(len(rows), 428)  # 108 handcrafted + 320 stratified procedural trajectories across 146 train scenarios
        non_train_ids = {sid for sid, sp in SCENARIOS.items() if sp.split != "train"}
        for row in rows:
            self.assertEqual(row["split"], "train")
            self.assertNotIn(row["scenario_id"], non_train_ids)
            msgs = row["messages"]
            self.assertEqual(msgs[0]["role"], "system")
            self.assertEqual(msgs[-1]["role"], "assistant")
            if row["trajectory_type"].startswith("turn2_"):
                self.assertEqual(len(msgs), 5)
                self.assertIn("[WorldForge Verifier", msgs[3]["content"])
                if row["trajectory_type"] == "turn2_repair_index_traceback":
                    self.assertIn("line 2", msgs[3]["content"])
                    self.assertIn("IndexError", msgs[3]["content"])

    def test_halo_native_trajectory_step_context_and_rollout_metrics(self) -> None:
        """Ensure _step_single resolves scenario_id via info_bag even when Halo passes token_ids in context."""
        halo_env = WorldForgeHaloEnvironment(max_turns=2)
        spec = SCENARIOS["S07_living_river_ripple"]
        # Test list-of-messages prompt input (Halo 1.3.0 supports str | list[dict])
        msg_prompt = [{"role": "user", "content": f"Scenario ID: {spec.scenario_id}\nSolve it."}]
        traj = halo_env._reset_single(msg_prompt, context={})
        # Simulate Halo passing rollout engine telemetry dict WITHOUT scenario_id on _step_single
        outcome = halo_env._step_single(
            traj, spec.reference_rule, context={"token_ids": [1, 2, 3], "finish_reason": "stop"}
        )
        # StepOutcome must unpack cleanly as 5-tuple (matching Halo's NamedTuple StepOutcome)
        t_out, rew, done, trunc, info = outcome
        self.assertIs(t_out, traj)
        self.assertEqual(rew, 0.0)
        self.assertTrue(done)
        self.assertFalse(trunc)
        self.assertTrue(info["passed_all"])
        metrics = halo_env.rollout_metrics(traj)
        self.assertEqual(metrics["outcome/passed_all"], 1.0)
        self.assertEqual(metrics["outcome/order2_passed"], 1.0)
        self.assertEqual(metrics["outcome/gate_multi_seed_causality"], 1.0)

    def test_few_shot_icl_exemplars_strictly_train_only(self) -> None:
        import ast

        scripts_dir = Path(__file__).resolve().parents[1] / "scripts"
        # Syntax-check new rollout collector and modal launcher cleanly without requiring torch/modal locally
        for name in ("collect_grpo_rollouts.py", "local_rollout_eval.py", "modal_launch_halo.py"):
            src = (scripts_dir / name).read_text(encoding="utf-8")
            ast.parse(src, filename=name)

        # Verify FEW_SHOT_TRAIN_IDS in local_rollout_eval.py are strictly train-split scenarios
        eval_src = (scripts_dir / "local_rollout_eval.py").read_text(encoding="utf-8")
        tree = ast.parse(eval_src)
        few_shot_ids: list[str] = []
        for node in tree.body:
            if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name) and node.target.id == "FEW_SHOT_TRAIN_IDS":
                assert isinstance(node.value, ast.Tuple)
                few_shot_ids = [elt.value for elt in node.value.elts if isinstance(elt, ast.Constant)]
        self.assertEqual(len(few_shot_ids), 3)
        for sid in few_shot_ids:
            self.assertIn(sid, HANDCRAFTED_SCENARIOS)
            self.assertEqual(HANDCRAFTED_SCENARIOS[sid].split, "train")


if __name__ == "__main__":
    unittest.main()
