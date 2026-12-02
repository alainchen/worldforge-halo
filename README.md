# WorldForge-RL

**Physics- & Balance-Verified Open-Rule Runtime Compiler for Living Game Worlds on [Halo 1.3.0](https://github.com/whitecircle/halo)**

Built for the **White Circle Halo Post-Training Competition (Dec 1–10, 2026)**.

---

## Motivation (First Principles)

Interactive game worlds sit between two failure modes:

1. **Deterministic Engines (Smart Objects / StateTree / scripted triggers):**
   Run cleanly at 60 FPS with consistent physics, **but only execute interactions a designer explicitly enumerated**. Unscripted player creativity (*"freeze the river under a charging brute so it smashes a cracked watchtower"*, *"tie a lit torch to a fleeing goblin running into a dark crypt"*) fails silently.
2. **Text / Chatbot AI Worlds:**
   Accept arbitrary player ideas, **but hallucinate without physics conservation, balance bounds, or sub-millisecond deterministic execution**.

**WorldForge-RL** trains a model via **Cold-Start SFT + 2-Turn Async Environmental GRPO on Halo 1.3.0** to act as an **Asynchronous Emergent Mechanic Compiler**: given an unscripted player idea and Smart-Object/terrain registry, it compiles a deterministic, AST-safe `def on_tick(api):` rule (~0.02 ms/tick) verified across randomized seeds, single-factor counterfactuals, adversarial stress tests, and **Order-2 Living-World Ecological Ripples**.

```text
Unscripted Player Idea + Shared Terrain Zones & Smart-Object Registry
                                  │
                                  ▼
     [Post-Trained LLM: Cold-Start SFT -> Halo 2-Turn Async GRPO]
          Compiles `def on_tick(api):` via bounded SafeWorldAPI
                                  │
                                  ▼
   ┌──────────────────────────────────────────────────────────────┐
   │  4-Gate Deterministic Physics & Balance Verifier (~0.03ms)   │
   │  1. AST Safety       (no imports / while / dunders / I/O)    │
   │  2. Physics & Line#  (caps, range, 60fps op budget, trace)   │
   │  3. Multi-Seed + CF  (opaque IDs, temporal chain, Order-2)   │
   │  4. Anti-Exploit     (no friendly fire, cumulative DoT cap)  │
   └──────────────┬───────────────────────────────┬───────────────┘
                  │ FAIL: Pinpoint Line/Causal    │ PASS: 60fps Hot-Inject
                  ▼       Diagnostics             ▼
     Halo 1.3.0 DistributedAsyncEnvironmentalGRPOTrainer  Interactive 2D Replay
     (+ optional White Circle trajectory policy)          (`viewer/index.html`)
```

---

## Core Thesis: World-Law Substrates & Order-2 Living-World Ripples

A narrow local shortcut can fake Order-1 (*"push the brute into the pillar"*), while leaving the shared game world unchanged. **WorldForgeBench v2** tests whether a compiled rule updates the **shared physical terrain substrate** via `api.transform_zone(...)` or physical effects so **unmentioned autonomous ecosystem actors** react naturally over continued simulation ticks:

| Shared World Substrate | Order-1 Player Intent | Unscripted Order-2 Ecological Ripple |
| :--- | :--- | :--- |
| **Terrain Ice** (`impassable_water → walkable_ice`) | Freeze river so charging heavy unit slides into cracked pillar | Stranded autonomous `scavenger` crosses the frozen river to reach East Bank `food_cache` |
| **Illumination** (`dark_zone → lit_zone`) | Ignite brazier or carry lit torch into dark crypt | Light-sensitive `night_stalker` flees newly illuminated crypt to shadow den |
| **Structural Chokepoint** (`blocked_path`, `solid_cover`) | Collapse overhang/viaduct onto charging enemy or trap | Autonomous `patrol_raider` is physically cut off by rubble; fleeing `villager` escapes |
| **Atmospheric & Acoustic** (`smoke_zone`, `acoustic`) | Drift wind-driven smoke across courtyard + ring bell | Cautious `scout` slips past blinded archer & distracted guard; skittish `herd` scatters |

---

## WorldForgeBench v2.1 (160 Scenarios, Strict Zero-Leakage Split & Unhinted Intents)

Split strictly by **causal combination** (no reskins across splits) with **unhinted natural-language `player_intent`s** (zero backticks or snake_case tag spoilers in player instructions), calibrated so every scenario satisfies monotonic reward ordering `Empty (0.180) < Buggy <= 0.516 < Partial < Turn-2 Pass (0.900) < Turn-1 Pass (1.000)`:

* **`train` (146 scenarios)** — 18 handcrafted (`S01–S04`, `T01–T14`) + **128 procedural train variants (`P001–P128`)** ([`src/worldforge/procedural.py`](src/worldforge/procedural.py), [`data/worldforge_train.jsonl`](data/worldforge_train.jsonl), [`data/worldforge_sft_train.jsonl`](data/worldforge_sft_train.jsonl)): spans all 4 cardinal orientations (`east`, `west`, `north`, `south`), domain-randomized lexicons strictly disjoint from Dev/Test nouns, distractor entities, varied physical thresholds, and all 4 single-substrate ecological laws (`428` verifier-checked multi-turn SFT trajectories).
* **`dev` (6 scenarios)** — `S05–S07` + `D08–D10` ([`data/worldforge_dev.jsonl`](data/worldforge_dev.jsonl)): unseen cross-mechanic combinations (mobile torch courier illuminating dark crypt `D08`, coin trap collapsing viaduct to block pursuit `D09`, dual wind-smoke + acoustic bell stealth `D10`).
* **`test` — Sealed (8 scenarios)** — `X01–X08` ([`data/worldforge_test_sealed.jsonl`](data/worldforge_test_sealed.jsonl)): permanently held out until final freeze; includes twin-zone manipulation (`X05`) and the **Twin-Substrate Frozen Crypt Capstone (`X08`)** verifying two independent ecological ripples under independent single-factor counterfactuals.

---

## Early Empirical Progress (Unseen `dev` Split, Zero Leakage)

Evaluated with `Qwen/Qwen2.5-Coder-7B-Instruct` (4-bit NF4, greedy `temp=0.0`, 2-turn verifier loop) on all 6 unseen `dev` scenarios (`S05–S07`, `D08–D10`):

| Model Stage | Training Data | Dev Mean Reward | Paired W / T / L | Notable Qualitative Behavior on Unseen Dev |
| :--- | :--- | :---: | :---: | :--- |
| **Base 7B** | None | `0.142` | — | Crashes at tick 0 (`tag="player"` `IndexError`, hallucinated APIs), `Order-2 = 0/4` |
| **+ Cold-Start LoRA SFT** | 90 Train-only last-turn-masked seqs (`3 ep`) | **`0.281` (+98%)** | **`4W / 2T / 0L`** | Zero runtime crashes; **`S07` jumps `0.135 → 0.834` (100% Order-2 Scavenger Crossing passed!)**; `D08` autonomously composes `z.contains(t.x, t.y) -> transform_zone(crypt, lit_zone)` |
| **+ Halo 2-Turn Async GRPO** | `data/worldforge_train.jsonl` | *Next (Day 1–2)* | *Next* | Eliminates remaining 1-token precision slips & sharpens Turn-2 diagnostic self-repair |

---

## Quickstart (Core Engine: Zero External Dependencies)

Requires Python 3.11+. All core simulation, verification, reward calibration, and offline evaluation commands run with zero third-party packages and zero private API tokens:

```bash
# 1. Run 2-turn compile -> diagnose -> refine demo
PYTHONPATH=src python -m worldforge.cli demo

# 2. Verify monotonic reward calibration across all 160 scenarios (~2s)
PYTHONPATH=src python -m worldforge.cli calibrate-rewards

# 3. Secret-free deterministic offline evaluation (3 fixed seeds)
PYTHONPATH=src python -m worldforge.cli eval --preset reference --split dev --seeds 11,29,47

# 4. Build verified Train-only Cold-Start SFT dataset (428 trajectories across 146 train scenarios, 0 dev/test leakage)
PYTHONPATH=src python scripts/build_sft_dataset.py

# 5. Export 4-substrate side-by-side web replay pack for `viewer/index.html`
PYTHONPATH=src python -m worldforge.cli export-replay \
    --scenario S07_living_river_ripple,D08_dark_crypt_torch_carrier,D09_collapse_bridge_cut_pursuit,D10_wind_mist_courtyard_stealth \
    --output viewer/worldforge_replays.js

# 6. Run full test suite (14 tests: AST safety, counterfactuals, Order-2 ripples, unhinted intents, procedural zero-leakage, Halo contract)
PYTHONPATH=src python -m unittest discover -s tests -v
```

### Halo 1.3.0 Training (Modal Serverless / Hopper & Blackwell Nodes)

* **Stage 1 — Cold-Start SFT** ([`configs/halo_sft_coldstart.yaml`](configs/halo_sft_coldstart.yaml), `train_on_last_assistant_only: true`):
  ```bash
  modal run scripts/modal_launch_halo.py::run_sft --model-id Qwen/Qwen3-4B-Instruct-2507
  ```
* **Stage 2 — 2-Turn Async Environmental GRPO** ([`scripts/train_worldforge_halo.py`](scripts/train_worldforge_halo.py), [`configs/halo_grpo_baseline_verified.yaml`](configs/halo_grpo_baseline_verified.yaml)):
  ```bash
  modal run scripts/modal_launch_halo.py::run_grpo --model-id /mnt/halo/checkpoints/worldforge-sft-qwen3-4b --max-steps 20
  ```
* **Single-GPU Local / Colab Cold-Start SFT + Paired Dev Eval**:
  ```bash
  PYTHONPATH=src python scripts/train_coldstart_sft.py \
      --model Qwen/Qwen2.5-Coder-7B-Instruct \
      --dataset data/worldforge_sft_train.jsonl \
      --epochs 2 --eval-each-epoch --eval-dev
  ```

---

## Repository Layout

* `src/worldforge/world.py` — Deterministic headless 2D physics, shared `WorldZone` substrates, and autonomous ecological agents.
* `src/worldforge/sandbox_compiler.py` — AST whitelist compiler & physics-bounded `SafeWorldAPI`.
* `src/worldforge/verifier.py` — 4-gate verifier with line-numbered runtime tracebacks & anti-exploit guards.
* `src/worldforge/scenarios.py`, `scenarios_train.py`, `scenarios_eval.py`, `procedural.py` — 160-scenario `WorldForgeBench v2.1` (`146 train [18 handcrafted + 128 procedural] / 6 dev / 8 sealed test`) with unhinted natural-language intents.
* `src/worldforge/halo_env.py` — Native Halo 1.3.0 `EnvironmentBase` adapter (`_reset_single`, `_step_single`, `_grade_episode`, `rollout_metrics`).
* `configs/` — Halo 1.3.0 SFT & Environmental GRPO flat YAML configs.
* `scripts/` — Train-only SFT builder, last-turn-masked LoRA trainer, Halo GRPO launcher, Modal serverless runner, local rollout/Q2 ablation runner.
* `viewer/` — Side-by-side 4-substrate HTML5 Canvas replay explorer (`index.html` + `worldforge_replays.js`).

## License

Apache-2.0
