#!/usr/bin/env python
"""Native Halo 1.3.0 Environmental GRPO entry point for WorldForge-RL.

Registers `worldforge` into Halo's environment registry before launching
Halo's `scripts/training/grpo/environmental.py`, so Ray rollout actors and
`DistributedAsyncEnvironmentalGRPOTrainer` resolve `environment_type: worldforge`
natively without modifying Halo's core dependencies.

Usage inside `public.ecr.aws/whitecircle/halo:hopper-1.3.0` (or `:blackwell-1.3.0`):
  # GPU 0: dedicated vLLM rollout server (--return-tokens-as-token-ids)
  # GPU 1+: trainer ranks
  PYTHONPATH=/workspace/worldforge-halo/src:/workspace \
    CUDA_VISIBLE_DEVICES=1 torchrun --nproc_per_node=1 \
    /workspace/worldforge-halo/scripts/train_worldforge_halo.py \
    /workspace/worldforge-halo/configs/halo_grpo_baseline_verified.yaml
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from worldforge.halo_env import register_worldforge_environment


def main() -> None:
    if not register_worldforge_environment("worldforge"):
        raise RuntimeError(
            "Halo 1.3.0 (`halo` package) is not importable in this Python environment. "
            "Run inside `public.ecr.aws/whitecircle/halo:hopper-1.3.0` (or Modal / HF Jobs)."
        )

    # Locate Halo's stock environmental GRPO entrypoint (inside `/workspace` or current checkout)
    candidates = [
        Path("/workspace/scripts/training/grpo/environmental.py"),
        Path.cwd() / "scripts/training/grpo/environmental.py",
    ]
    env_script = next((p for p in candidates if p.exists()), None)
    if env_script is None:
        raise FileNotFoundError(
            "Could not locate Halo's `scripts/training/grpo/environmental.py`. "
            "Run from the Halo repository root (`/workspace`)."
        )

    spec = importlib.util.spec_from_file_location("halo_environmental_grpo", env_script)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.with_distributed_teardown(mod.main)()


if __name__ == "__main__":
    main()
