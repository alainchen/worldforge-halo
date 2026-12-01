# WorldForge-RL

**Physics- & Balance-Verified Open-Rule Runtime Compiler for Emergent Game Worlds on [Halo](https://github.com/whitecircle/halo)**

Built for the **White Circle Halo Post-Training Competition (Dec 1–10, 2026)**.

---

## Why This Exists (First Principles)

Modern interactive worlds are trapped between two broken extremes:

1. **Deterministic Game Engines (UE5 Mass AI / Smart Objects / StateTree / GTA-style scripts):**
   Run at a rock-solid 60 FPS with strict physical consistency, **but only support interactions a designer explicitly pre-authored in an enum table**. If a player tries an unscripted idea (*"tie a lit torch to a fleeing goblin so it ignites enemy oil barrels"* or *"freeze a rain puddle under a charging brute so it loses traction and smashes a cracked pillar"*), the engine does nothing.
2. **Pure Text / Chatbot AI Games (AI Dungeon / Generative Agents):**
   Accept any player idea, **but hallucinate freely with zero physics conservation, zero game balance, and zero deterministic engine execution** — and 30B LLMs cannot sit inside a 16ms (60 FPS) real-time game frame loop.

**WorldForge-RL resolves the mismatch by placing the post-trained model where it actually belongs:**
as an **Asynchronous Emergent Mechanic Compiler** verified inside a deterministic headless physics & balance sandbox.

```text
Unscripted Player Idea + World Smart-Object Registry
                       │
                       ▼
   [Post-Trained Local LLM (e.g. Muse Glimmer 30B, LoRA)]
     Compiles `def on_tick(api):` via SafeWorldAPI
                       │
                       ▼
   ┌────────────────────────────────────────────────────────┐
   │  4-Gate Headless Physics & Balance Verifier (<1 ms)    │
   │  1. AST Safety Gate     (no imports / while / dunders) │
   │  2. Physics Gate        (caps, range, 60fps op budget) │
   │  3. Multi-Seed + Null   (randomized pos + no false-on) │
   │  4. Anti-Exploit Stress (zero friendly-fire / 1-shots) │
   └───────────┬───────────────────────────────┬────────────┘
               │ FAIL: Pinpoint Tick Logs      │ PASS: 60fps Hot-Inject
               ▼                               ▼
   Halo Async Multi-Turn GRPO Loop      Live Engine + Web Replay
   (+ White Circle Trajectory Policy)   (Lovable / Three.js)
```

---

## Key Components

* **Deterministic Headless World ([`src/worldforge/world.py`](src/worldforge/world.py))**: Sub-millisecond 2D/2.5D physics, friction/momentum, line-of-sight occlusion, attachments, wind advection, collision speed events, and JSON frame replay export.
* **AST-Safe Rule Compiler & `SafeWorldAPI` ([`src/worldforge/sandbox_compiler.py`](src/worldforge/sandbox_compiler.py))**: Static AST whitelist (zero imports, zero `while` loops, zero private/dunder access) paired with bounded physical actuators enforcing proximity, single-hit damage caps, spawn limits, and per-tick CPU op budgets.
* **4-Gate Verifier ([`src/worldforge/verifier.py`](src/worldforge/verifier.py))**:
  * **Gate 1 (`ast_safety`)**: Safe deterministic compilation.
  * **Gate 2 (`physics_conservation`)**: Zero NaN/Inf, zero invariant/range/damage-cap/spam violations, strict `< 5ms/tick` latency budget.
  * **Gate 3 (`multi_seed_causality`)**: Evaluates across randomized spatial seeds (defeating hardcoded coordinates) **plus** a counterfactual *null-trigger* world (defeating blind rule firing when physical prerequisites are absent).
  * **Gate 4 (`balance_anti_exploit`)**: Adversarial stress rollout checking zero friendly-fire damage, no raid-boss one-shot exploits, and bounded perception/effect ranges.
* **WorldForgeBench Starter Suite ([`src/worldforge/scenarios.py`](src/worldforge/scenarios.py))**: 6 unscripted player creativity scenarios spanning attachment & combustion, ice-friction momentum & structural collapse, affordance coin-bait traps, conductive water arc lightning, wind-advected smoke LOS ambushes, and acoustic stealth lures.
* **Halo Multi-Turn RL Adapter ([`src/worldforge/halo_env.py`](src/worldforge/halo_env.py)) & Config ([`configs/halo_grpo_muse_glimmer.yaml`](configs/halo_grpo_muse_glimmer.yaml))**: Pure-text multi-turn compile → simulate → diagnose → refine loop built natively for `DistributedAsyncEnvironmentalGRPOTrainer` (`text_only_model: true`) and White Circle trajectory policy grading.

---

## Quickstart (Zero External Dependencies)

Requires Python 3.11+.

```bash
# 1. Run the 2-turn demo (buggy shortcut -> temporal causal diagnostics -> verified rule)
PYTHONPATH=src python -m worldforge.cli demo

# 2. Calibrate monotonic reward ordering across all scenarios (Buggy < Empty < Partial < T2-Pass < T1-Pass)
PYTHONPATH=src python -m worldforge.cli calibrate-rewards

# 3. Run secret-free deterministic offline evaluation (3 fixed seeds, zero private API tokens)
PYTHONPATH=src python -m worldforge.cli eval --preset reference --split all --seeds 11,29,47

# 4. Export Halo-ready train/dev JSONL prompt datasets
PYTHONPATH=src python -m worldforge.cli export-dataset --split train --output data/worldforge_train.jsonl
PYTHONPATH=src python -m worldforge.cli export-dataset --split dev --output data/worldforge_dev.jsonl

# 5. Export 60fps-ready JSON replay frames for web viewer (Lovable / Three.js)
PYTHONPATH=src python -m worldforge.cli export-replay --scenario S02_frost_puddle_charge --output replays/s02_replay.json

# 6. Run full unit, security, counterfactual & reward-calibration test suite
PYTHONPATH=src python -m unittest discover -s tests -v
```

*(On Windows PowerShell, set `$env:PYTHONPATH="src"` before running `python -m ...`, or install editably with `pip install -e .`.)*

### Run on Google Colab (Single A100/H100 Smoke Test & Real Model Rollouts)

Open [`notebooks/colab_worldforge_lab.ipynb`](https://colab.research.google.com/github/alainchen/worldforge-halo/blob/main/notebooks/colab_worldforge_lab.ipynb) directly in Google Colab to inspect `whitecircle/halo`'s `competition` branch, run real 2-turn multi-sample rollouts (including specific diagnostics vs. generic retry ablation), and verify single-GPU LoRA update + reload + secret-free offline eval.

---

## Competition Tracks Targeted

* **Meta (`Best Muse post-training`)**: Post-training `Muse Glimmer 30B` (`text_only_model: true` + LoRA) to compile physics- and balance-verified emergent mechanics for local game-dev workflows.
* **White Circle (`Best use of White Circle`)**: Multi-turn trajectory policy grading ensuring the compiler genuinely incorporates simulator diagnostics and avoids reward hacking.
* **Modal (`Best use of Modal`)**: Parallel serverless sandboxes scaling multi-seed & adversarial stress verification during async GRPO rollouts.
* **Lovable (`Best use of Lovable`)**: Interactive side-by-side web sandbox replaying base-model failures vs. Halo-trained compiled mechanics live in the browser.

---

## License

Apache-2.0
