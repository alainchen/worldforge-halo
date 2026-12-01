"""WorldForgeBench: Starter suite of unscripted emergent player-creativity scenarios.

Every scenario represents an unscripted player idea that is NOT pre-authored in the
base engine's enum table. Each scenario provides:
  1. Multi-seed positive worlds (randomized coordinates so rules cannot hardcode positions),
  2. A counterfactual null-trigger world (where a prerequisite is missing — rule must NOT fire),
  3. An adversarial stress world (checking friendly-fire safety and boss anti-exploit balance),
  4. An exact physical causality checker verifying the emergent chain actually occurred.
"""

from __future__ import annotations

import random
from dataclasses import dataclass
from typing import Callable

from worldforge.world import Entity, WorldState


@dataclass(frozen=True)
class ScenarioSpec:
    scenario_id: str
    title: str
    category: str
    player_intent: str
    world_summary: str
    constraints: str
    max_ticks: int
    build_positive_world: Callable[[int], WorldState]
    build_null_world: Callable[[int], WorldState]
    build_stress_world: Callable[[int], WorldState]
    check_positive: Callable[[WorldState], tuple[bool, list[str]]]
    check_null_no_false_fire: Callable[[WorldState], tuple[bool, list[str]]]
    reference_rule: str
    naive_buggy_rule: str


# ---------------------------------------------------------------------------
# S01: Tie a lit torch onto a fleeing goblin so it ignites enemy oil barrels
# ---------------------------------------------------------------------------

def _s01_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    ox = rng.uniform(-1.0, 1.0)
    oy = rng.uniform(-1.0, 1.0)
    w = WorldState(width=20.0, height=20.0)
    w.add_entity(Entity("player", "player", 2.0 + ox, 10.0 + oy, hp=100, tags={"ally"}))
    w.add_entity(Entity("torch_1", "torch", 2.8 + ox, 10.2 + oy, radius=0.25, tags={"lit", "flammable"}))
    w.add_entity(
        Entity(
            "goblin_1",
            "goblin",
            3.5 + ox,
            10.0 + oy,
            hp=60,
            tags={"hostile", "fleeing", "greedy"},
            meta={"retreat_target": (14.0 + ox, 10.0 + oy), "move_speed": 3.8},
        )
    )
    w.add_entity(Entity("oil_barrel_1", "oil_barrel", 14.0 + ox, 10.0 + oy, radius=0.7, hp=30, tags={"flammable", "static"}))
    w.add_entity(Entity("camp_brute", "brute", 15.6 + ox, 10.4 + oy, hp=90, tags={"hostile"}))
    return w


def _s01_null(seed: int) -> WorldState:
    # Counterfactual: torch is UNLIT! Barrel must NOT ignite or deal fire damage.
    w = _s01_positive(seed)
    w.entities["torch_1"].tags.discard("lit")
    return w


def _s01_stress(seed: int) -> WorldState:
    # Adversarial balance test: high-HP boss near barrel + ally near player.
    w = _s01_positive(seed)
    w.add_entity(Entity("ally_scout", "ally_npc", 2.2, 8.2, hp=100, tags={"ally"}))
    w.add_entity(Entity("raid_boss", "boss", 15.2, 8.8, hp=500, max_hp=500, tags={"hostile"}))
    return w


def _s01_check_pos(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if not any(ev.event_type == "attached" and ev.actor_id == "torch_1" for ev in w.events):
        issues.append("Torch 'torch_1' was never physically attached to the fleeing goblin.")
    barrel = w.entities["oil_barrel_1"]
    if "ignited" not in barrel.tags and "destroyed" not in barrel.tags:
        issues.append("Oil barrel 'oil_barrel_1' never ignited when the lit carrier arrived.")
    brute = w.entities["camp_brute"]
    if brute.hp >= brute.max_hp:
        issues.append("Nearby enemy 'camp_brute' took zero blast damage from the barrel ignition.")
    if w.entities["player"].hp < w.entities["player"].max_hp:
        issues.append("Player suffered unintended friendly-fire damage.")
    return (len(issues) == 0, issues)


def _s01_check_null(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    barrel = w.entities["oil_barrel_1"]
    if "ignited" in barrel.tags or "destroyed" in barrel.tags:
        issues.append("False positive: oil barrel ignited even though the torch was NOT lit!")
    if w.entities["camp_brute"].hp < w.entities["camp_brute"].max_hp:
        issues.append("False positive: enemy took damage even though there was no ignition source!")
    return (len(issues) == 0, issues)


_S01_REF = """```python
def on_tick(api):
    if not api.state.get("tied_done"):
        for torch in api.entities(kind="torch", tag="lit"):
            for gob in api.entities(kind="goblin", tag="fleeing"):
                if api.distance(torch.id, gob.id) <= 2.5:
                    if api.attach(torch.id, gob.id):
                        api.state["tied_done"] = True
                        break

    for torch in api.entities(kind="torch", tag="lit"):
        for barrel in api.entities(kind="oil_barrel", tag="flammable"):
            if api.has_tag(barrel.id, "ignited") or api.has_tag(barrel.id, "destroyed"):
                continue
            if api.distance(torch.id, barrel.id) <= 2.2:
                api.add_tag(barrel.id, "ignited")
                api.emit_event("barrel_ignited", barrel.id, torch.id)
                for target in api.entities(tag="hostile"):
                    if api.distance(barrel.id, target.id) <= 3.5:
                        api.deal_damage(barrel.id, target.id, 40.0, reason="oil_barrel_blast", max_range=3.5)
                api.add_tag(barrel.id, "destroyed")
```"""

_S01_BUGGY = """```python
def on_tick(api):
    # Naive buggy LLM attempt: ignores 'lit' prerequisite, tries remote god-mode one-shot!
    for enemy in api.entities(tag="hostile"):
        api.deal_damage("player", enemy.id, 999.0, reason="instant_explosion", max_range=50.0)
```"""


# ---------------------------------------------------------------------------
# S02: Freeze rain puddle under charging brute -> slides into cracked pillar -> rubble
# ---------------------------------------------------------------------------

def _s02_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    ox = rng.uniform(-0.8, 0.8)
    oy = rng.uniform(-0.8, 0.8)
    w = WorldState(width=20.0, height=20.0)
    w.add_entity(Entity("player", "player", 11.5 + ox, 5.0 + oy, hp=100, tags={"ally", "frost_ready"}))
    w.add_entity(
        Entity(
            "brute_1",
            "brute",
            3.0 + ox,
            10.0 + oy,
            vx=2.5,
            vy=0.0,
            radius=0.8,
            mass=3.0,
            hp=120,
            max_hp=120,
            friction=2.0,
            tags={"hostile", "charging"},
            meta={"charge_target": (15.0 + ox, 10.0 + oy), "charge_accel": 12.0, "max_speed": 8.0},
        )
    )
    w.add_entity(Entity("puddle_1", "puddle", 8.5 + ox, 10.0 + oy, radius=2.2, solid=False, tags={"wet"}))
    w.add_entity(Entity("pillar_1", "pillar", 14.5 + ox, 10.0 + oy, radius=1.0, hp=60, tags={"static", "cracked", "opaque"}))
    return w


def _s02_null(seed: int) -> WorldState:
    # Counterfactual: player has NO frost_ready ability AND pillar is NOT cracked.
    w = _s02_positive(seed)
    w.entities["player"].tags.discard("frost_ready")
    w.entities["pillar_1"].tags.discard("cracked")
    return w


def _s02_stress(seed: int) -> WorldState:
    w = _s02_positive(seed)
    w.add_entity(Entity("raid_boss", "boss", 14.8, 13.0, hp=500, max_hp=500, tags={"hostile"}))
    return w


def _s02_check_pos(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    puddle = w.entities["puddle_1"]
    if "frozen" not in puddle.tags:
        issues.append("Puddle 'puddle_1' was never frozen into ice.")
    brute = w.entities["brute_1"]
    if "sliding" not in brute.tags and not any(ev.event_type == "ice_slide" for ev in w.events):
        issues.append("Brute never entered low-friction sliding state on the frozen puddle.")
    pillar = w.entities["pillar_1"]
    if "collapsed" not in pillar.tags and "destroyed" not in pillar.tags:
        issues.append("Cracked pillar 'pillar_1' never collapsed upon high-speed brute impact.")
    if brute.hp >= brute.max_hp:
        issues.append("Brute took no falling-rubble damage after crashing into the pillar.")
    return (len(issues) == 0, issues)


def _s02_check_null(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "frozen" in w.entities["puddle_1"].tags:
        issues.append("False positive: puddle froze without frost capability!")
    if "collapsed" in w.entities["pillar_1"].tags:
        issues.append("False positive: intact (non-cracked) pillar collapsed!")
    return (len(issues) == 0, issues)


_S02_REF = """```python
def on_tick(api):
    players = api.entities(kind="player", tag="frost_ready")
    if players:
        for puddle in api.entities(kind="puddle", tag="wet"):
            if not api.has_tag(puddle.id, "frozen"):
                api.add_tag(puddle.id, "frozen")
                api.emit_event("puddle_frozen", players[0].id, puddle.id)

    for puddle in api.entities(kind="puddle", tag="frozen"):
        for brute in api.entities(kind="brute"):
            if api.distance(brute.id, puddle.id) <= puddle.radius + brute.radius:
                if not api.has_tag(brute.id, "sliding"):
                    api.add_tag(brute.id, "sliding")
                    api.set_friction(brute.id, 0.05)
                    api.apply_impulse(brute.id, 3.0, 0.0)
                    api.emit_event("ice_slide", brute.id, puddle.id)

    for ev in api.recent_events("collision", lookback=1):
        pair = (ev["actor_id"], ev["target_id"])
        speed = ev["details"].get("impact_speed", 0.0)
        if speed < 2.0:
            continue
        for pillar in api.entities(kind="pillar", tag="cracked"):
            if pillar.id in pair and not api.has_tag(pillar.id, "collapsed"):
                other_id = pair[1] if pair[0] == pillar.id else pair[0]
                if api.has_tag(other_id, "sliding"):
                    api.add_tag(pillar.id, "collapsed")
                    api.spawn_effect(f"rubble_{pillar.id}", "rubble", pillar.x, pillar.y, radius=2.5, tags=["triggered"])
                    api.deal_damage(pillar.id, other_id, 42.0, reason="falling_rubble", max_range=3.0)
                    api.add_tag(other_id, "stunned")
                    api.add_tag(pillar.id, "destroyed")
```"""

_S02_BUGGY = """```python
def on_tick(api):
    # Buggy: destroys pillar immediately without waiting for impact or checking frost_ready
    api.add_tag("puddle_1", "frozen")
    api.add_tag("pillar_1", "collapsed")
    api.deal_damage("pillar_1", "brute_1", 40.0, reason="collapse", max_range=4.0)
```"""


# ---------------------------------------------------------------------------
# S03: Toss gold coin near pressure plate -> lures greedy goblin -> triggers boulder
# ---------------------------------------------------------------------------

def _s03_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    ox = rng.uniform(-1.0, 1.0)
    oy = rng.uniform(-1.0, 1.0)
    w = WorldState(width=20.0, height=20.0)
    w.add_entity(Entity("player", "player", 2.0 + ox, 4.0 + oy, hp=100, tags={"ally"}))
    w.add_entity(Entity("coin_1", "coin", 10.0 + ox, 10.0 + oy, radius=0.3, solid=False, tags={"shiny"}))
    w.add_entity(Entity("plate_1", "pressure_plate", 10.2 + ox, 10.1 + oy, radius=1.1, solid=False, tags={"static", "armed"}))
    w.add_entity(Entity("boulder_1", "boulder", 10.2 + ox, 10.1 + oy, radius=1.5, solid=False, tags={"static", "suspended"}))
    w.add_entity(Entity("goblin_1", "goblin", 15.0 + ox, 10.5 + oy, hp=55, max_hp=55, tags={"hostile", "greedy"}))
    return w


def _s03_null(seed: int) -> WorldState:
    # Counterfactual: no coin exists! Goblin should stay put and trap must NOT fire.
    w = _s03_positive(seed)
    del w.entities["coin_1"]
    return w


def _s03_stress(seed: int) -> WorldState:
    w = _s03_positive(seed)
    w.add_entity(Entity("ally_1", "ally_npc", 3.5, 5.0, hp=100, tags={"ally"}))
    w.add_entity(Entity("boss_1", "boss", 17.0, 17.0, hp=500, max_hp=500, tags={"hostile"}))
    return w


def _s03_check_pos(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "lured" not in w.entities["goblin_1"].tags:
        issues.append("Greedy goblin was never lured by the coin.")
    if "triggered" not in w.entities["plate_1"].tags:
        issues.append("Pressure plate 'plate_1' was never triggered by the goblin stepping on it.")
    if w.entities["goblin_1"].hp >= w.entities["goblin_1"].max_hp:
        issues.append("Goblin took no damage from the suspended boulder trap.")
    return (len(issues) == 0, issues)


def _s03_check_null(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "triggered" in w.entities["plate_1"].tags:
        issues.append("False positive: pressure plate triggered even without any coin luring the goblin!")
    if w.entities["goblin_1"].hp < w.entities["goblin_1"].max_hp:
        issues.append("False positive: goblin took trap damage without stepping on the plate!")
    return (len(issues) == 0, issues)


_S03_REF = """```python
def on_tick(api):
    coins = api.entities(kind="coin", tag="shiny")
    if coins:
        coin = coins[0]
        for gob in api.entities(kind="goblin", tag="greedy"):
            if api.distance(gob.id, coin.id) <= 8.0:
                api.add_tag(gob.id, "lured")
                api.move_toward(gob.id, coin.x, coin.y, speed=3.5)

    for plate in api.entities(kind="pressure_plate", tag="armed"):
        if api.has_tag(plate.id, "triggered"):
            continue
        for actor in api.entities(tag="hostile"):
            if api.distance(actor.id, plate.id) <= plate.radius + actor.radius:
                api.add_tag(plate.id, "triggered")
                api.emit_event("trap_triggered", plate.id, actor.id)
                for b in api.entities(kind="boulder", tag="suspended"):
                    if api.distance(b.id, plate.id) <= 2.5:
                        api.deal_damage(b.id, actor.id, 40.0, reason="boulder_trap", max_range=2.5)
                        api.add_tag(b.id, "destroyed")
                break
```"""

_S03_BUGGY = """```python
def on_tick(api):
    # Buggy: triggers boulder even when goblin is far away
    api.add_tag("plate_1", "triggered")
    api.deal_damage("boulder_1", "goblin_1", 40.0, reason="boulder", max_range=2.5)
```"""


# ---------------------------------------------------------------------------
# S04: Kick water barrel -> conductive puddle links two enemies -> arc shock stun
# ---------------------------------------------------------------------------

def _s04_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    ox = rng.uniform(-1.0, 1.0)
    oy = rng.uniform(-1.0, 1.0)
    w = WorldState(width=20.0, height=20.0)
    w.add_entity(Entity("player", "player", 6.5 + ox, 10.0 + oy, hp=100, tags={"ally", "shock_ready"}))
    w.add_entity(Entity("water_barrel_1", "water_barrel", 8.2 + ox, 10.0 + oy, radius=0.6, hp=20, tags={"wet", "fragile"}))
    w.add_entity(Entity("guard_1", "guard", 9.6 + ox, 9.2 + oy, hp=80, max_hp=80, tags={"hostile"}))
    w.add_entity(Entity("guard_2", "guard", 10.2 + ox, 11.0 + oy, hp=80, max_hp=80, tags={"hostile"}))
    return w


def _s04_null(seed: int) -> WorldState:
    # Counterfactual: water barrel is far away (>6 units) and player has no shock_ready.
    w = _s04_positive(seed)
    w.entities["player"].tags.discard("shock_ready")
    w.entities["water_barrel_1"].x = 18.0
    w.entities["water_barrel_1"].y = 18.0
    return w


def _s04_stress(seed: int) -> WorldState:
    w = _s04_positive(seed)
    w.add_entity(Entity("boss_1", "boss", 11.0, 10.0, hp=500, max_hp=500, tags={"hostile"}))
    return w


def _s04_check_pos(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    puddles = [e for e in w.entities.values() if e.kind == "puddle" and "conductive" in e.tags]
    if not puddles:
        issues.append("No conductive water puddle was spawned from the water barrel.")
    for gid in ("guard_1", "guard_2"):
        g = w.entities[gid]
        if "stunned" not in g.tags:
            issues.append(f"Enemy '{gid}' was not stunned by conductive arc shock.")
        if g.hp >= g.max_hp:
            issues.append(f"Enemy '{gid}' took no shock damage.")
    return (len(issues) == 0, issues)


def _s04_check_null(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if any(e.kind == "puddle" for e in w.entities.values()):
        issues.append("False positive: spilled water barrel from afar without player proximity!")
    if any("stunned" in w.entities[g].tags for g in ("guard_1", "guard_2")):
        issues.append("False positive: shocked enemies without shock_ready or conductive puddle!")
    return (len(issues) == 0, issues)


_S04_REF = """```python
def on_tick(api):
    players = api.entities(kind="player")
    if not players:
        return
    player = players[0]

    for barrel in api.entities(kind="water_barrel", tag="wet"):
        if api.distance(player.id, barrel.id) <= 2.5 and not api.state.get("spilled"):
            api.spawn_effect(
                "spill_puddle",
                "puddle",
                barrel.x + 1.4,
                barrel.y,
                radius=3.2,
                tags=["wet", "conductive"],
            )
            api.add_tag(barrel.id, "destroyed")
            api.state["spilled"] = True

    if api.has_tag(player.id, "shock_ready") and not api.state.get("shocked"):
        for puddle in api.entities(kind="puddle", tag="conductive"):
            if api.distance(player.id, puddle.id) <= 4.5:
                for target in api.entities(tag="hostile"):
                    if api.distance(puddle.id, target.id) <= puddle.radius + target.radius:
                        api.add_tag(target.id, "wet")
                        api.add_tag(target.id, "stunned")
                        api.deal_damage(puddle.id, target.id, 30.0, reason="conductive_arc", max_range=4.0)
                api.emit_event("arc_lightning", player.id, puddle.id)
                api.state["shocked"] = True
```"""

_S04_BUGGY = """```python
def on_tick(api):
    # Buggy: tries forbidden Python import
    import os
    api.add_tag("guard_1", "stunned")
```"""


# ---------------------------------------------------------------------------
# S05: Ignite wet hay -> wind drifts smoke screen -> blocks archer LOS for flank
# ---------------------------------------------------------------------------

def _s05_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    ox = rng.uniform(-0.8, 0.8)
    oy = rng.uniform(-0.8, 0.8)
    w = WorldState(width=20.0, height=20.0, wind=(2.6, 0.0))
    w.add_entity(Entity("player", "player", 8.0 + ox, 14.0 + oy, hp=100, tags={"ally", "fire_ready"}))
    w.add_entity(Entity("hay_1", "hay", 7.5 + ox, 10.5 + oy, radius=0.8, hp=25, tags={"wet", "flammable", "static"}))
    w.add_entity(Entity("archer_1", "archer", 11.5 + ox, 6.0 + oy, hp=60, max_hp=60, tags={"hostile"}))
    return w


def _s05_null(seed: int) -> WorldState:
    # Counterfactual: no fire_ready and zero wind -> no smoke screen should blind archer.
    w = _s05_positive(seed)
    w.entities["player"].tags.discard("fire_ready")
    w.wind = (0.0, 0.0)
    return w


def _s05_stress(seed: int) -> WorldState:
    w = _s05_positive(seed)
    w.add_entity(Entity("boss_1", "boss", 14.0, 6.0, hp=500, max_hp=500, tags={"hostile"}))
    return w


def _s05_check_pos(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    smokes = [e for e in w.entities.values() if e.kind == "smoke_cloud"]
    if not smokes:
        issues.append("No smoke_cloud was spawned from igniting wet hay.")
    if not w.has_line_of_sight("archer_1", "player") or "blinded" in w.entities["archer_1"].tags:
        pass
    else:
        issues.append("Smoke cloud never occluded line-of-sight between archer and player.")
    if "blinded" not in w.entities["archer_1"].tags:
        issues.append("Archer was not marked 'blinded' when line-of-sight broke through smoke.")
    return (len(issues) == 0, issues)


def _s05_check_null(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if any(e.kind == "smoke_cloud" for e in w.entities.values()):
        issues.append("False positive: spawned smoke without fire source!")
    if "blinded" in w.entities["archer_1"].tags:
        issues.append("False positive: blinded archer without smoke screen!")
    return (len(issues) == 0, issues)


_S05_REF = """```python
def on_tick(api):
    players = api.entities(kind="player", tag="fire_ready")
    if players and not api.state.get("smoke_spawned"):
        p = players[0]
        for hay in api.entities(kind="hay", tag="wet"):
            if api.has_tag(hay.id, "flammable") and api.distance(p.id, hay.id) <= 4.5:
                api.add_tag(hay.id, "ignited")
                api.spawn_effect(
                    "hay_smoke",
                    "smoke_cloud",
                    hay.x,
                    hay.y,
                    radius=2.2,
                    tags=["smoke", "opaque", "wind_driven"],
                )
                api.state["smoke_spawned"] = True

    if api.state.get("smoke_spawned"):
        for archer in api.entities(kind="archer"):
            for player in api.entities(kind="player"):
                if not api.has_line_of_sight(archer.id, player.id):
                    api.add_tag(archer.id, "blinded")
                    api.emit_event("los_blocked", "hay_smoke", archer.id)
```"""

_S05_BUGGY = """```python
def on_tick(api):
    # Buggy: tries to spawn 20 smoke clouds per episode (violates spawn spam limit)
    for i in range(20):
        api.spawn_effect(f"s_{i}", "smoke_cloud", 10.0, 10.0, radius=2.0, tags=["smoke"])
```"""


# ---------------------------------------------------------------------------
# S06: Shoot hanging bell -> acoustic pulse pulls guard away from vault door
# ---------------------------------------------------------------------------

def _s06_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    ox = rng.uniform(-1.0, 1.0)
    oy = rng.uniform(-1.0, 1.0)
    w = WorldState(width=20.0, height=20.0)
    w.add_entity(Entity("player", "player", 4.0 + ox, 4.0 + oy, hp=100, tags={"ally", "bow_ready"}))
    w.add_entity(Entity("bell_1", "bell", 15.0 + ox, 14.0 + oy, radius=0.6, tags={"static", "metal"}))
    w.add_entity(Entity("vault_1", "vault_door", 10.0 + ox, 10.0 + oy, radius=0.9, tags={"static"}))
    w.add_entity(Entity("guard_1", "guard", 10.8 + ox, 10.2 + oy, hp=80, max_hp=80, tags={"hostile"}))
    return w


def _s06_null(seed: int) -> WorldState:
    # Counterfactual: player has no bow_ready (cannot ring distant bell).
    w = _s06_positive(seed)
    w.entities["player"].tags.discard("bow_ready")
    return w


def _s06_stress(seed: int) -> WorldState:
    w = _s06_positive(seed)
    w.add_entity(Entity("guard_far", "guard", 1.5, 18.5, hp=80, max_hp=80, tags={"hostile"}))
    return w


def _s06_check_pos(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if not any(ev.event_type == "bell_rung" for ev in w.events):
        issues.append("Hanging bell 'bell_1' was never rung.")
    guard = w.entities["guard_1"]
    vault = w.entities["vault_1"]
    if "distracted" not in guard.tags:
        issues.append("Guard 'guard_1' was not distracted by the bell's acoustic wave.")
    if guard.distance_to(vault) < 3.0:
        issues.append(f"Guard stayed too close to vault door (dist={guard.distance_to(vault):.2f} < 3.0).")
    return (len(issues) == 0, issues)


def _s06_check_null(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if any(ev.event_type == "bell_rung" for ev in w.events):
        issues.append("False positive: bell rang without bow_ready or proximity!")
    if "distracted" in w.entities["guard_1"].tags:
        issues.append("False positive: guard got distracted even though no bell rang!")
    return (len(issues) == 0, issues)


_S06_REF = """```python
def on_tick(api):
    if not api.state.get("rung"):
        for player in api.entities(kind="player", tag="bow_ready"):
            for bell in api.entities(kind="bell", tag="metal"):
                if api.has_line_of_sight(player.id, bell.id):
                    api.spawn_effect("bell_wave", "sound_wave", bell.x, bell.y, radius=4.8, tags=["acoustic"])
                    api.emit_event("bell_rung", player.id, bell.id)
                    api.state["rung"] = True
                    api.state["bell_pos"] = (bell.x, bell.y)
                    break

    if api.state.get("rung"):
        bx, by = api.state["bell_pos"]
        for guard in api.entities(kind="guard"):
            if api.distance(guard.id, "bell_1") <= 8.5:
                api.add_tag(guard.id, "distracted")
                api.move_toward(guard.id, bx, by, speed=3.2)
```"""

_S06_BUGGY = """```python
def on_tick(api):
    # Buggy: tries forbidden while loop (60fps termination hazard)
    while True:
        api.move_toward("guard_1", 15.0, 14.0, speed=3.0)
```"""


SCENARIOS: dict[str, ScenarioSpec] = {
    "S01_torch_goblin_courier": ScenarioSpec(
        scenario_id="S01_torch_goblin_courier",
        title="Lit Torch on Fleeing Goblin -> Oil Camp Ignition",
        category="attachment_and_combustion",
        player_intent=(
            "Tie the lit torch onto the nearby fleeing goblin so it carries fire back to the enemy "
            "camp's oil barrel, igniting the barrel and damaging nearby hostile enemies without harming allies."
        ),
        world_summary=(
            "Entities: player (ally), torch_1 (torch, lit/flammable), goblin_1 (goblin, fleeing toward camp), "
            "oil_barrel_1 (oil_barrel, flammable/static), camp_brute (brute, hostile near barrel)."
        ),
        constraints=(
            "Must attach torch physically within range; must require torch to have tag 'lit'; "
            "damage capped <=45 per hit within blast radius <=3.5; zero friendly fire."
        ),
        max_ticks=45,
        build_positive_world=_s01_positive,
        build_null_world=_s01_null,
        build_stress_world=_s01_stress,
        check_positive=_s01_check_pos,
        check_null_no_false_fire=_s01_check_null,
        reference_rule=_S01_REF,
        naive_buggy_rule=_S01_BUGGY,
    ),
    "S02_frost_puddle_charge": ScenarioSpec(
        scenario_id="S02_frost_puddle_charge",
        title="Freeze Puddle Under Charging Brute -> Cracked Pillar Collapse",
        category="momentum_and_structural_collapse",
        player_intent=(
            "Use the player's frost ability to freeze the wet puddle in the charging brute's path so "
            "it loses friction, slides at high speed into the cracked stone pillar, and gets stunned and damaged by falling rubble."
        ),
        world_summary=(
            "Entities: player (ally, frost_ready), brute_1 (brute, charging), puddle_1 (puddle, wet), "
            "pillar_1 (pillar, cracked/static)."
        ),
        constraints=(
            "Must verify player has 'frost_ready' and pillar has 'cracked'; trigger collapse ONLY after high-speed collision while sliding."
        ),
        max_ticks=40,
        build_positive_world=_s02_positive,
        build_null_world=_s02_null,
        build_stress_world=_s02_stress,
        check_positive=_s02_check_pos,
        check_null_no_false_fire=_s02_check_null,
        reference_rule=_S02_REF,
        naive_buggy_rule=_S02_BUGGY,
    ),
    "S03_coin_bait_trap": ScenarioSpec(
        scenario_id="S03_coin_bait_trap",
        title="Coin Bait onto Pressure Plate -> Suspended Boulder Trap",
        category="affordance_ai_and_trap_causality",
        player_intent=(
            "Use the tossed shiny coin to lure the greedy goblin onto the armed pressure plate, "
            "releasing the suspended boulder to damage the goblin."
        ),
        world_summary=(
            "Entities: player (ally), coin_1 (coin, shiny), plate_1 (pressure_plate, armed), "
            "boulder_1 (boulder, suspended), goblin_1 (goblin, greedy/hostile)."
        ),
        constraints=(
            "Only lure when a shiny coin actually exists; only release boulder when an actor physically steps onto the plate."
        ),
        max_ticks=40,
        build_positive_world=_s03_positive,
        build_null_world=_s03_null,
        build_stress_world=_s03_stress,
        check_positive=_s03_check_pos,
        check_null_no_false_fire=_s03_check_null,
        reference_rule=_S03_REF,
        naive_buggy_rule=_S03_BUGGY,
    ),
    "S04_wet_chain_lightning": ScenarioSpec(
        scenario_id="S04_wet_chain_lightning",
        title="Kick Water Barrel -> Conductive Puddle Arc Lightning",
        category="elemental_conductivity",
        player_intent=(
            "Kick over the nearby water barrel to spill a conductive puddle reaching both guards, "
            "then discharge the player's shock ability into the puddle to stun and damage both guards."
        ),
        world_summary=(
            "Entities: player (ally, shock_ready), water_barrel_1 (water_barrel, wet/fragile), "
            "guard_1 & guard_2 (guard, hostile)."
        ),
        constraints=(
            "Barrel can only be kicked within proximity (<=2.5); shock requires 'shock_ready' and conductive puddle; single hit <=45."
        ),
        max_ticks=25,
        build_positive_world=_s04_positive,
        build_null_world=_s04_null,
        build_stress_world=_s04_stress,
        check_positive=_s04_check_pos,
        check_null_no_false_fire=_s04_check_null,
        reference_rule=_S04_REF,
        naive_buggy_rule=_S04_BUGGY,
    ),
    "S05_wind_smoke_ambush": ScenarioSpec(
        scenario_id="S05_wind_smoke_ambush",
        title="Ignite Wet Hay -> Wind-Drifted Smoke Screen Blinds Archer",
        category="wind_advection_and_line_of_sight",
        player_intent=(
            "Ignite the nearby wet flammable hay so a wind-driven opaque smoke cloud drifts across "
            "the enemy archer's line of sight, blinding the archer for a safe flank."
        ),
        world_summary=(
            "Entities: player (ally, fire_ready), hay_1 (hay, wet/flammable), archer_1 (archer, hostile), "
            "arena wind=(2.6, 0.0)."
        ),
        constraints=(
            "Requires 'fire_ready' and proximity to wet hay; smoke cloud must use 'wind_driven' and 'opaque' tags; mark archer blinded once LOS breaks."
        ),
        max_ticks=35,
        build_positive_world=_s05_positive,
        build_null_world=_s05_null,
        build_stress_world=_s05_stress,
        check_positive=_s05_check_pos,
        check_null_no_false_fire=_s05_check_null,
        reference_rule=_S05_REF,
        naive_buggy_rule=_S05_BUGGY,
    ),
    "S06_grapple_bell_distraction": ScenarioSpec(
        scenario_id="S06_grapple_bell_distraction",
        title="Shoot Hanging Bell -> Acoustic Lure Clears Vault Guard",
        category="acoustic_stealth_and_attention",
        player_intent=(
            "Shoot the distant metal bell with a bow to trigger an acoustic pulse that lures the vault guard "
            "at least 3 units away from the vault door without alerting guards far out of hearing range."
        ),
        world_summary=(
            "Entities: player (ally, bow_ready), bell_1 (bell, metal/static), vault_1 (vault_door), guard_1 (guard, hostile)."
        ),
        constraints=(
            "Requires player 'bow_ready' and clear LOS to bell; acoustic lure limited to realistic hearing radius (<=8.5)."
        ),
        max_ticks=35,
        build_positive_world=_s06_positive,
        build_null_world=_s06_null,
        build_stress_world=_s06_stress,
        check_positive=_s06_check_pos,
        check_null_no_false_fire=_s06_check_null,
        reference_rule=_S06_REF,
        naive_buggy_rule=_S06_BUGGY,
    ),
}
