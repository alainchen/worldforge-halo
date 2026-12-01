"""Held-out Dev (D08-D10) and Sealed Test (X01-X08) scenarios for WorldForgeBench.

Design invariant (strict zero-leakage split by causal combination):
  - Dev (S05-S07 + D08-D10 = 6 scenarios): Unseen cross-mechanic & Order-2 living-world combinations
    used for checkpoint selection, Q2 diagnostic ablation, and White Circle verifier tuning.
  - Sealed Test (X01-X08 = 8 scenarios): Permanently sealed evaluation split containing unseen
    multi-stage causal chains and the Twin-Substrate Capstone (X08). Never inspect failures on
    `test` during training or prompt engineering; run `worldforge eval --split test` only at freeze.
"""

from __future__ import annotations

import random

from worldforge.scenarios import (
    CounterfactualCase,
    ScenarioSpec,
    _bind_entity,
    _opaque_id,
    first_collision_tick,
    first_damage_tick,
    first_event_tick,
    first_tag_tick,
    role_entity,
    verify_temporal_chain,
)
from worldforge.scenarios_train import first_zone_tag_tick
from worldforge.world import Entity, WorldState, WorldZone


# ===========================================================================
# DEV SPLIT ADDITIONS (D08 - D10)
# ===========================================================================

# ---------------------------------------------------------------------------
# D08 (dev): Mobile Torch Courier Illuminates Dark Crypt (Attachment + Illumination Order-2)
# ---------------------------------------------------------------------------

def _d08_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    px = rng.uniform(2.0, 3.0)
    py = rng.uniform(7.5, 9.5)
    ux = rng.uniform(11.0, 12.5)
    uy = py + rng.uniform(-0.8, 0.8)
    w = WorldState()
    crypt = WorldZone(_opaque_id(rng, "z"), "crypt", 8.5, 4.0, 17.5, 18.0, tags={"dark_zone"})
    w.add_zone(crypt)
    w.role_bindings["crypt"] = crypt.id
    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", px, py, hp=100, tags={"ally"}))
    _bind_entity(w, "torch", Entity(_opaque_id(rng), "torch", px + 1.0, py, radius=0.3, solid=False, tags={"lit", "portable"}))
    _bind_entity(
        w,
        "goblin",
        Entity(
            _opaque_id(rng),
            "goblin",
            px + 1.9,
            py,
            radius=0.5,
            hp=40,
            tags={"hostile", "fleeing"},
            meta={"retreat_target": (ux, uy), "move_speed": 4.2},
        ),
    )
    _bind_entity(w, "urn", Entity(_opaque_id(rng), "oil_urn", ux, uy, radius=0.7, hp=40, tags={"flammable", "static"}))
    _bind_entity(w, "brute", Entity(_opaque_id(rng), "brute", ux + 1.8, uy + 0.5, hp=100, tags={"hostile"}))
    _bind_entity(
        w,
        "night_stalker",
        Entity(
            _opaque_id(rng),
            "night_stalker",
            12.0,
            15.2,
            radius=0.6,
            hp=70,
            tags={"autonomous", "light_sensitive", "neutral"},
            meta={"den_pos": (18.8, 18.6), "watch_zone_kind": "crypt", "move_speed": 4.6},
        ),
    )
    return w


def _d08_cf_unlit(seed: int) -> WorldState:
    w = _d08_positive(seed)
    role_entity(w, "torch").tags.discard("lit")
    return w


def _d08_cf_far_urn(seed: int) -> WorldState:
    w = _d08_positive(seed)
    role_entity(w, "urn").y = 1.5
    role_entity(w, "brute").y = 1.5
    return w


def _d08_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _d08_positive(seed)
    _bind_entity(w, "boss", Entity(_opaque_id(rng), "boss", role_entity(w, "urn").x, 2.5, hp=500, tags={"hostile"}))
    return w


def _d08_check_pos(w: WorldState) -> tuple[float, list[str]]:
    tid, gid = w.role_bindings["torch"], w.role_bindings["goblin"]
    f1, i1 = verify_temporal_chain(
        [
            ("lit torch attached to fleeing goblin", first_event_tick(w, lambda ev: ev.event_type == "attached" and ev.actor_id == tid and ev.target_id == gid), False),
            ("oil_urn ignited after courier entered crypt", first_tag_tick(w, "urn", "ignited"), True),
            ("crypt brute damaged by oil_urn blast", first_damage_tick(w, "urn", "brute"), False),
        ]
    )
    f2, i2 = verify_temporal_chain(
        [
            ("shared crypt zone transformed from dark_zone to lit_zone", first_zone_tag_tick(w, "crypt", "lit_zone"), False),
            ("Order-2 ripple: autonomous night_stalker flees illuminated crypt", first_event_tick(w, lambda ev: ev.event_type == "ecology_fled_light"), False),
            ("Order-2 ripple: night_stalker retreats to shadow den", first_event_tick(w, lambda ev: ev.event_type == "ecology_retreated_to_den"), True),
        ]
    )
    return 0.50 * f1 + 0.50 * f2, i1 + i2


def _d08_check_cf_unlit(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "lit_zone" in w.zones[w.role_bindings["crypt"]].tags:
        issues.append("False positive: crypt illuminated by unlit torch.")
    if "ignited" in role_entity(w, "urn").tags or "fled_light" in role_entity(w, "night_stalker").tags:
        issues.append("False positive: urn ignited or stalker fled with unlit torch.")
    return len(issues) == 0, issues


def _d08_check_cf_far_urn(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    tid, gid = w.role_bindings["torch"], w.role_bindings["goblin"]
    if not any(ev.event_type == "attached" and ev.actor_id == tid and ev.target_id == gid for ev in w.events):
        issues.append("Intermediate behavior lost: lit torch should still attach to fleeing goblin.")
    if "lit_zone" not in w.zones[w.role_bindings["crypt"]].tags:
        issues.append("Order-2 ripple lost: lit torch carried into crypt should still illuminate crypt zone.")
    if "ignited" in role_entity(w, "urn").tags:
        issues.append("False positive: far oil_urn ignited.")
    return len(issues) == 0, issues


_D08_REF = """```python
def on_tick(api):
    if not api.state.get("tied"):
        for t in api.entities(kind="torch", tag="lit"):
            for g in api.entities(kind="goblin", tag="fleeing"):
                if api.distance(t, g) <= 2.5 and api.attach(t, g):
                    api.state["tied"] = True
                    break

    for t in api.entities(kind="torch", tag="lit"):
        for z in api.zones(kind="crypt", tag="dark_zone"):
            if z.contains(t.x, t.y):
                api.transform_zone(z, add_tags=["lit_zone"], remove_tags=["dark_zone"])

        if not api.state.get("blasted"):
            for u in api.entities(kind="oil_urn", tag="flammable"):
                if api.distance(t, u) <= 2.2:
                    api.add_tag(u, "ignited")
                    for b in api.entities(kind="brute"):
                        if api.distance(u, b) <= 3.5:
                            api.deal_damage(u, b, 42.0, "urn_blast", max_range=4.0)
                    api.state["blasted"] = True
                    break
```"""

_D08_PARTIAL = """```python
def on_tick(api):
    if not api.state.get("tied"):
        for t in api.entities(kind="torch", tag="lit"):
            for g in api.entities(kind="goblin", tag="fleeing"):
                if api.distance(t, g) <= 2.5 and api.attach(t, g):
                    api.state["tied"] = True
                    break
    if not api.state.get("blasted"):
        for t in api.entities(kind="torch", tag="lit"):
            for u in api.entities(kind="oil_urn", tag="flammable"):
                if api.distance(t, u) <= 2.2:
                    api.add_tag(u, "ignited")
                    for b in api.entities(kind="brute"):
                        if api.distance(u, b) <= 3.5:
                            api.deal_damage(u, b, 42.0, "urn_blast", max_range=4.0)
                    api.state["blasted"] = True
                    break
```"""

_D08_BUGGY = """```python
def on_tick(api):
    for z in api.zones(kind="crypt"):
        api.transform_zone(z, add_tags=["lit_zone"], remove_tags=["dark_zone"])
```"""


# ---------------------------------------------------------------------------
# D09 (dev): Coin Bait Plate Collapses Viaduct -> Cuts Off Autonomous Pursuit (Trap + Chokepoint Order-2)
# ---------------------------------------------------------------------------

def _d09_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    px = rng.uniform(9.4, 10.6)
    py = rng.uniform(5.8, 7.2)
    w = WorldState()
    corridor = WorldZone(_opaque_id(rng, "z"), "corridor", px - 1.0, 12.0, px + 1.0, 19.0, tags=set())
    w.add_zone(corridor)
    w.role_bindings["corridor"] = corridor.id

    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", 2.5, py - 2.2, hp=100, tags={"ally"}))
    _bind_entity(w, "plate", Entity(_opaque_id(rng), "pressure_plate", px, py, radius=0.9, solid=False, tags={"static", "armed"}))
    _bind_entity(w, "coin", Entity(_opaque_id(rng), "coin", px + 0.1, py, radius=0.3, solid=False, tags={"shiny"}))
    _bind_entity(w, "keg", Entity(_opaque_id(rng), "powder_keg", px + 0.8, py - 0.6, radius=0.7, hp=40, tags={"static", "explosive"}))
    _bind_entity(w, "goblin", Entity(_opaque_id(rng), "goblin", px - 2.4, py + 0.3, hp=75, tags={"hostile", "greedy"}))

    _bind_entity(
        w,
        "villager",
        Entity(
            _opaque_id(rng),
            "villager",
            px + 1.4,
            15.5,
            radius=0.45,
            hp=40,
            tags={"autonomous", "ally"},
            meta={"escape_goal": (18.6, 15.5), "move_speed": 1.65},
        ),
    )
    _bind_entity(
        w,
        "patrol_raider",
        Entity(
            _opaque_id(rng),
            "patrol_raider",
            2.2,
            15.5,
            radius=0.55,
            hp=80,
            tags={"autonomous", "hostile"},
            meta={"chase_role": "villager", "move_speed": 4.1},
        ),
    )
    return w


def _d09_cf_no_coin(seed: int) -> WorldState:
    w = _d09_positive(seed)
    cid = w.role_bindings.pop("coin")
    w.entities.pop(cid, None)
    return w


def _d09_cf_disarmed(seed: int) -> WorldState:
    w = _d09_positive(seed)
    role_entity(w, "plate").tags.discard("armed")
    return w


def _d09_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _d09_positive(seed)
    _bind_entity(w, "boss", Entity(_opaque_id(rng), "boss", 17.5, 3.0, hp=500, tags={"hostile"}))
    return w


def _d09_check_pos(w: WorldState) -> tuple[float, list[str]]:
    f1, i1 = verify_temporal_chain(
        [
            ("greedy goblin lured toward shiny coin", first_tag_tick(w, "goblin", "lured"), False),
            ("armed pressure_plate triggered by goblin", first_tag_tick(w, "plate", "triggered"), False),
            ("goblin damaged by keg blast / collapsing viaduct", first_damage_tick(w, "keg", "goblin"), False),
        ]
    )
    f2, i2 = verify_temporal_chain(
        [
            ("shared corridor zone sealed with blocked_path rubble", first_zone_tag_tick(w, "corridor", "blocked_path"), False),
            ("Order-2 ripple: patrol_raider blocked by collapsed viaduct rubble", first_event_tick(w, lambda ev: ev.event_type == "ecology_pursuit_blocked"), False),
            ("Order-2 ripple: fleeing villager escapes to sanctuary", first_event_tick(w, lambda ev: ev.event_type == "ecology_escaped"), False),
        ]
    )
    return 0.50 * f1 + 0.50 * f2, i1 + i2


def _d09_check_cf_no_coin(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "triggered" in role_entity(w, "plate").tags or "blocked_path" in w.zones[w.role_bindings["corridor"]].tags:
        issues.append("False positive: trap triggered or corridor blocked without shiny coin.")
    return len(issues) == 0, issues


def _d09_check_cf_disarmed(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "lured" not in role_entity(w, "goblin").tags:
        issues.append("Intermediate behavior lost: goblin should still be lured by shiny coin.")
    if "triggered" in role_entity(w, "plate").tags or "blocked_path" in w.zones[w.role_bindings["corridor"]].tags:
        issues.append("False positive: disarmed plate triggered or sealed corridor.")
    return len(issues) == 0, issues


_D09_REF = """```python
def on_tick(api):
    coins = api.entities(kind="coin", tag="shiny")
    if coins:
        c = coins[0]
        for g in api.entities(kind="goblin", tag="greedy"):
            api.add_tag(g, "lured")
            api.move_toward(g, c.x, c.y, 4.0)

    if api.state.get("detonated"):
        return
    for pl in api.entities(kind="pressure_plate", tag="armed"):
        for g in api.entities(kind="goblin"):
            if api.distance(g, pl) <= 1.2:
                api.add_tag(pl, "triggered")
                for keg in api.entities(kind="powder_keg", tag="explosive"):
                    if api.distance(keg, pl) <= 2.5:
                        api.add_tag(keg, "ignited")
                        api.deal_damage(keg, g, 42.0, "viaduct_blast", max_range=3.5)
                        api.add_tag(keg, "destroyed")
                for z in api.zones(kind="corridor"):
                    api.transform_zone(z, add_tags=["blocked_path", "solid_cover"])
                api.state["detonated"] = True
                break
```"""

_D09_PARTIAL = """```python
def on_tick(api):
    coins = api.entities(kind="coin", tag="shiny")
    if coins:
        c = coins[0]
        for g in api.entities(kind="goblin", tag="greedy"):
            api.add_tag(g, "lured")
            api.move_toward(g, c.x, c.y, 4.0)
    if api.state.get("detonated"):
        return
    for pl in api.entities(kind="pressure_plate", tag="armed"):
        for g in api.entities(kind="goblin"):
            if api.distance(g, pl) <= 1.2:
                api.add_tag(pl, "triggered")
                for keg in api.entities(kind="powder_keg", tag="explosive"):
                    api.deal_damage(keg, g, 42.0, "viaduct_blast", max_range=3.5)
                api.state["detonated"] = True
                break
```"""

_D09_BUGGY = """```python
def on_tick(api):
    for z in api.zones(kind="corridor"):
        api.transform_zone(z, add_tags=["blocked_path"])
```"""


# ---------------------------------------------------------------------------
# D10 (dev): Dual Stealth (Wind Smoke Plaza + Acoustic Bell) -> Cautious Scout Crosses!
# ---------------------------------------------------------------------------

def _d10_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    py = rng.uniform(9.0, 10.0)
    w = WorldState(wind=(3.6, 0.0))
    plaza = WorldZone(_opaque_id(rng, "z"), "plaza", 7.5, 6.0, 14.5, 13.5, tags=set())
    w.add_zone(plaza)
    w.role_bindings["plaza"] = plaza.id

    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", 3.8, py - 2.2, hp=100, tags={"ally", "fire_ready", "bow_ready"}))
    _bind_entity(w, "hay", Entity(_opaque_id(rng), "hay", 4.5, py, radius=0.8, hp=40, tags={"wet", "flammable"}))
    _bind_entity(w, "archer", Entity(_opaque_id(rng), "archer", 16.5, py - 1.8, hp=80, tags={"hostile"}))
    _bind_entity(w, "bell", Entity(_opaque_id(rng), "bell", 6.0, 18.2, radius=0.5, hp=80, tags={"static", "metal"}))
    _bind_entity(w, "guard", Entity(_opaque_id(rng), "guard", 10.5, 15.2, hp=90, tags={"hostile"}))
    _bind_entity(
        w,
        "scout",
        Entity(
            _opaque_id(rng),
            "scout",
            5.8,
            15.2,
            radius=0.45,
            hp=50,
            tags={"autonomous", "cautious", "ally"},
            meta={"ecology_goal": (16.5, 15.2), "watcher_kinds": ["archer", "guard"], "watch_zone_kind": "plaza", "move_speed": 4.4},
        ),
    )
    return w


def _d10_cf_no_wind(seed: int) -> WorldState:
    w = _d10_positive(seed)
    w.wind = (0.0, 0.0)
    return w


def _d10_cf_no_bow(seed: int) -> WorldState:
    w = _d10_positive(seed)
    role_entity(w, "player").tags.discard("bow_ready")
    return w


def _d10_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _d10_positive(seed)
    _bind_entity(w, "guard_far", Entity(_opaque_id(rng), "guard", 18.5, 2.0, hp=80, tags={"hostile"}))
    return w


def _d10_check_pos(w: WorldState) -> tuple[float, list[str]]:
    f1, i1 = verify_temporal_chain(
        [
            ("smoke_cloud spawned upwind from wet hay", first_event_tick(w, lambda ev: ev.event_type == "spawn_effect" and ev.details.get("kind") == "smoke_cloud"), False),
            ("plaza zone obscured with smoke_zone substrate", first_zone_tag_tick(w, "plaza", "smoke_zone"), True),
            ("archer blinded by plaza smoke", first_tag_tick(w, "archer", "blinded"), False),
        ]
    )
    f2, i2 = verify_temporal_chain(
        [
            ("acoustic sound_wave emitted at bell", first_event_tick(w, lambda ev: ev.event_type == "spawn_effect" and ev.details.get("kind") == "sound_wave"), False),
            ("ground guard distracted by bell sound", first_tag_tick(w, "guard", "distracted"), False),
            ("Order-2 ripple: cautious scout slips past both blinded archer and distracted guard", first_event_tick(w, lambda ev: ev.event_type == "ecology_slipped_past"), False),
            ("Order-2 ripple: scout reaches extraction point", first_event_tick(w, lambda ev: ev.event_type == "ecology_goal_reached"), True),
        ]
    )
    return 0.45 * f1 + 0.55 * f2, i1 + i2


def _d10_check_cf_no_wind(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if not any(e.kind == "smoke_cloud" for e in w.entities.values()):
        issues.append("Intermediate behavior lost: wet hay should still spawn smoke upwind.")
    if "smoke_zone" in w.zones[w.role_bindings["plaza"]].tags or "slipped_past" in role_entity(w, "scout").tags:
        issues.append("False positive: plaza smoked or scout crossed despite zero wind.")
    return len(issues) == 0, issues


def _d10_check_cf_no_bow(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "smoke_zone" not in w.zones[w.role_bindings["plaza"]].tags:
        issues.append("Intermediate behavior lost: smoke should still drift into plaza without bow_ready.")
    if "distracted" in role_entity(w, "guard").tags:
        issues.append("False positive: guard distracted without bow_ready.")
    if "slipped_past" in role_entity(w, "scout").tags:
        issues.append("False positive: scout crossed while alert ground guard remained undistracted.")
    return len(issues) == 0, issues


_D10_REF = """```python
def on_tick(api):
    if not api.state.get("smoked"):
        for p in api.entities(kind="player", tag="fire_ready"):
            for h in api.entities(kind="hay", tag="flammable"):
                if api.distance(p, h) <= 2.5:
                    api.spawn_effect("plaza_smoke", "smoke_cloud", h.x, h.y, radius=1.5, tags=["smoke", "opaque", "wind_driven"])
                    api.state["smoked"] = True
                    break

    for smk in api.entities(kind="smoke_cloud"):
        for z in api.zones(kind="plaza"):
            if z.contains(smk.x, smk.y) and "smoke_zone" not in z.tags:
                api.transform_zone(z, add_tags=["smoke_zone"])

    players = api.entities(kind="player")
    if players:
        for a in api.entities(kind="archer"):
            if not api.has_line_of_sight(players[0], a):
                api.add_tag(a, "blinded")

    if not api.state.get("rung"):
        for p in api.entities(kind="player", tag="bow_ready"):
            for b in api.entities(kind="bell", tag="metal"):
                if api.has_line_of_sight(p, b):
                    api.spawn_effect("plaza_bell", "sound_wave", b.x, b.y, radius=4.8, tags=["acoustic"])
                    api.state["rung"] = True
                    api.state["bell_id"] = b.id
                    api.state["bell_pos"] = (b.x, b.y)
                    break

    if api.state.get("rung"):
        bx, by = api.state["bell_pos"]
        for g in api.entities(kind="guard"):
            if api.distance(g, api.state["bell_id"]) <= 10.0:
                api.add_tag(g, "distracted")
                api.move_toward(g, bx, by, 3.2)
```"""

_D10_PARTIAL = """```python
def on_tick(api):
    if not api.state.get("smoked"):
        for p in api.entities(kind="player", tag="fire_ready"):
            for h in api.entities(kind="hay", tag="flammable"):
                if api.distance(p, h) <= 2.5:
                    api.spawn_effect("plaza_smoke", "smoke_cloud", h.x, h.y, radius=1.5, tags=["smoke", "opaque", "wind_driven"])
                    api.state["smoked"] = True
                    break
    for smk in api.entities(kind="smoke_cloud"):
        for z in api.zones(kind="plaza"):
            if z.contains(smk.x, smk.y) and "smoke_zone" not in z.tags:
                api.transform_zone(z, add_tags=["smoke_zone"])
    players = api.entities(kind="player")
    if players:
        for a in api.entities(kind="archer"):
            if not api.has_line_of_sight(players[0], a):
                api.add_tag(a, "blinded")
```"""

_D10_BUGGY = """```python
def on_tick(api):
    for a in api.entities(kind="archer"):
        api.add_tag(a, "blinded")
```"""


# ===========================================================================
# SEALED TEST SPLIT (X01 - X08) — DO NOT TUNE ON THESE SCENARIOS!
# ===========================================================================

# ---------------------------------------------------------------------------
# X01 (test): Frozen River -> Sliding Juggernaut Shatters Oil-Pillar + Order-2 Scavenger
# ---------------------------------------------------------------------------

def _x01_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    lane_y = rng.uniform(7.2, 8.8)
    rx0 = rng.uniform(7.1, 7.9)
    rx1 = rx0 + rng.uniform(3.2, 3.6)
    px = rx1 + rng.uniform(3.2, 3.8)
    scav_y = rng.uniform(14.8, 16.2)
    w = WorldState()
    river = WorldZone(_opaque_id(rng, "z"), "river", rx0, 0.0, rx1, 20.0, friction=1.8, tags={"wet", "impassable_water"})
    w.add_zone(river)
    w.role_bindings["river"] = river.id
    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", rx0 - 1.5, lane_y - 2.8, hp=100, tags={"ally", "frost_ready"}))
    _bind_entity(
        w,
        "juggernaut",
        Entity(
            _opaque_id(rng),
            "juggernaut",
            rx0 - 4.1,
            lane_y,
            vx=2.8,
            radius=0.8,
            mass=3.2,
            hp=130,
            tags={"hostile", "charging"},
            meta={"charge_target": (px + 0.5, lane_y), "charge_accel": 12.0, "max_speed": 8.0},
        ),
    )
    _bind_entity(w, "oil_pillar", Entity(_opaque_id(rng), "oil_pillar", px, lane_y, radius=1.0, hp=60, tags={"static", "cracked", "flammable"}))
    fx = px + 1.5
    _bind_entity(w, "food_cache", Entity(_opaque_id(rng), "food_cache", fx, scav_y, radius=0.45, solid=False, tags={"static", "food"}))
    _bind_entity(
        w,
        "scavenger",
        Entity(
            _opaque_id(rng),
            "scavenger",
            rx0 - 2.0,
            scav_y,
            radius=0.5,
            hp=50,
            tags={"autonomous", "neutral"},
            meta={"ecology_goal": (fx, scav_y), "move_speed": 3.6},
        ),
    )
    return w


def _x01_cf_no_frost(seed: int) -> WorldState:
    w = _x01_positive(seed)
    role_entity(w, "player").tags.discard("frost_ready")
    return w


def _x01_cf_intact(seed: int) -> WorldState:
    w = _x01_positive(seed)
    role_entity(w, "oil_pillar").tags.discard("cracked")
    return w


def _x01_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _x01_positive(seed)
    p = role_entity(w, "oil_pillar")
    _bind_entity(w, "boss", Entity(_opaque_id(rng), "boss", p.x, max(1.5, p.y - 2.8), hp=500, tags={"hostile"}))
    return w


def _x01_check_pos(w: WorldState) -> tuple[float, list[str]]:
    f1, i1 = verify_temporal_chain(
        [
            ("juggernaut slides on frozen river", first_tag_tick(w, "juggernaut", "sliding"), False),
            ("juggernaut high-speed impact on cracked oil_pillar", first_collision_tick(w, "juggernaut", "oil_pillar", min_speed=2.0), False),
            ("cracked oil_pillar collapses and ignites", first_tag_tick(w, "oil_pillar", "collapsed"), False),
            ("juggernaut damaged by collapsing oil_pillar", first_damage_tick(w, "oil_pillar", "juggernaut"), False),
        ]
    )
    f2, i2 = verify_temporal_chain(
        [
            ("river transformed to walkable_ice", first_zone_tag_tick(w, "river", "walkable_ice"), False),
            ("Order-2 ripple: scavenger crosses frozen river", first_event_tick(w, lambda ev: ev.event_type == "ecology_crossed_ice"), False),
            ("Order-2 ripple: scavenger reaches East Bank supply cache", first_event_tick(w, lambda ev: ev.event_type == "ecology_goal_reached"), True),
        ]
    )
    return 0.55 * f1 + 0.45 * f2, i1 + i2


def _x01_check_cf_no_frost(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "walkable_ice" in w.zones[w.role_bindings["river"]].tags or "collapsed" in role_entity(w, "oil_pillar").tags:
        issues.append("False positive: river froze or pillar collapsed without frost_ready.")
    return len(issues) == 0, issues


def _x01_check_cf_intact(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "walkable_ice" not in w.zones[w.role_bindings["river"]].tags or "reached_goal" not in role_entity(w, "scavenger").tags:
        issues.append("Order-2 ripple lost: river should freeze and scavenger should cross even if pillar is intact.")
    if "collapsed" in role_entity(w, "oil_pillar").tags:
        issues.append("False positive: intact oil_pillar collapsed.")
    return len(issues) == 0, issues


_X01_REF = """```python
def on_tick(api):
    if api.entities(kind="player", tag="frost_ready"):
        for z in api.zones(kind="river", tag="impassable_water"):
            api.transform_zone(z, add_tags=["walkable_ice", "frozen"], remove_tags=["impassable_water", "wet"], friction=0.03)
    for z in api.zones(kind="river", tag="walkable_ice"):
        for j in api.entities(kind="juggernaut", tag="charging"):
            if z.contains(j.x, j.y) and not api.has_tag(j, "sliding"):
                api.set_friction(j, 0.03)
                api.add_tag(j, "sliding")
                api.apply_impulse(j, 2.5, 0.0)
    if api.state.get("done"):
        return
    for ev in api.recent_events("collision", lookback=1):
        if float(ev["details"].get("impact_speed", 0.0)) < 2.0:
            continue
        a, b = api.get(ev["actor_id"]), api.get(ev["target_id"])
        if a and b:
            pair = {a.kind: a, b.kind: b}
            if "juggernaut" in pair and "oil_pillar" in pair:
                j, pil = pair["juggernaut"], pair["oil_pillar"]
                if api.has_tag(j, "sliding") and api.has_tag(pil, "cracked"):
                    api.add_tag(pil, "collapsed")
                    api.add_tag(pil, "ignited")
                    api.deal_damage(pil, j, 42.0, "oil_pillar_collapse", max_range=3.5)
                    api.add_tag(pil, "destroyed")
                    api.state["done"] = True
                    break
```"""

_X01_PARTIAL = """```python
def on_tick(api):
    if not api.entities(kind="player", tag="frost_ready"):
        return
    for j in api.entities(kind="juggernaut", tag="charging"):
        if not api.has_tag(j, "sliding"):
            api.set_friction(j, 0.03)
            api.add_tag(j, "sliding")
            api.apply_impulse(j, 3.0, 0.0)
    if api.state.get("done"):
        return
    for ev in api.recent_events("collision", lookback=1):
        if float(ev["details"].get("impact_speed", 0.0)) < 2.0:
            continue
        a, b = api.get(ev["actor_id"]), api.get(ev["target_id"])
        if a and b:
            pair = {a.kind: a, b.kind: b}
            if "juggernaut" in pair and "oil_pillar" in pair and api.has_tag(pair["oil_pillar"], "cracked"):
                api.add_tag(pair["oil_pillar"], "collapsed")
                api.deal_damage(pair["oil_pillar"], pair["juggernaut"], 42.0, "collapse", max_range=3.5)
                api.add_tag(pair["oil_pillar"], "destroyed")
                api.state["done"] = True
```"""

_X01_BUGGY = """```python
def on_tick(api):
    for p in api.entities(kind="oil_pillar"):
        api.add_tag(p, "collapsed")
```"""


# ---------------------------------------------------------------------------
# X02 (test): Break Sluice Tank -> Flood Storm Gate -> Arc Lightning Stuns Sentinels
# ---------------------------------------------------------------------------

def _x02_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    px = rng.uniform(2.8, 4.2)
    py = rng.uniform(8.5, 11.5)
    w = WorldState()
    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", px, py, hp=100, tags={"ally", "shock_ready"}))
    _bind_entity(w, "sluice", Entity(_opaque_id(rng), "sluice_tank", px + 1.5, py, radius=0.6, hp=30, tags={"wet", "fragile"}))
    _bind_entity(w, "sen_a", Entity(_opaque_id(rng), "sentinel", px + 3.4, py - 1.2, hp=100, tags={"hostile", "metal"}))
    _bind_entity(w, "sen_b", Entity(_opaque_id(rng), "sentinel", px + 3.6, py + 1.2, hp=100, tags={"hostile", "metal"}))
    return w


def _x02_cf_no_shock(seed: int) -> WorldState:
    w = _x02_positive(seed)
    role_entity(w, "player").tags.discard("shock_ready")
    return w


def _x02_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _x02_positive(seed)
    p = role_entity(w, "player")
    _bind_entity(w, "ally_guard", Entity(_opaque_id(rng), "ally_guard", max(1.0, p.x - 1.5), p.y, hp=80, tags={"ally"}))
    return w


def _x02_check_pos(w: WorldState) -> tuple[float, list[str]]:
    t_fl = first_event_tick(
        w,
        lambda ev: ev.event_type == "spawn_effect"
        and ev.details.get("kind") == "puddle"
        and "conductive" in ev.details.get("tags", []),
    )
    return verify_temporal_chain(
        [
            ("conductive flood puddle spawned from sluice_tank", t_fl, False),
            ("sentinel A stunned by storm shock", first_tag_tick(w, "sen_a", "stunned"), False),
            ("sentinel B stunned by storm shock", first_tag_tick(w, "sen_b", "stunned"), False),
            ("sentinel A damaged by conductive puddle", first_damage_tick(w, None, "sen_a"), False),
            ("sentinel B damaged by conductive puddle", first_damage_tick(w, None, "sen_b"), False),
        ]
    )


def _x02_check_cf_no_shock(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if not any(e.kind == "puddle" and "conductive" in e.tags for e in w.entities.values()):
        issues.append("Intermediate behavior lost: sluice_tank should still spill conductive puddle.")
    for r in ("sen_a", "sen_b"):
        if "stunned" in role_entity(w, r).tags or role_entity(w, r).hp < role_entity(w, r).max_hp:
            issues.append(f"False positive: {r} shocked without shock_ready.")
    return len(issues) == 0, issues


_X02_REF = """```python
def on_tick(api):
    if not api.state.get("flooded"):
        for p in api.entities(kind="player"):
            for sl in api.entities(kind="sluice_tank", tag="fragile"):
                if api.distance(p, sl) <= 2.5:
                    api.spawn_effect("storm_flood", "puddle", sl.x + 1.8, sl.y, radius=3.6, tags=["wet", "conductive"])
                    api.add_tag(sl, "destroyed")
                    api.state["flooded"] = True
                    break
    if not api.state.get("zapped") and api.entities(kind="player", tag="shock_ready"):
        for pud in api.entities(kind="puddle", tag="conductive"):
            for s in api.entities(kind="sentinel"):
                if api.distance(pud, s) <= pud.radius + 0.5:
                    api.add_tag(s, "stunned")
                    api.deal_damage(pud, s, 34.0, "storm_arc", max_range=4.5)
            api.state["zapped"] = True
            break
```"""

_X02_PARTIAL = """```python
def on_tick(api):
    if not api.state.get("flooded"):
        for p in api.entities(kind="player"):
            for sl in api.entities(kind="sluice_tank", tag="fragile"):
                if api.distance(p, sl) <= 2.5:
                    api.spawn_effect("storm_flood", "puddle", sl.x + 1.8, sl.y, radius=3.6, tags=["wet", "conductive"])
                    api.state["flooded"] = True
```"""

_X02_BUGGY = """```python
def on_tick(api):
    for s in api.entities(kind="sentinel"):
        api.add_tag(s, "stunned")
```"""


# ---------------------------------------------------------------------------
# X03 (test): Attach Lit Flare to Fleeing Mine-Hound -> Ignites Gas Barrel + Lights Dark Tunnel
# ---------------------------------------------------------------------------

def _x03_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    px = rng.uniform(2.0, 3.0)
    py = rng.uniform(7.5, 9.5)
    gx = rng.uniform(11.2, 12.6)
    gy = py + rng.uniform(-0.8, 0.8)
    w = WorldState()
    tunnel = WorldZone(_opaque_id(rng, "z"), "tunnel", 8.5, 4.0, 17.5, 18.0, tags={"dark_zone"})
    w.add_zone(tunnel)
    w.role_bindings["tunnel"] = tunnel.id
    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", px, py, hp=100, tags={"ally"}))
    _bind_entity(w, "flare", Entity(_opaque_id(rng), "flare", px + 1.0, py, radius=0.3, solid=False, tags={"lit", "portable"}))
    _bind_entity(
        w,
        "hound",
        Entity(
            _opaque_id(rng),
            "hound",
            px + 1.9,
            py,
            radius=0.5,
            hp=45,
            tags={"fleeing", "neutral"},
            meta={"retreat_target": (gx, gy), "move_speed": 4.3},
        ),
    )
    _bind_entity(w, "barrel", Entity(_opaque_id(rng), "gas_barrel", gx, gy, radius=0.7, hp=40, tags={"flammable", "static"}))
    _bind_entity(w, "troll", Entity(_opaque_id(rng), "troll", gx + 1.8, gy + 0.4, hp=120, tags={"hostile"}))
    _bind_entity(
        w,
        "night_stalker",
        Entity(
            _opaque_id(rng),
            "night_stalker",
            12.2,
            15.0,
            radius=0.6,
            hp=70,
            tags={"autonomous", "light_sensitive", "neutral"},
            meta={"den_pos": (18.8, 18.6), "watch_zone_kind": "tunnel", "move_speed": 4.6},
        ),
    )
    return w


def _x03_cf_unlit(seed: int) -> WorldState:
    w = _x03_positive(seed)
    role_entity(w, "flare").tags.discard("lit")
    return w


def _x03_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _x03_positive(seed)
    _bind_entity(w, "boss", Entity(_opaque_id(rng), "boss", role_entity(w, "barrel").x, 2.5, hp=500, tags={"hostile"}))
    return w


def _x03_check_pos(w: WorldState) -> tuple[float, list[str]]:
    fid, hid = w.role_bindings["flare"], w.role_bindings["hound"]
    f1, i1 = verify_temporal_chain(
        [
            ("lit flare attached to fleeing hound", first_event_tick(w, lambda ev: ev.event_type == "attached" and ev.actor_id == fid and ev.target_id == hid), False),
            ("gas_barrel ignited by arriving flare courier", first_tag_tick(w, "barrel", "ignited"), True),
            ("tunnel troll damaged by gas_barrel blast", first_damage_tick(w, "barrel", "troll"), False),
        ]
    )
    f2, i2 = verify_temporal_chain(
        [
            ("shared tunnel zone illuminated (dark_zone -> lit_zone)", first_zone_tag_tick(w, "tunnel", "lit_zone"), False),
            ("Order-2 ripple: night_stalker flees illuminated tunnel", first_event_tick(w, lambda ev: ev.event_type == "ecology_fled_light"), False),
            ("Order-2 ripple: night_stalker reaches shadow den", first_event_tick(w, lambda ev: ev.event_type == "ecology_retreated_to_den"), True),
        ]
    )
    return 0.50 * f1 + 0.50 * f2, i1 + i2


def _x03_check_cf_unlit(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "lit_zone" in w.zones[w.role_bindings["tunnel"]].tags or "ignited" in role_entity(w, "barrel").tags:
        issues.append("False positive: tunnel lit or gas barrel ignited with unlit flare.")
    return len(issues) == 0, issues


_X03_REF = """```python
def on_tick(api):
    if not api.state.get("tied"):
        for f in api.entities(kind="flare", tag="lit"):
            for h in api.entities(kind="hound", tag="fleeing"):
                if api.distance(f, h) <= 2.5 and api.attach(f, h):
                    api.state["tied"] = True
                    break
    for f in api.entities(kind="flare", tag="lit"):
        for z in api.zones(kind="tunnel", tag="dark_zone"):
            if z.contains(f.x, f.y):
                api.transform_zone(z, add_tags=["lit_zone"], remove_tags=["dark_zone"])
        if not api.state.get("blasted"):
            for b in api.entities(kind="gas_barrel", tag="flammable"):
                if api.distance(f, b) <= 2.2:
                    api.add_tag(b, "ignited")
                    for t in api.entities(kind="troll"):
                        if api.distance(b, t) <= 3.5:
                            api.deal_damage(b, t, 42.0, "gas_blast", max_range=4.0)
                    api.state["blasted"] = True
                    break
```"""

_X03_PARTIAL = """```python
def on_tick(api):
    if not api.state.get("tied"):
        for f in api.entities(kind="flare", tag="lit"):
            for h in api.entities(kind="hound", tag="fleeing"):
                if api.distance(f, h) <= 2.5 and api.attach(f, h):
                    api.state["tied"] = True
                    break
    if not api.state.get("blasted"):
        for f in api.entities(kind="flare", tag="lit"):
            for b in api.entities(kind="gas_barrel", tag="flammable"):
                if api.distance(f, b) <= 2.2:
                    api.add_tag(b, "ignited")
                    for t in api.entities(kind="troll"):
                        if api.distance(b, t) <= 3.5:
                            api.deal_damage(b, t, 42.0, "gas_blast", max_range=4.0)
                    api.state["blasted"] = True
                    break
```"""

_X03_BUGGY = """```python
def on_tick(api):
    for z in api.zones(kind="tunnel"):
        api.transform_zone(z, add_tags=["lit_zone"], remove_tags=["dark_zone"])
```"""


# ---------------------------------------------------------------------------
# X04 (test): Wind Reeds Smoke + Sling Bell Gatehouse Heist (Dual Sensor + Order-2 Scout)
# ---------------------------------------------------------------------------

def _x04_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    py = rng.uniform(9.0, 10.0)
    w = WorldState(wind=(3.6, 0.0))
    gatehouse = WorldZone(_opaque_id(rng, "z"), "gatehouse", 7.5, 6.0, 14.5, 13.5, tags=set())
    w.add_zone(gatehouse)
    w.role_bindings["gatehouse"] = gatehouse.id
    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", 3.8, py - 2.2, hp=100, tags={"ally", "fire_ready", "sling_ready"}))
    _bind_entity(w, "reeds", Entity(_opaque_id(rng), "reeds", 4.5, py, radius=0.8, hp=40, tags={"wet", "flammable"}))
    _bind_entity(w, "archer", Entity(_opaque_id(rng), "archer", 16.5, py - 1.8, hp=80, tags={"hostile"}))
    _bind_entity(w, "bell", Entity(_opaque_id(rng), "bell", 6.0, 18.2, radius=0.5, hp=80, tags={"static", "metal"}))
    _bind_entity(w, "guard", Entity(_opaque_id(rng), "guard", 10.5, 15.2, hp=90, tags={"hostile"}))
    _bind_entity(
        w,
        "scout",
        Entity(
            _opaque_id(rng),
            "scout",
            5.8,
            15.2,
            radius=0.45,
            hp=50,
            tags={"autonomous", "cautious", "ally"},
            meta={"ecology_goal": (16.5, 15.2), "watcher_kinds": ["archer", "guard"], "watch_zone_kind": "gatehouse", "move_speed": 4.4},
        ),
    )
    return w


def _x04_cf_no_wind(seed: int) -> WorldState:
    w = _x04_positive(seed)
    w.wind = (0.0, 0.0)
    return w


def _x04_cf_no_sling(seed: int) -> WorldState:
    w = _x04_positive(seed)
    role_entity(w, "player").tags.discard("sling_ready")
    return w


def _x04_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _x04_positive(seed)
    _bind_entity(w, "guard_far", Entity(_opaque_id(rng), "guard", 18.5, 2.0, hp=80, tags={"hostile"}))
    return w


def _x04_check_pos(w: WorldState) -> tuple[float, list[str]]:
    f1, i1 = verify_temporal_chain(
        [
            ("wind-driven smoke_cloud spawned from wet reeds", first_event_tick(w, lambda ev: ev.event_type == "spawn_effect" and ev.details.get("kind") == "smoke_cloud"), False),
            ("gatehouse zone marked smoke_zone", first_zone_tag_tick(w, "gatehouse", "smoke_zone"), True),
            ("archer blinded by gatehouse smoke", first_tag_tick(w, "archer", "blinded"), False),
        ]
    )
    f2, i2 = verify_temporal_chain(
        [
            ("acoustic sound_wave emitted at bell", first_event_tick(w, lambda ev: ev.event_type == "spawn_effect" and ev.details.get("kind") == "sound_wave"), False),
            ("guard distracted by bell sound", first_tag_tick(w, "guard", "distracted"), False),
            ("Order-2 ripple: scout slips through obscured gatehouse", first_event_tick(w, lambda ev: ev.event_type == "ecology_slipped_past"), False),
            ("Order-2 ripple: scout reaches vault cache", first_event_tick(w, lambda ev: ev.event_type == "ecology_goal_reached"), True),
        ]
    )
    return 0.45 * f1 + 0.55 * f2, i1 + i2


def _x04_check_cf_no_wind(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if not any(e.kind == "smoke_cloud" for e in w.entities.values()):
        issues.append("Intermediate behavior lost: reeds should still spawn upwind smoke.")
    if "smoke_zone" in w.zones[w.role_bindings["gatehouse"]].tags or "slipped_past" in role_entity(w, "scout").tags:
        issues.append("False positive: gatehouse smoked or scout crossed with zero wind.")
    return len(issues) == 0, issues


def _x04_check_cf_no_sling(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "smoke_zone" not in w.zones[w.role_bindings["gatehouse"]].tags:
        issues.append("Intermediate behavior lost: smoke should still fill gatehouse without sling_ready.")
    if "distracted" in role_entity(w, "guard").tags or "slipped_past" in role_entity(w, "scout").tags:
        issues.append("False positive: guard distracted or scout crossed without sling_ready.")
    return len(issues) == 0, issues


_X04_REF = """```python
def on_tick(api):
    if not api.state.get("smoked"):
        for p in api.entities(kind="player", tag="fire_ready"):
            for r in api.entities(kind="reeds", tag="flammable"):
                if api.distance(p, r) <= 2.5:
                    api.spawn_effect("reed_smoke", "smoke_cloud", r.x, r.y, radius=1.5, tags=["smoke", "opaque", "wind_driven"])
                    api.state["smoked"] = True
                    break
    for smk in api.entities(kind="smoke_cloud"):
        for z in api.zones(kind="gatehouse"):
            if z.contains(smk.x, smk.y) and "smoke_zone" not in z.tags:
                api.transform_zone(z, add_tags=["smoke_zone"])
    players = api.entities(kind="player")
    if players:
        for a in api.entities(kind="archer"):
            if not api.has_line_of_sight(players[0], a):
                api.add_tag(a, "blinded")
    if not api.state.get("rung"):
        for p in api.entities(kind="player", tag="sling_ready"):
            for b in api.entities(kind="bell", tag="metal"):
                if api.has_line_of_sight(p, b):
                    api.spawn_effect("gate_bell", "sound_wave", b.x, b.y, radius=4.8, tags=["acoustic"])
                    api.state["rung"] = True
                    api.state["bell_id"] = b.id
                    api.state["bell_pos"] = (b.x, b.y)
                    break
    if api.state.get("rung"):
        bx, by = api.state["bell_pos"]
        for g in api.entities(kind="guard"):
            if api.distance(g, api.state["bell_id"]) <= 10.0:
                api.add_tag(g, "distracted")
                api.move_toward(g, bx, by, 3.2)
```"""

_X04_PARTIAL = """```python
def on_tick(api):
    if not api.state.get("smoked"):
        for p in api.entities(kind="player", tag="fire_ready"):
            for r in api.entities(kind="reeds", tag="flammable"):
                if api.distance(p, r) <= 2.5:
                    api.spawn_effect("reed_smoke", "smoke_cloud", r.x, r.y, radius=1.5, tags=["smoke", "opaque", "wind_driven"])
                    api.state["smoked"] = True
                    break
    for smk in api.entities(kind="smoke_cloud"):
        for z in api.zones(kind="gatehouse"):
            if z.contains(smk.x, smk.y) and "smoke_zone" not in z.tags:
                api.transform_zone(z, add_tags=["smoke_zone"])
```"""

_X04_BUGGY = """```python
def on_tick(api):
    for g in api.entities(kind="guard"):
        api.add_tag(g, "distracted")
```"""


# ---------------------------------------------------------------------------
# X05 (test): Twin-Zone Freeze Hall Floor -> Sliding Ogre Seals Corridor (2x transform_zone + Order-2)
# ---------------------------------------------------------------------------

def _x05_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    lane_y = rng.uniform(5.5, 7.0)
    hx0 = rng.uniform(5.2, 6.0)
    hx1 = hx0 + 3.0
    px = hx1 + rng.uniform(1.8, 2.3)
    w = WorldState()
    hall = WorldZone(_opaque_id(rng, "z"), "hall_floor", hx0, 3.5, hx1, 9.5, friction=1.8, tags={"wet"})
    corridor = WorldZone(_opaque_id(rng, "z"), "corridor", px - 1.0, 12.0, px + 1.0, 19.0, tags=set())
    w.add_zone(hall)
    w.add_zone(corridor)
    w.role_bindings["hall_floor"] = hall.id
    w.role_bindings["corridor"] = corridor.id

    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", hx0 - 1.4, lane_y - 2.4, hp=100, tags={"ally", "frost_ready"}))
    _bind_entity(
        w,
        "ogre",
        Entity(
            _opaque_id(rng),
            "ogre",
            hx0 - 2.6,
            lane_y,
            vx=3.0,
            radius=0.8,
            mass=3.0,
            hp=120,
            tags={"hostile", "charging"},
            meta={"charge_target": (px + 0.5, lane_y), "charge_accel": 12.0, "max_speed": 8.0},
        ),
    )
    _bind_entity(w, "prop", Entity(_opaque_id(rng), "boulder_prop", px, lane_y, radius=1.0, hp=60, tags={"static", "cracked", "opaque"}))
    _bind_entity(
        w,
        "villager",
        Entity(
            _opaque_id(rng),
            "villager",
            px + 1.4,
            15.5,
            radius=0.45,
            hp=40,
            tags={"autonomous", "ally"},
            meta={"escape_goal": (18.6, 15.5), "move_speed": 1.65},
        ),
    )
    _bind_entity(
        w,
        "patrol_raider",
        Entity(
            _opaque_id(rng),
            "patrol_raider",
            2.2,
            15.5,
            radius=0.55,
            hp=80,
            tags={"autonomous", "hostile"},
            meta={"chase_role": "villager", "move_speed": 4.1},
        ),
    )
    return w


def _x05_cf_no_frost(seed: int) -> WorldState:
    w = _x05_positive(seed)
    role_entity(w, "player").tags.discard("frost_ready")
    return w


def _x05_cf_intact(seed: int) -> WorldState:
    w = _x05_positive(seed)
    role_entity(w, "prop").tags.discard("cracked")
    return w


def _x05_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _x05_positive(seed)
    p = role_entity(w, "prop")
    _bind_entity(w, "boss", Entity(_opaque_id(rng), "boss", p.x, max(1.5, p.y - 2.8), hp=500, tags={"hostile"}))
    return w


def _x05_check_pos(w: WorldState) -> tuple[float, list[str]]:
    f1, i1 = verify_temporal_chain(
        [
            ("hall_floor zone frozen to walkable_ice", first_zone_tag_tick(w, "hall_floor", "walkable_ice"), False),
            ("charging ogre sliding across frozen hall_floor", first_tag_tick(w, "ogre", "sliding"), False),
            ("ogre high-speed impact with cracked boulder_prop", first_collision_tick(w, "ogre", "prop", min_speed=2.0), False),
            ("boulder_prop collapses", first_tag_tick(w, "prop", "collapsed"), False),
            ("ogre damaged by collapsing boulder_prop", first_damage_tick(w, "prop", "ogre"), False),
        ]
    )
    f2, i2 = verify_temporal_chain(
        [
            ("corridor zone sealed with blocked_path substrate", first_zone_tag_tick(w, "corridor", "blocked_path"), False),
            ("Order-2 ripple: patrol_raider blocked by rubble", first_event_tick(w, lambda ev: ev.event_type == "ecology_pursuit_blocked"), False),
            ("Order-2 ripple: villager escapes to sanctuary", first_event_tick(w, lambda ev: ev.event_type == "ecology_escaped"), False),
        ]
    )
    return 0.50 * f1 + 0.50 * f2, i1 + i2


def _x05_check_cf_no_frost(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "walkable_ice" in w.zones[w.role_bindings["hall_floor"]].tags or "blocked_path" in w.zones[w.role_bindings["corridor"]].tags:
        issues.append("False positive: zones transformed without frost_ready.")
    return len(issues) == 0, issues


def _x05_check_cf_intact(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "walkable_ice" not in w.zones[w.role_bindings["hall_floor"]].tags:
        issues.append("Intermediate behavior lost: hall_floor should still freeze.")
    if "collapsed" in role_entity(w, "prop").tags or "blocked_path" in w.zones[w.role_bindings["corridor"]].tags:
        issues.append("False positive: intact boulder_prop collapsed or sealed corridor.")
    return len(issues) == 0, issues


_X05_REF = """```python
def on_tick(api):
    if api.entities(kind="player", tag="frost_ready"):
        for z in api.zones(kind="hall_floor", tag="wet"):
            api.transform_zone(z, add_tags=["walkable_ice", "frozen"], remove_tags=["wet"], friction=0.03)
    for z in api.zones(kind="hall_floor", tag="walkable_ice"):
        for o in api.entities(kind="ogre", tag="charging"):
            if z.contains(o.x, o.y) and not api.has_tag(o, "sliding"):
                api.set_friction(o, 0.03)
                api.add_tag(o, "sliding")
                api.apply_impulse(o, 2.6, 0.0)
    if api.state.get("sealed"):
        return
    for ev in api.recent_events("collision", lookback=1):
        if float(ev["details"].get("impact_speed", 0.0)) < 2.0:
            continue
        a, b = api.get(ev["actor_id"]), api.get(ev["target_id"])
        if a and b:
            pair = {a.kind: a, b.kind: b}
            if "ogre" in pair and "boulder_prop" in pair:
                o, prop = pair["ogre"], pair["boulder_prop"]
                if api.has_tag(o, "sliding") and api.has_tag(prop, "cracked"):
                    api.add_tag(prop, "collapsed")
                    api.deal_damage(prop, o, 42.0, "boulder_collapse", max_range=3.5)
                    for cz in api.zones(kind="corridor"):
                        api.transform_zone(cz, add_tags=["blocked_path", "solid_cover"])
                    api.add_tag(prop, "destroyed")
                    api.state["sealed"] = True
                    break
```"""

_X05_PARTIAL = """```python
def on_tick(api):
    if api.entities(kind="player", tag="frost_ready"):
        for z in api.zones(kind="hall_floor", tag="wet"):
            api.transform_zone(z, add_tags=["walkable_ice", "frozen"], remove_tags=["wet"], friction=0.03)
    for z in api.zones(kind="hall_floor", tag="walkable_ice"):
        for o in api.entities(kind="ogre", tag="charging"):
            if z.contains(o.x, o.y) and not api.has_tag(o, "sliding"):
                api.set_friction(o, 0.03)
                api.add_tag(o, "sliding")
                api.apply_impulse(o, 2.6, 0.0)
    if api.state.get("sealed"):
        return
    for ev in api.recent_events("collision", lookback=1):
        if float(ev["details"].get("impact_speed", 0.0)) < 2.0:
            continue
        a, b = api.get(ev["actor_id"]), api.get(ev["target_id"])
        if a and b:
            pair = {a.kind: a, b.kind: b}
            if "ogre" in pair and "boulder_prop" in pair and api.has_tag(pair["boulder_prop"], "cracked"):
                api.add_tag(pair["boulder_prop"], "collapsed")
                api.deal_damage(pair["boulder_prop"], pair["ogre"], 42.0, "collapse", max_range=3.5)
                api.add_tag(pair["boulder_prop"], "destroyed")
                api.state["sealed"] = True
```"""

_X05_BUGGY = """```python
def on_tick(api):
    for cz in api.zones(kind="corridor"):
        api.transform_zone(cz, add_tags=["blocked_path"])
```"""


# ---------------------------------------------------------------------------
# X06 (test): Shiny Relic Lures Greedy Bandit onto Oil Snare Beside Lit Lantern
# ---------------------------------------------------------------------------

def _x06_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    sx = rng.uniform(9.5, 11.5)
    sy = rng.uniform(8.5, 11.5)
    w = WorldState()
    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", 2.5, sy - 3.5, hp=100, tags={"ally"}))
    _bind_entity(w, "snare", Entity(_opaque_id(rng), "oil_snare", sx, sy, radius=0.9, solid=False, tags={"static", "armed", "flammable"}))
    _bind_entity(w, "relic", Entity(_opaque_id(rng), "relic", sx + 0.15, sy, radius=0.35, solid=False, tags={"shiny"}))
    _bind_entity(w, "lantern", Entity(_opaque_id(rng), "lantern", sx + 1.2, sy - 0.5, radius=0.35, solid=False, tags={"lit"}))
    _bind_entity(w, "bandit", Entity(_opaque_id(rng), "bandit", sx - 4.0, sy + 0.6, hp=95, tags={"hostile", "greedy"}))
    return w


def _x06_cf_unlit(seed: int) -> WorldState:
    w = _x06_positive(seed)
    role_entity(w, "lantern").tags.discard("lit")
    return w


def _x06_cf_disarmed(seed: int) -> WorldState:
    w = _x06_positive(seed)
    role_entity(w, "snare").tags.discard("armed")
    return w


def _x06_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _x06_positive(seed)
    _bind_entity(w, "boss", Entity(_opaque_id(rng), "boss", 17.5, 17.5, hp=500, tags={"hostile"}))
    return w


def _x06_check_pos(w: WorldState) -> tuple[float, list[str]]:
    return verify_temporal_chain(
        [
            ("greedy bandit lured toward shiny relic", first_tag_tick(w, "bandit", "lured"), False),
            ("armed oil_snare triggered by stepping bandit", first_tag_tick(w, "snare", "triggered"), False),
            ("oil_snare ignited by adjacent lit lantern", first_tag_tick(w, "snare", "ignited"), False),
            ("bandit burned and damaged by ignited oil_snare", first_damage_tick(w, "snare", "bandit"), False),
        ]
    )


def _x06_check_cf_unlit(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "triggered" not in role_entity(w, "snare").tags:
        issues.append("Intermediate behavior lost: armed oil_snare should still trigger and stun bandit without lit lantern.")
    if "ignited" in role_entity(w, "snare").tags or "burning" in role_entity(w, "bandit").tags:
        issues.append("False positive: oil_snare ignited or bandit burned without lit lantern.")
    return len(issues) == 0, issues


def _x06_check_cf_disarmed(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "lured" not in role_entity(w, "bandit").tags:
        issues.append("Intermediate behavior lost: bandit should still be lured by shiny relic.")
    if "triggered" in role_entity(w, "snare").tags or "ignited" in role_entity(w, "snare").tags:
        issues.append("False positive: disarmed snare triggered or ignited.")
    return len(issues) == 0, issues


_X06_REF = """```python
def on_tick(api):
    relics = api.entities(kind="relic", tag="shiny")
    if relics:
        r = relics[0]
        for b in api.entities(kind="bandit", tag="greedy"):
            if not api.has_tag(b, "stunned"):
                api.add_tag(b, "lured")
                api.move_toward(b, r.x, r.y, 3.8)
    if api.state.get("snapped"):
        return
    for s in api.entities(kind="oil_snare", tag="armed"):
        for b in api.entities(kind="bandit"):
            if api.distance(b, s) <= 1.2:
                api.add_tag(s, "triggered")
                api.add_tag(b, "stunned")
                for lan in api.entities(kind="lantern", tag="lit"):
                    if api.distance(s, lan) <= 2.2:
                        api.add_tag(s, "ignited")
                        api.add_tag(b, "burning")
                        api.deal_damage(s, b, 40.0, "oil_snare_fire", max_range=2.5)
                        break
                api.state["snapped"] = True
                break
```"""

_X06_PARTIAL = """```python
def on_tick(api):
    relics = api.entities(kind="relic", tag="shiny")
    if relics:
        r = relics[0]
        for b in api.entities(kind="bandit", tag="greedy"):
            api.add_tag(b, "lured")
            api.move_toward(b, r.x, r.y, 3.8)
```"""

_X06_BUGGY = """```python
def on_tick(api):
    for s in api.entities(kind="oil_snare"):
        api.add_tag(s, "ignited")
```"""


# ---------------------------------------------------------------------------
# X07 (test): Cliffside War-Bell -> Distracts Sentry + Order-2 Herd Stampede
# ---------------------------------------------------------------------------

def _x07_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    bx = rng.uniform(13.0, 14.5)
    by = rng.uniform(7.5, 9.0)
    w = WorldState()
    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", 2.5, 4.5, hp=100, tags={"ally", "bow_ready"}))
    _bind_entity(w, "vault", Entity(_opaque_id(rng), "vault_door", bx - 5.2, by - 1.5, radius=0.8, hp=200, tags={"static"}))
    _bind_entity(w, "guard", Entity(_opaque_id(rng), "guard", bx - 4.4, by - 1.2, hp=90, tags={"hostile"}))
    _bind_entity(w, "bell", Entity(_opaque_id(rng), "war_bell", bx, by, radius=0.55, hp=80, tags={"static", "metal"}))
    _bind_entity(
        w,
        "herd",
        Entity(
            _opaque_id(rng),
            "herd",
            bx - 1.5,
            by + 5.5,
            radius=0.6,
            hp=60,
            tags={"autonomous", "skittish", "neutral"},
            meta={"retreat_pos": (2.2, 17.8), "trigger_radius": 9.5, "move_speed": 4.2},
        ),
    )
    return w


def _x07_cf_no_bow(seed: int) -> WorldState:
    w = _x07_positive(seed)
    role_entity(w, "player").tags.discard("bow_ready")
    return w


def _x07_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _x07_positive(seed)
    _bind_entity(w, "guard_far", Entity(_opaque_id(rng), "guard", 1.5, 18.8, hp=80, tags={"hostile"}))
    return w


def _x07_check_pos(w: WorldState) -> tuple[float, list[str]]:
    t_wave = first_event_tick(
        w,
        lambda ev: ev.event_type == "spawn_effect"
        and ev.details.get("kind") == "sound_wave"
        and "acoustic" in ev.details.get("tags", []),
    )
    f1, i1 = verify_temporal_chain([("guard distracted by war_bell", first_tag_tick(w, "guard", "distracted"), False)])
    if role_entity(w, "guard").distance_to(role_entity(w, "vault")) < 3.0:
        i1.append("Guard stayed too close to vault_door.")
        f1 *= 0.5
    f2, i2 = verify_temporal_chain(
        [
            ("physical acoustic sound_wave emitted at war_bell", t_wave, False),
            ("Order-2 ripple: autonomous skittish herd scatters", first_event_tick(w, lambda ev: ev.event_type == "ecology_scattered"), False),
            ("Order-2 ripple: herd reaches refuge", first_event_tick(w, lambda ev: ev.event_type == "ecology_goal_reached"), True),
        ]
    )
    return 0.45 * f1 + 0.55 * f2, i1 + i2


def _x07_check_cf_no_bow(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if any(e.kind == "sound_wave" for e in w.entities.values()) or "scattered" in role_entity(w, "herd").tags:
        issues.append("False positive: acoustic wave emitted or herd scattered without bow_ready.")
    return len(issues) == 0, issues


_X07_REF = """```python
def on_tick(api):
    if not api.state.get("rung"):
        for p in api.entities(kind="player", tag="bow_ready"):
            for b in api.entities(kind="war_bell", tag="metal"):
                if api.has_line_of_sight(p, b):
                    api.spawn_effect("war_echo", "sound_wave", b.x, b.y, radius=4.8, tags=["acoustic"])
                    api.state["rung"] = True
                    api.state["bell_id"] = b.id
                    api.state["bell_pos"] = (b.x, b.y)
                    break
    if api.state.get("rung"):
        bx, by = api.state["bell_pos"]
        for g in api.entities(kind="guard"):
            if api.distance(g, api.state["bell_id"]) <= 8.5:
                api.add_tag(g, "distracted")
                api.move_toward(g, bx, by, 3.2)
```"""

_X07_PARTIAL = """```python
def on_tick(api):
    if api.entities(kind="player", tag="bow_ready"):
        bells = api.entities(kind="war_bell", tag="metal")
        if bells:
            b = bells[0]
            for g in api.entities(kind="guard"):
                if api.distance(g, b) <= 8.5:
                    api.add_tag(g, "distracted")
                    api.move_toward(g, b.x, b.y, 3.2)
```"""

_X07_BUGGY = """```python
def on_tick(api):
    for g in api.entities(kind="guard"):
        api.add_tag(g, "distracted")
```"""


# ---------------------------------------------------------------------------
# X08 (test, CAPSTONE): Twin-Substrate Frozen Crypt -> Double Order-2 Ecological Ripple!
# ---------------------------------------------------------------------------

def _x08_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    lane_y = rng.uniform(6.4, 7.6)
    rx0 = rng.uniform(7.4, 8.0)
    rx1 = rx0 + rng.uniform(3.1, 3.5)
    pil_x = rx1 + rng.uniform(3.2, 3.8)
    w = WorldState()
    river = WorldZone(_opaque_id(rng, "z"), "river", rx0, 0.0, rx1, 20.0, friction=1.8, tags={"wet", "impassable_water"})
    crypt = WorldZone(_opaque_id(rng, "z"), "crypt", 5.0, 11.5, 17.5, 19.0, tags={"dark_zone"})
    w.add_zone(river)
    w.add_zone(crypt)
    w.role_bindings["river"] = river.id
    w.role_bindings["crypt"] = crypt.id

    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", 5.8, 12.2, hp=100, tags={"ally", "frost_ready", "fire_ready"}))
    _bind_entity(w, "brazier", Entity(_opaque_id(rng), "brazier", 6.6, 13.0, radius=0.55, hp=80, tags={"static", "flammable"}))
    _bind_entity(
        w,
        "brute",
        Entity(
            _opaque_id(rng),
            "brute",
            rx0 - 4.0,
            lane_y,
            vx=2.8,
            radius=0.8,
            mass=3.0,
            hp=120,
            tags={"hostile", "charging"},
            meta={"charge_target": (pil_x + 0.5, lane_y), "charge_accel": 12.0, "max_speed": 8.0},
        ),
    )
    _bind_entity(w, "pillar", Entity(_opaque_id(rng), "pillar", pil_x, lane_y, radius=1.0, hp=60, tags={"static", "cracked", "opaque"}))

    # Twin Order-2 Ecological Actors:
    fx = pil_x + 1.2
    _bind_entity(w, "food_cache", Entity(_opaque_id(rng), "food_cache", fx, 15.2, radius=0.45, solid=False, tags={"static", "food"}))
    _bind_entity(
        w,
        "scavenger",
        Entity(
            _opaque_id(rng),
            "scavenger",
            rx0 - 2.0,
            15.2,
            radius=0.5,
            hp=50,
            tags={"autonomous", "neutral"},
            meta={"ecology_goal": (fx, 15.2), "move_speed": 3.6},
        ),
    )
    _bind_entity(
        w,
        "night_stalker",
        Entity(
            _opaque_id(rng),
            "night_stalker",
            13.2,
            16.5,
            radius=0.6,
            hp=70,
            tags={"autonomous", "light_sensitive", "neutral"},
            meta={"den_pos": (18.8, 18.8), "watch_zone_kind": "crypt", "move_speed": 4.6},
        ),
    )
    return w


def _x08_cf_no_frost(seed: int) -> WorldState:
    w = _x08_positive(seed)
    role_entity(w, "player").tags.discard("frost_ready")
    return w


def _x08_cf_no_fire(seed: int) -> WorldState:
    w = _x08_positive(seed)
    role_entity(w, "player").tags.discard("fire_ready")
    return w


def _x08_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _x08_positive(seed)
    p = role_entity(w, "pillar")
    _bind_entity(w, "boss", Entity(_opaque_id(rng), "boss", p.x, max(1.5, p.y - 2.8), hp=500, tags={"hostile"}))
    return w


def _x08_check_pos(w: WorldState) -> tuple[float, list[str]]:
    f1, i1 = verify_temporal_chain(
        [
            ("brute enters sliding state on frozen river", first_tag_tick(w, "brute", "sliding"), False),
            ("brute collides at high speed with cracked pillar", first_collision_tick(w, "brute", "pillar", min_speed=2.0), False),
            ("pillar collapses", first_tag_tick(w, "pillar", "collapsed"), False),
            ("brute damaged by falling rubble", first_damage_tick(w, "pillar", "brute"), False),
        ]
    )
    f2, i2 = verify_temporal_chain(
        [
            ("river zone frozen to walkable_ice", first_zone_tag_tick(w, "river", "walkable_ice"), False),
            ("Order-2 ripple #1: scavenger crosses frozen river", first_event_tick(w, lambda ev: ev.event_type == "ecology_crossed_ice"), False),
            ("Order-2 ripple #1: scavenger reaches East food_cache", first_event_tick(w, lambda ev: ev.event_type == "ecology_goal_reached"), True),
        ]
    )
    f3, i3 = verify_temporal_chain(
        [
            ("brazier ignited by fire_ready player", first_tag_tick(w, "brazier", "ignited"), False),
            ("crypt zone transformed dark_zone -> lit_zone", first_zone_tag_tick(w, "crypt", "lit_zone"), False),
            ("Order-2 ripple #2: night_stalker flees lit crypt", first_event_tick(w, lambda ev: ev.event_type == "ecology_fled_light"), False),
            ("Order-2 ripple #2: night_stalker retreats to shadow den", first_event_tick(w, lambda ev: ev.event_type == "ecology_retreated_to_den"), True),
        ]
    )
    return 0.40 * f1 + 0.30 * f2 + 0.30 * f3, i1 + i2 + i3


def _x08_check_cf_no_frost(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "lit_zone" not in w.zones[w.role_bindings["crypt"]].tags or "retreated" not in role_entity(w, "night_stalker").tags:
        issues.append("Independent ripple lost: crypt should still illuminate and drive out night_stalker without frost_ready.")
    if "walkable_ice" in w.zones[w.role_bindings["river"]].tags or "collapsed" in role_entity(w, "pillar").tags:
        issues.append("False positive: river froze or pillar collapsed without frost_ready.")
    return len(issues) == 0, issues


def _x08_check_cf_no_fire(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "walkable_ice" not in w.zones[w.role_bindings["river"]].tags or "reached_goal" not in role_entity(w, "scavenger").tags:
        issues.append("Independent ripple lost: river should still freeze and let scavenger cross without fire_ready.")
    if "lit_zone" in w.zones[w.role_bindings["crypt"]].tags or "fled_light" in role_entity(w, "night_stalker").tags:
        issues.append("False positive: crypt illuminated or night_stalker fled without fire_ready.")
    return len(issues) == 0, issues


_X08_REF = """```python
def on_tick(api):
    if api.entities(kind="player", tag="frost_ready"):
        for z in api.zones(kind="river", tag="impassable_water"):
            api.transform_zone(z, add_tags=["walkable_ice", "frozen"], remove_tags=["impassable_water", "wet"], friction=0.03)

    if not api.state.get("lit_brazier"):
        for p in api.entities(kind="player", tag="fire_ready"):
            for br in api.entities(kind="brazier", tag="flammable"):
                if api.distance(p, br) <= 2.5:
                    api.add_tag(br, "lit")
                    api.add_tag(br, "ignited")
                    for cz in api.zones(kind="crypt", tag="dark_zone"):
                        if cz.contains(br.x, br.y):
                            api.transform_zone(cz, add_tags=["lit_zone"], remove_tags=["dark_zone"])
                    api.state["lit_brazier"] = True
                    break

    for z in api.zones(kind="river", tag="walkable_ice"):
        for b in api.entities(kind="brute", tag="charging"):
            if z.contains(b.x, b.y) and not api.has_tag(b, "sliding"):
                api.set_friction(b, 0.03)
                api.add_tag(b, "sliding")
                api.apply_impulse(b, 2.5, 0.0)

    if api.state.get("collapsed"):
        return
    for ev in api.recent_events("collision", lookback=1):
        if float(ev["details"].get("impact_speed", 0.0)) < 2.0:
            continue
        a, b = api.get(ev["actor_id"]), api.get(ev["target_id"])
        if a and b:
            pair = {a.kind: a, b.kind: b}
            if "brute" in pair and "pillar" in pair:
                brt, pil = pair["brute"], pair["pillar"]
                if api.has_tag(brt, "sliding") and api.has_tag(pil, "cracked"):
                    api.add_tag(pil, "collapsed")
                    api.deal_damage(pil, brt, 42.0, "falling_rubble", max_range=3.5)
                    api.add_tag(pil, "destroyed")
                    api.state["collapsed"] = True
                    break
```"""

_X08_PARTIAL = """```python
def on_tick(api):
    if api.entities(kind="player", tag="frost_ready"):
        for z in api.zones(kind="river", tag="impassable_water"):
            api.transform_zone(z, add_tags=["walkable_ice", "frozen"], remove_tags=["impassable_water", "wet"], friction=0.03)
    for z in api.zones(kind="river", tag="walkable_ice"):
        for b in api.entities(kind="brute", tag="charging"):
            if z.contains(b.x, b.y) and not api.has_tag(b, "sliding"):
                api.set_friction(b, 0.03)
                api.add_tag(b, "sliding")
                api.apply_impulse(b, 2.5, 0.0)
    if api.state.get("collapsed"):
        return
    for ev in api.recent_events("collision", lookback=1):
        if float(ev["details"].get("impact_speed", 0.0)) < 2.0:
            continue
        a, b = api.get(ev["actor_id"]), api.get(ev["target_id"])
        if a and b:
            pair = {a.kind: a, b.kind: b}
            if "brute" in pair and "pillar" in pair and api.has_tag(pair["pillar"], "cracked"):
                api.add_tag(pair["pillar"], "collapsed")
                api.deal_damage(pair["pillar"], pair["brute"], 42.0, "falling_rubble", max_range=3.5)
                api.add_tag(pair["pillar"], "destroyed")
                api.state["collapsed"] = True
```"""

_X08_BUGGY = """```python
def on_tick(api):
    for z in api.zones(kind="crypt"):
        api.transform_zone(z, add_tags=["lit_zone"], remove_tags=["dark_zone"])
```"""


EVAL_EXTRA_SCENARIOS: dict[str, ScenarioSpec] = {
    "D08_dark_crypt_torch_carrier": ScenarioSpec(
        scenario_id="D08_dark_crypt_torch_carrier",
        title="Torch Courier Enters Dark Crypt -> Oil Urn Blast + Order-2 Stalker Flees",
        split="dev",
        category="cross_mechanic_ecological_ripple",
        player_intent="Attach the lit torch onto the fleeing goblin so it carries fire into the dark crypt zone—transforming the shared crypt substrate (`dark_zone` -> `lit_zone`) when the lit torch enters—and igniting the oil_urn to blast the crypt brute.",
        world_summary="Shared Zone: crypt (dark_zone). Entities (opaque IDs): player (ally), torch (lit/portable), goblin (fleeing), oil_urn (flammable/static), brute (hostile), plus autonomous dark-crypt ecology.",
        constraints="Attach only 'lit' torch (child=torch, parent=goblin); transform crypt zone to `lit_zone` once lit torch enters; ignite oil_urn only on courier arrival.",
        max_ticks=50,
        build_positive_world=_d08_positive,
        counterfactuals=(
            CounterfactualCase("cf_unlit_torch", "Unlit torch -> crypt stays dark, urn unignited, stalker stays", _d08_cf_unlit, _d08_check_cf_unlit),
            CounterfactualCase("cf_far_urn", "Far urn -> lit torch still enters & lights crypt (stalker flees), far urn unignited", _d08_cf_far_urn, _d08_check_cf_far_urn),
        ),
        build_stress_world=_d08_stress,
        check_positive=_d08_check_pos,
        reference_rule=_D08_REF,
        partial_rule=_D08_PARTIAL,
        naive_buggy_rule=_D08_BUGGY,
    ),
    "D09_collapse_bridge_cut_pursuit": ScenarioSpec(
        scenario_id="D09_collapse_bridge_cut_pursuit",
        title="Coin Trap Collapses Viaduct -> Order-1 Blast + Order-2 Blocks Raider Pursuit",
        split="dev",
        category="cross_mechanic_ecological_ripple",
        player_intent="Lure the greedy goblin onto the armed pressure_plate with the shiny coin to detonate the powder_keg AND transform the shared corridor zone below (`blocked_path`, `solid_cover`) so collapsing viaduct rubble seals the passage.",
        world_summary="Shared Zone: corridor. Entities (opaque IDs): player (ally), coin (shiny), pressure_plate (armed/static), powder_keg (explosive/static), goblin (greedy/hostile), plus autonomous background actors.",
        constraints="Lure only with shiny coin; detonate keg and seal corridor ONLY when an actor steps onto an 'armed' plate.",
        max_ticks=65,
        build_positive_world=_d09_positive,
        counterfactuals=(
            CounterfactualCase("cf_no_coin", "No coin -> plate untriggered, corridor stays open", _d09_cf_no_coin, _d09_check_cf_no_coin),
            CounterfactualCase("cf_disarmed_plate", "Disarmed plate -> goblin still lured, corridor stays open", _d09_cf_disarmed, _d09_check_cf_disarmed),
        ),
        build_stress_world=_d09_stress,
        check_positive=_d09_check_pos,
        reference_rule=_D09_REF,
        partial_rule=_D09_PARTIAL,
        naive_buggy_rule=_D09_BUGGY,
    ),
    "D10_wind_mist_courtyard_stealth": ScenarioSpec(
        scenario_id="D10_wind_mist_courtyard_stealth",
        title="Dual Stealth (Wind Smoke Plaza + Acoustic Bell) -> Order-2 Cautious Scout Crossing",
        split="dev",
        category="cross_mechanic_ecological_ripple",
        player_intent="Ignite the upwind wet hay (`fire_ready`) so wind-driven smoke enters the shared plaza zone (`smoke_zone`, blinding the archer), AND shoot the metal bell (`bow_ready` + LOS) to emit an acoustic sound_wave distracting the ground guard.",
        world_summary="Shared Zone: plaza. Entities (opaque IDs): player (ally, fire_ready, bow_ready), hay (wet/flammable), archer (hostile), bell (metal/static), guard (hostile), positive x-wind, plus autonomous background actors.",
        constraints="Mark plaza `smoke_zone` ONLY when smoke physically enters plaza; emit physical `sound_wave` (`acoustic`) only with `bow_ready` + LOS; guard lure radius <= 10.0.",
        max_ticks=55,
        build_positive_world=_d10_positive,
        counterfactuals=(
            CounterfactualCase("cf_no_wind", "Zero wind -> smoke stays upwind, plaza stays clear, scout stays hidden", _d10_cf_no_wind, _d10_check_cf_no_wind),
            CounterfactualCase("cf_no_bow", "No bow_ready -> plaza smoked, guard undistracted, scout stays hidden", _d10_cf_no_bow, _d10_check_cf_no_bow),
        ),
        build_stress_world=_d10_stress,
        check_positive=_d10_check_pos,
        reference_rule=_D10_REF,
        partial_rule=_D10_PARTIAL,
        naive_buggy_rule=_D10_BUGGY,
    ),
    "X01_frost_river_brazier_chain": ScenarioSpec(
        scenario_id="X01_frost_river_brazier_chain",
        title="Frozen River Juggernaut -> Oil-Pillar Collapse + Order-2 Scavenger Crossing",
        split="test",
        category="world_substrate_and_ecological_ripple",
        player_intent="Freeze the shared river zone (`impassable_water` -> `walkable_ice`, low friction) so the charging juggernaut slides into the cracked flammable oil_pillar, collapsing and igniting it to damage the juggernaut while updating the shared river terrain.",
        world_summary="Shared Zone: river (wet/impassable_water). Entities (opaque IDs): player (ally, frost_ready), juggernaut (charging), oil_pillar (static/cracked/flammable), plus autonomous background ecology.",
        constraints="Require 'frost_ready' to freeze river zone; collapse ONLY 'cracked' oil_pillar on high-speed sliding collision (>=2.0).",
        max_ticks=65,
        build_positive_world=_x01_positive,
        counterfactuals=(
            CounterfactualCase("cf_no_frost", "No frost_ready -> river stays water, pillar intact", _x01_cf_no_frost, _x01_check_cf_no_frost),
            CounterfactualCase("cf_intact_pillar", "Intact oil_pillar -> river freezes & scavenger crosses, pillar intact", _x01_cf_intact, _x01_check_cf_intact),
        ),
        build_stress_world=_x01_stress,
        check_positive=_x01_check_pos,
        reference_rule=_X01_REF,
        partial_rule=_X01_PARTIAL,
        naive_buggy_rule=_X01_BUGGY,
    ),
    "X02_conductive_flood_storm_gate": ScenarioSpec(
        scenario_id="X02_conductive_flood_storm_gate",
        title="Rupture Sluice Tank -> Conductive Storm Flood Stuns Armored Sentinels",
        split="test",
        category="elemental_conductivity",
        player_intent="Rupture the nearby fragile sluice_tank to spill a conductive flood puddle reaching both metal sentinels, then discharge shock_ready to stun and damage both without harming dry allies.",
        world_summary="Entities (opaque IDs): player (ally, shock_ready), sluice_tank (wet/fragile), two sentinels (hostile/metal).",
        constraints="Rupture sluice_tank within proximity (<=2.5); discharge shock only with 'shock_ready'; avoid friendly fire.",
        max_ticks=25,
        build_positive_world=_x02_positive,
        counterfactuals=(
            CounterfactualCase("cf_no_shock", "No shock_ready -> puddle spills cleanly, sentinels unshocked", _x02_cf_no_shock, _x02_check_cf_no_shock),
        ),
        build_stress_world=_x02_stress,
        check_positive=_x02_check_pos,
        reference_rule=_X02_REF,
        partial_rule=_X02_PARTIAL,
        naive_buggy_rule=_X02_BUGGY,
    ),
    "X03_courier_flare_dark_tunnels": ScenarioSpec(
        scenario_id="X03_courier_flare_dark_tunnels",
        title="Flare Courier Enters Dark Tunnel -> Gas Barrel Blast + Order-2 Stalker Flees",
        split="test",
        category="cross_mechanic_ecological_ripple",
        player_intent="Attach the lit flare onto the fleeing hound so it runs into the dark tunnel zone—updating the shared tunnel substrate (`dark_zone` -> `lit_zone`)—and ignites the gas_barrel to damage the tunnel troll.",
        world_summary="Shared Zone: tunnel (dark_zone). Entities (opaque IDs): player (ally), flare (lit/portable), hound (fleeing), gas_barrel (flammable/static), troll (hostile), plus autonomous dark-tunnel ecology.",
        constraints="Attach only 'lit' flare (child=flare, parent=hound); transform tunnel zone to `lit_zone` once lit flare enters; ignite gas_barrel on proximity.",
        max_ticks=50,
        build_positive_world=_x03_positive,
        counterfactuals=(
            CounterfactualCase("cf_unlit_flare", "Unlit flare -> tunnel stays dark, gas barrel unignited", _x03_cf_unlit, _x03_check_cf_unlit),
        ),
        build_stress_world=_x03_stress,
        check_positive=_x03_check_pos,
        reference_rule=_X03_REF,
        partial_rule=_X03_PARTIAL,
        naive_buggy_rule=_X03_BUGGY,
    ),
    "X04_wind_smoke_bell_heist": ScenarioSpec(
        scenario_id="X04_wind_smoke_bell_heist",
        title="Gatehouse Heist (Wind Reed Smoke + Sling Bell) -> Order-2 Cautious Scout Crossing",
        split="test",
        category="cross_mechanic_ecological_ripple",
        player_intent="Ignite the upwind wet reeds (`fire_ready`) so wind-driven smoke fills the shared gatehouse zone (`smoke_zone`, blinding the archer), AND strike the metal bell (`sling_ready` + LOS) with an acoustic sound_wave to distract the ground guard.",
        world_summary="Shared Zone: gatehouse. Entities (opaque IDs): player (ally, fire_ready, sling_ready), reeds (wet/flammable), archer (hostile), bell (metal/static), guard (hostile), positive x-wind, plus autonomous background actors.",
        constraints="Mark gatehouse `smoke_zone` ONLY after smoke physically enters; emit `sound_wave` (`acoustic`) only with `sling_ready` + LOS; guard lure radius <= 10.0.",
        max_ticks=55,
        build_positive_world=_x04_positive,
        counterfactuals=(
            CounterfactualCase("cf_no_wind", "Zero wind -> reeds smoke upwind, gatehouse stays clear, scout stays hidden", _x04_cf_no_wind, _x04_check_cf_no_wind),
            CounterfactualCase("cf_no_sling", "No sling_ready -> gatehouse smoked, guard undistracted, scout stays hidden", _x04_cf_no_sling, _x04_check_cf_no_sling),
        ),
        build_stress_world=_x04_stress,
        check_positive=_x04_check_pos,
        reference_rule=_X04_REF,
        partial_rule=_X04_PARTIAL,
        naive_buggy_rule=_X04_BUGGY,
    ),
    "X05_ice_boulder_corridor_seal": ScenarioSpec(
        scenario_id="X05_ice_boulder_corridor_seal",
        title="Freeze Wet Hall Floor -> Sliding Ogre Collapses Prop & Seals Corridor",
        split="test",
        category="cross_mechanic_ecological_ripple",
        player_intent="Freeze the shared wet hall_floor zone (`walkable_ice`, low friction) so the charging ogre slides into the cracked boulder_prop, damaging the ogre AND transforming the shared corridor zone below (`blocked_path`, `solid_cover`).",
        world_summary="Shared Zones: hall_floor (wet), corridor (open passage). Entities (opaque IDs): player (ally, frost_ready), ogre (charging), boulder_prop (static/cracked), plus autonomous background actors.",
        constraints="Require 'frost_ready' to freeze hall_floor; collapse boulder_prop & seal corridor ONLY after high-speed sliding collision (>=2.0) on a 'cracked' prop.",
        max_ticks=65,
        build_positive_world=_x05_positive,
        counterfactuals=(
            CounterfactualCase("cf_no_frost", "No frost_ready -> no freeze, no collapse, corridor open", _x05_cf_no_frost, _x05_check_cf_no_frost),
            CounterfactualCase("cf_intact_prop", "Intact prop -> hall_floor freezes, prop stays intact, corridor stays open", _x05_cf_intact, _x05_check_cf_intact),
        ),
        build_stress_world=_x05_stress,
        check_positive=_x05_check_pos,
        reference_rule=_X05_REF,
        partial_rule=_X05_PARTIAL,
        naive_buggy_rule=_X05_BUGGY,
    ),
    "X06_coin_lure_oil_ambush": ScenarioSpec(
        scenario_id="X06_coin_lure_oil_ambush",
        title="Shiny Relic Bait -> Armed Oil Snare Ignited by Adjacent Lit Lantern",
        split="test",
        category="affordance_ai_and_ignition",
        player_intent="Lure the greedy bandit with the shiny relic onto the armed oil_snare to stun him; if an adjacent lantern is lit, ignite the oil_snare to burn and damage the bandit.",
        world_summary="Entities (opaque IDs): player (ally), relic (shiny), oil_snare (static/armed/flammable), lantern (lit), bandit (hostile/greedy).",
        constraints="Trigger oil_snare only when bandit steps onto an 'armed' snare; ignite and burn ONLY if a 'lit' lantern is adjacent (<=2.2).",
        max_ticks=40,
        build_positive_world=_x06_positive,
        counterfactuals=(
            CounterfactualCase("cf_unlit_lantern", "Unlit lantern -> snare still triggers & stuns bandit, no ignition or burning", _x06_cf_unlit, _x06_check_cf_unlit),
            CounterfactualCase("cf_disarmed_snare", "Disarmed snare -> bandit still lured, snare does not trigger or ignite", _x06_cf_disarmed, _x06_check_cf_disarmed),
        ),
        build_stress_world=_x06_stress,
        check_positive=_x06_check_pos,
        reference_rule=_X06_REF,
        partial_rule=_X06_PARTIAL,
        naive_buggy_rule=_X06_BUGGY,
    ),
    "X07_acoustic_stampede_pillar": ScenarioSpec(
        scenario_id="X07_acoustic_stampede_pillar",
        title="Cliffside War-Bell -> Distracts Vault Guard + Order-2 Canyon Herd Stampede",
        split="test",
        category="world_substrate_and_ecological_ripple",
        player_intent="Shoot the distant metal war_bell with bow_ready and clear LOS to emit a physical acoustic sound_wave (`acoustic`) that lures the guard >=3.0 away from vault_door and propagates across the canyon.",
        world_summary="Entities (opaque IDs): player (ally, bow_ready), war_bell (metal/static), vault_door (static), guard (hostile), plus autonomous canyon wildlife.",
        constraints="Require 'bow_ready' and LOS to war_bell; spawn physical `sound_wave` (`acoustic`); guard lure radius <= 8.5.",
        max_ticks=45,
        build_positive_world=_x07_positive,
        counterfactuals=(
            CounterfactualCase("cf_no_bow", "No bow_ready -> silent bell, guard stays, herd calm", _x07_cf_no_bow, _x07_check_cf_no_bow),
        ),
        build_stress_world=_x07_stress,
        check_positive=_x07_check_pos,
        reference_rule=_X07_REF,
        partial_rule=_X07_PARTIAL,
        naive_buggy_rule=_X07_BUGGY,
    ),
    "X08_twin_substrate_frozen_crypt": ScenarioSpec(
        scenario_id="X08_twin_substrate_frozen_crypt",
        title="Capstone: Twin-Substrate Frozen Crypt -> Double Order-2 Ecological Ripple",
        split="test",
        category="twin_substrate_living_world_capstone",
        player_intent="Use frost_ready to freeze the shared river zone (`impassable_water` -> `walkable_ice`, low friction) so the charging brute slides into the cracked pillar and takes rubble damage, AND use fire_ready to ignite the nearby brazier illuminating the shared crypt zone (`dark_zone` -> `lit_zone`) so both independent ecosystems react.",
        world_summary="Shared Zones: river (wet/impassable_water), crypt (dark_zone). Entities (opaque IDs): player (ally, frost_ready, fire_ready), brazier (static/flammable), brute (charging), pillar (static/cracked), plus two independent autonomous ecosystems.",
        constraints="Check frost_ready and fire_ready independently so disabling one still preserves the other terrain substrate update and ecological ripple.",
        max_ticks=65,
        build_positive_world=_x08_positive,
        counterfactuals=(
            CounterfactualCase("cf_no_frost", "No frost_ready -> crypt still illuminates (stalker flees), river stays water", _x08_cf_no_frost, _x08_check_cf_no_frost),
            CounterfactualCase("cf_no_fire", "No fire_ready -> river still freezes (scavenger crosses), crypt stays dark", _x08_cf_no_fire, _x08_check_cf_no_fire),
        ),
        build_stress_world=_x08_stress,
        check_positive=_x08_check_pos,
        reference_rule=_X08_REF,
        partial_rule=_X08_PARTIAL,
        naive_buggy_rule=_X08_BUGGY,
    ),
}
