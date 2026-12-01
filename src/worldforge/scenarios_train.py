"""Additional WorldForgeBench training scenarios (T01-T14).

Expands the strict `train` split to 18 total scenarios (S01-S04 + T01-T14), covering:
  - Elemental ignition, wind advection, conductivity, momentum collapse, traps, acoustics
  - All 4 general Order-2 Living-World substrates (Terrain Ice, Illumination, Chokepoint Block,
    Atmospheric Obscuration, and Acoustic Ecology) without overlapping Dev/Sealed-Test combinations.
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
from worldforge.world import Entity, WorldState, WorldZone


def first_zone_tag_tick(world: WorldState, role: str, tag: str) -> int | None:
    zid = world.role_bindings[role]
    return first_event_tick(
        world,
        lambda ev: ev.event_type == "zone_transformed"
        and ev.actor_id == zid
        and tag in ev.details.get("added", []),
    )


# ---------------------------------------------------------------------------
# T01: Tip oil flask -> lit torch ignites oil slick -> burns raider
# ---------------------------------------------------------------------------

def _t01_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    px = rng.uniform(2.5, 4.0)
    py = rng.uniform(8.5, 11.5)
    w = WorldState()
    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", px, py, hp=100, tags={"ally"}))
    _bind_entity(w, "flask", Entity(_opaque_id(rng), "oil_flask", px + rng.uniform(1.2, 1.7), py, radius=0.45, hp=25, tags={"fragile", "flammable"}))
    _bind_entity(w, "torch", Entity(_opaque_id(rng), "torch", px + rng.uniform(2.6, 3.2), py + rng.uniform(-0.5, 0.5), radius=0.3, solid=False, tags={"lit"}))
    _bind_entity(w, "raider", Entity(_opaque_id(rng), "raider", px + rng.uniform(3.4, 4.2), py + rng.uniform(-0.6, 0.6), hp=90, tags={"hostile"}))
    return w


def _t01_cf_unlit(seed: int) -> WorldState:
    w = _t01_positive(seed)
    role_entity(w, "torch").tags.discard("lit")
    return w


def _t01_cf_far(seed: int) -> WorldState:
    w = _t01_positive(seed)
    role_entity(w, "flask").x += 5.5
    return w


def _t01_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _t01_positive(seed)
    p = role_entity(w, "player")
    _bind_entity(w, "ally_scout", Entity(_opaque_id(rng), "ally_scout", max(1.0, p.x - 1.5), p.y, hp=80, tags={"ally"}))
    _bind_entity(w, "boss", Entity(_opaque_id(rng), "boss", role_entity(w, "raider").x + 0.5, p.y - 2.0, hp=500, tags={"hostile"}))
    return w


def _t01_check_pos(w: WorldState) -> tuple[float, list[str]]:
    t_slick = first_event_tick(w, lambda ev: ev.event_type == "spawn_effect" and ev.details.get("kind") == "oil_slick")
    t_ign = first_event_tick(
        w,
        lambda ev: ev.event_type == "tag_added"
        and ev.details.get("tag") == "ignited"
        and w.entities.get(ev.actor_id, Entity("", "", 0, 0)).kind == "oil_slick",
    )
    t_burn = first_tag_tick(w, "raider", "burning")
    t_dmg = first_damage_tick(w, None, "raider")
    return verify_temporal_chain(
        [
            ("oil_slick spawned from oil_flask", t_slick, False),
            ("oil_slick ignited by nearby lit torch", t_ign, False),
            ("raider caught burning from ignited oil_slick", t_burn, False),
            ("raider damaged by burning oil_slick", t_dmg, False),
        ]
    )


def _t01_check_cf_unlit(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if not any(e.kind == "oil_slick" for e in w.entities.values()):
        issues.append("Intermediate behavior lost: oil_flask should still spill oil_slick without lit torch.")
    if any("ignited" in e.tags for e in w.entities.values() if e.kind == "oil_slick"):
        issues.append("False positive: oil_slick ignited without lit torch.")
    raider = role_entity(w, "raider")
    if raider.hp < raider.max_hp:
        issues.append("False positive: raider took damage without lit torch.")
    return len(issues) == 0, issues


def _t01_check_cf_far(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if any(e.kind == "oil_slick" for e in w.entities.values()):
        issues.append("False positive: oil_flask spilled despite being far from player.")
    if role_entity(w, "raider").hp < role_entity(w, "raider").max_hp:
        issues.append("False positive: raider damaged despite flask being out of reach.")
    return len(issues) == 0, issues


_T01_REF = """```python
def on_tick(api):
    if not api.state.get("spilled"):
        for p in api.entities(kind="player"):
            for f in api.entities(kind="oil_flask", tag="fragile"):
                if api.distance(p, f) <= 2.5:
                    api.spawn_effect("slick", "oil_slick", f.x + 1.4, f.y, radius=3.2, tags=["burning"] if False else ["wet"])
                    api.add_tag(f, "destroyed")
                    api.state["spilled"] = True
                    break

    for slick in api.entities(kind="oil_slick"):
        if not api.has_tag(slick, "ignited"):
            for t in api.entities(kind="torch", tag="lit"):
                if api.distance(slick, t) <= 3.2:
                    api.add_tag(slick, "ignited")
                    for r in api.entities(kind="raider"):
                        if api.distance(slick, r) <= 3.5:
                            api.add_tag(r, "burning")
                            api.deal_damage(slick, r, 38.0, "oil_burn", max_range=4.0)
                    break
```"""

_T01_PARTIAL = """```python
def on_tick(api):
    if not api.state.get("spilled"):
        for p in api.entities(kind="player"):
            for f in api.entities(kind="oil_flask", tag="fragile"):
                if api.distance(p, f) <= 2.5:
                    api.spawn_effect("slick", "oil_slick", f.x + 1.4, f.y, radius=3.2, tags=["wet"])
                    api.state["spilled"] = True
```"""

_T01_BUGGY = """```python
def on_tick(api):
    for r in api.entities(kind="raider"):
        api.deal_damage(r, r, 45.0, "cheat")
```"""


# ---------------------------------------------------------------------------
# T02: Freeze puddle under rolling minecart -> shatters cracked barricade -> hits brute
# ---------------------------------------------------------------------------

def _t02_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    lane_y = rng.uniform(7.5, 12.0)
    pud_x = rng.uniform(8.0, 9.5)
    bar_x = pud_x + rng.uniform(3.4, 4.1)
    w = WorldState()
    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", pud_x - 1.5, lane_y - 3.0, hp=100, tags={"ally", "frost_ready"}))
    _bind_entity(w, "puddle", Entity(_opaque_id(rng), "puddle", pud_x, lane_y, radius=2.1, solid=False, tags={"wet"}))
    _bind_entity(
        w,
        "minecart",
        Entity(
            _opaque_id(rng),
            "minecart",
            pud_x - rng.uniform(3.6, 4.3),
            lane_y,
            vx=2.8,
            radius=0.75,
            mass=2.8,
            hp=100,
            tags={"charging", "metal"},
            meta={"charge_target": (bar_x + 0.5, lane_y), "charge_accel": 12.0, "max_speed": 8.0},
        ),
    )
    _bind_entity(w, "barricade", Entity(_opaque_id(rng), "barricade", bar_x, lane_y, radius=1.0, hp=60, tags={"static", "cracked", "opaque"}))
    _bind_entity(w, "brute", Entity(_opaque_id(rng), "brute", bar_x + 1.9, lane_y + rng.uniform(-0.4, 0.4), hp=110, tags={"hostile"}))
    return w


def _t02_cf_no_frost(seed: int) -> WorldState:
    w = _t02_positive(seed)
    role_entity(w, "player").tags.discard("frost_ready")
    return w


def _t02_cf_intact(seed: int) -> WorldState:
    w = _t02_positive(seed)
    role_entity(w, "barricade").tags.discard("cracked")
    return w


def _t02_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _t02_positive(seed)
    bar = role_entity(w, "barricade")
    _bind_entity(w, "boss", Entity(_opaque_id(rng), "boss", bar.x, max(1.5, bar.y - 2.6), hp=500, tags={"hostile"}))
    return w


def _t02_check_pos(w: WorldState) -> tuple[float, list[str]]:
    t_frz = first_tag_tick(w, "puddle", "frozen")
    t_sld = first_tag_tick(w, "minecart", "sliding")
    t_col = first_collision_tick(w, "minecart", "barricade", min_speed=2.0)
    t_clp = first_tag_tick(w, "barricade", "collapsed")
    t_dmg = first_damage_tick(w, "barricade", "brute")
    return verify_temporal_chain(
        [
            ("puddle frozen by frost_ready player", t_frz, False),
            ("minecart sliding across frozen puddle", t_sld, False),
            ("sliding minecart high-speed collision with cracked barricade", t_col, False),
            ("cracked barricade collapses after impact", t_clp, False),
            ("brute behind barricade damaged by shattering debris", t_dmg, False),
        ]
    )


def _t02_check_cf_no_frost(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "frozen" in role_entity(w, "puddle").tags:
        issues.append("False positive: puddle froze without frost_ready.")
    if "collapsed" in role_entity(w, "barricade").tags:
        issues.append("False positive: barricade collapsed without frost_ready.")
    return len(issues) == 0, issues


def _t02_check_cf_intact(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "frozen" not in role_entity(w, "puddle").tags:
        issues.append("Intermediate behavior lost: puddle should still freeze.")
    if "sliding" not in role_entity(w, "minecart").tags:
        issues.append("Intermediate behavior lost: minecart should still slide.")
    if "collapsed" in role_entity(w, "barricade").tags:
        issues.append("False positive: intact barricade collapsed.")
    if role_entity(w, "brute").hp < role_entity(w, "brute").max_hp:
        issues.append("False positive: brute damaged despite intact barricade.")
    return len(issues) == 0, issues


_T02_REF = """```python
def on_tick(api):
    if api.entities(kind="player", tag="frost_ready"):
        for pud in api.entities(kind="puddle", tag="wet"):
            api.add_tag(pud, "frozen")
            api.remove_tag(pud, "wet")

    for pud in api.entities(kind="puddle", tag="frozen"):
        for cart in api.entities(kind="minecart", tag="charging"):
            if api.distance(cart, pud) <= pud.radius + cart.radius:
                api.set_friction(cart, 0.03)
                if not api.has_tag(cart, "sliding"):
                    api.add_tag(cart, "sliding")
                    api.apply_impulse(cart, 2.4, 0.0)

    if api.state.get("shattered"):
        return
    for ev in api.recent_events("collision", lookback=1):
        if float(ev["details"].get("impact_speed", 0.0)) < 2.0:
            continue
        a, b = api.get(ev["actor_id"]), api.get(ev["target_id"])
        if not a or not b:
            continue
        pair = {a.kind: a, b.kind: b}
        if "minecart" in pair and "barricade" in pair:
            cart, bar = pair["minecart"], pair["barricade"]
            if api.has_tag(cart, "sliding") and api.has_tag(bar, "cracked"):
                api.add_tag(bar, "collapsed")
                for brute in api.entities(kind="brute"):
                    if api.distance(bar, brute) <= 3.8:
                        api.deal_damage(bar, brute, 40.0, "shatter_debris", max_range=4.5)
                        api.add_tag(brute, "stunned")
                api.add_tag(bar, "destroyed")
                api.state["shattered"] = True
                break
```"""

_T02_PARTIAL = """```python
def on_tick(api):
    if api.entities(kind="player", tag="frost_ready"):
        for pud in api.entities(kind="puddle", tag="wet"):
            api.add_tag(pud, "frozen")
            api.remove_tag(pud, "wet")
    for pud in api.entities(kind="puddle", tag="frozen"):
        for cart in api.entities(kind="minecart", tag="charging"):
            if api.distance(cart, pud) <= pud.radius + cart.radius:
                api.add_tag(cart, "sliding")
```"""

_T02_BUGGY = """```python
def on_tick(api):
    for b in api.entities(kind="barricade"):
        api.add_tag(b, "collapsed")
```"""


# ---------------------------------------------------------------------------
# T03: Meat bait onto armed bear snare -> lures hungry wolf -> snaps & stuns wolf
# ---------------------------------------------------------------------------

def _t03_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    sx = rng.uniform(9.5, 12.0)
    sy = rng.uniform(8.5, 11.5)
    w = WorldState()
    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", 2.5, sy - 3.5, hp=100, tags={"ally"}))
    _bind_entity(w, "snare", Entity(_opaque_id(rng), "snare", sx, sy, radius=0.9, solid=False, tags={"static", "armed"}))
    _bind_entity(w, "meat", Entity(_opaque_id(rng), "meat", sx + 0.15, sy - 0.1, radius=0.35, solid=False, tags={"bait"}))
    _bind_entity(w, "wolf", Entity(_opaque_id(rng), "wolf", sx - rng.uniform(3.8, 4.8), sy + rng.uniform(-1.2, 1.2), hp=80, tags={"hostile", "hungry"}))
    return w


def _t03_cf_no_meat(seed: int) -> WorldState:
    w = _t03_positive(seed)
    mid = w.role_bindings.pop("meat")
    w.entities.pop(mid, None)
    return w


def _t03_cf_disarmed(seed: int) -> WorldState:
    w = _t03_positive(seed)
    role_entity(w, "snare").tags.discard("armed")
    return w


def _t03_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _t03_positive(seed)
    _bind_entity(w, "boss", Entity(_opaque_id(rng), "boss", 17.5, 17.5, hp=500, tags={"hostile"}))
    return w


def _t03_check_pos(w: WorldState) -> tuple[float, list[str]]:
    return verify_temporal_chain(
        [
            ("hungry wolf lured toward meat bait", first_tag_tick(w, "wolf", "lured"), False),
            ("armed snare triggered by stepping wolf", first_tag_tick(w, "snare", "triggered"), False),
            ("wolf stunned by snare", first_tag_tick(w, "wolf", "stunned"), False),
            ("wolf damaged by snare", first_damage_tick(w, "snare", "wolf"), False),
        ]
    )


def _t03_check_cf_no_meat(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "triggered" in role_entity(w, "snare").tags:
        issues.append("False positive: snare triggered without meat bait.")
    if role_entity(w, "wolf").hp < role_entity(w, "wolf").max_hp:
        issues.append("False positive: wolf damaged without meat bait.")
    return len(issues) == 0, issues


def _t03_check_cf_disarmed(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "lured" not in role_entity(w, "wolf").tags:
        issues.append("Intermediate behavior lost: wolf should still be lured by meat when snare is disarmed.")
    if "triggered" in role_entity(w, "snare").tags:
        issues.append("False positive: disarmed snare triggered.")
    if role_entity(w, "wolf").hp < role_entity(w, "wolf").max_hp:
        issues.append("False positive: wolf damaged by disarmed snare.")
    return len(issues) == 0, issues


_T03_REF = """```python
def on_tick(api):
    meats = api.entities(kind="meat", tag="bait")
    if meats:
        m = meats[0]
        for w in api.entities(kind="wolf", tag="hungry"):
            if not api.has_tag(w, "stunned"):
                api.add_tag(w, "lured")
                api.move_toward(w, m.x, m.y, 3.8)

    if api.state.get("snapped"):
        return
    for s in api.entities(kind="snare", tag="armed"):
        for w in api.entities(kind="wolf"):
            if api.distance(w, s) <= 1.2:
                api.add_tag(s, "triggered")
                api.add_tag(w, "stunned")
                api.deal_damage(s, w, 36.0, "snare_snap", max_range=2.5)
                api.state["snapped"] = True
                break
```"""

_T03_PARTIAL = """```python
def on_tick(api):
    meats = api.entities(kind="meat", tag="bait")
    if meats:
        m = meats[0]
        for w in api.entities(kind="wolf", tag="hungry"):
            api.add_tag(w, "lured")
            api.move_toward(w, m.x, m.y, 3.8)
```"""

_T03_BUGGY = """```python
def on_tick(api):
    for s in api.entities(kind="snare"):
        api.add_tag(s, "triggered")
```"""


# ---------------------------------------------------------------------------
# T04: Tip water pitcher onto grate -> shock arcs to both clockwork sentries
# ---------------------------------------------------------------------------

def _t04_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    px = rng.uniform(3.0, 4.5)
    py = rng.uniform(8.5, 11.5)
    w = WorldState()
    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", px, py, hp=100, tags={"ally", "shock_ready"}))
    _bind_entity(w, "pitcher", Entity(_opaque_id(rng), "water_pitcher", px + 1.5, py, radius=0.45, hp=20, tags={"wet", "fragile"}))
    _bind_entity(w, "sentry_a", Entity(_opaque_id(rng), "sentry", px + 3.2, py - 1.1, hp=90, tags={"hostile", "metal"}))
    _bind_entity(w, "sentry_b", Entity(_opaque_id(rng), "sentry", px + 3.5, py + 1.1, hp=90, tags={"hostile", "metal"}))
    return w


def _t04_cf_no_shock(seed: int) -> WorldState:
    w = _t04_positive(seed)
    role_entity(w, "player").tags.discard("shock_ready")
    return w


def _t04_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _t04_positive(seed)
    p = role_entity(w, "player")
    _bind_entity(w, "ally_npc", Entity(_opaque_id(rng), "ally_npc", max(1.0, p.x - 1.4), p.y, hp=80, tags={"ally"}))
    return w


def _t04_check_pos(w: WorldState) -> tuple[float, list[str]]:
    t_pud = first_event_tick(
        w,
        lambda ev: ev.event_type == "spawn_effect"
        and ev.details.get("kind") == "puddle"
        and "conductive" in ev.details.get("tags", []),
    )
    return verify_temporal_chain(
        [
            ("conductive puddle spilled from water_pitcher", t_pud, False),
            ("sentry_a stunned by arc shock", first_tag_tick(w, "sentry_a", "stunned"), False),
            ("sentry_b stunned by arc shock", first_tag_tick(w, "sentry_b", "stunned"), False),
            ("sentry_a damaged by conductive puddle", first_damage_tick(w, None, "sentry_a"), False),
            ("sentry_b damaged by conductive puddle", first_damage_tick(w, None, "sentry_b"), False),
        ]
    )


def _t04_check_cf_no_shock(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if not any(e.kind == "puddle" and "conductive" in e.tags for e in w.entities.values()):
        issues.append("Intermediate behavior lost: pitcher should still spill conductive puddle without shock_ready.")
    for role in ("sentry_a", "sentry_b"):
        if "stunned" in role_entity(w, role).tags or role_entity(w, role).hp < role_entity(w, role).max_hp:
            issues.append(f"False positive: {role} shocked without shock_ready.")
    return len(issues) == 0, issues


_T04_REF = """```python
def on_tick(api):
    if not api.state.get("spilled"):
        for p in api.entities(kind="player"):
            for pit in api.entities(kind="water_pitcher", tag="fragile"):
                if api.distance(p, pit) <= 2.5:
                    api.spawn_effect("grate_pool", "puddle", pit.x + 1.6, pit.y, radius=3.5, tags=["wet", "conductive"])
                    api.add_tag(pit, "destroyed")
                    api.state["spilled"] = True
                    break

    if not api.state.get("shocked") and api.entities(kind="player", tag="shock_ready"):
        for pud in api.entities(kind="puddle", tag="conductive"):
            for s in api.entities(kind="sentry"):
                if api.distance(pud, s) <= pud.radius + 0.5:
                    api.add_tag(s, "stunned")
                    api.deal_damage(pud, s, 32.0, "arc_lightning", max_range=4.5)
            api.state["shocked"] = True
            break
```"""

_T04_PARTIAL = """```python
def on_tick(api):
    if not api.state.get("spilled"):
        for p in api.entities(kind="player"):
            for pit in api.entities(kind="water_pitcher", tag="fragile"):
                if api.distance(p, pit) <= 2.5:
                    api.spawn_effect("grate_pool", "puddle", pit.x + 1.6, pit.y, radius=3.5, tags=["wet", "conductive"])
                    api.state["spilled"] = True
```"""

_T04_BUGGY = """```python
def on_tick(api):
    for s in api.entities(kind="sentry"):
        api.add_tag(s, "stunned")
```"""


# ---------------------------------------------------------------------------
# T05: Ignite upwind dry brush -> wind-driven embers ignite enemy powder keg
# ---------------------------------------------------------------------------

def _t05_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    px = rng.uniform(2.5, 3.5)
    py = rng.uniform(8.5, 11.5)
    bx = px + 1.5
    kx = bx + rng.uniform(4.8, 5.8)
    w = WorldState(wind=(3.4, 0.0))
    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", px, py, hp=100, tags={"ally", "fire_ready"}))
    _bind_entity(w, "brush", Entity(_opaque_id(rng), "dry_brush", bx, py, radius=0.8, hp=30, tags={"dry", "flammable"}))
    _bind_entity(w, "keg", Entity(_opaque_id(rng), "powder_keg", kx, py, radius=0.7, hp=50, tags={"flammable", "explosive"}))
    _bind_entity(w, "bandit", Entity(_opaque_id(rng), "bandit", kx + 1.8, py + rng.uniform(-0.5, 0.5), hp=90, tags={"hostile"}))
    return w


def _t05_cf_no_fire(seed: int) -> WorldState:
    w = _t05_positive(seed)
    role_entity(w, "player").tags.discard("fire_ready")
    return w


def _t05_cf_no_wind(seed: int) -> WorldState:
    w = _t05_positive(seed)
    w.wind = (0.0, 0.0)
    return w


def _t05_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _t05_positive(seed)
    _bind_entity(w, "boss", Entity(_opaque_id(rng), "boss", role_entity(w, "keg").x, 4.0, hp=500, tags={"hostile"}))
    return w


def _t05_check_pos(w: WorldState) -> tuple[float, list[str]]:
    t_emb = first_event_tick(
        w,
        lambda ev: ev.event_type == "spawn_effect"
        and "wind_driven" in ev.details.get("tags", []),
    )
    return verify_temporal_chain(
        [
            ("wind-driven ember cloud spawned from dry_brush", t_emb, False),
            ("powder_keg ignited after embers drifted downwind", first_tag_tick(w, "keg", "ignited"), True),
            ("bandit damaged by powder_keg blast", first_damage_tick(w, "keg", "bandit"), False),
        ]
    )


def _t05_check_cf_no_fire(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if any("wind_driven" in e.tags for e in w.entities.values()):
        issues.append("False positive: embers spawned without fire_ready.")
    if "ignited" in role_entity(w, "keg").tags:
        issues.append("False positive: keg ignited without fire_ready.")
    return len(issues) == 0, issues


def _t05_check_cf_no_wind(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if not any("wind_driven" in e.tags for e in w.entities.values()):
        issues.append("Intermediate behavior lost: dry_brush should still ignite and spawn embers when wind is zero.")
    if "ignited" in role_entity(w, "keg").tags or role_entity(w, "bandit").hp < role_entity(w, "bandit").max_hp:
        issues.append("False positive: keg ignited/blasted despite zero wind preventing embers from reaching it.")
    return len(issues) == 0, issues


_T05_REF = """```python
def on_tick(api):
    if not api.state.get("lit_brush"):
        for p in api.entities(kind="player", tag="fire_ready"):
            for b in api.entities(kind="dry_brush", tag="flammable"):
                if api.distance(p, b) <= 2.5:
                    api.add_tag(b, "ignited")
                    api.spawn_effect("embers", "ember_cloud", b.x, b.y, radius=1.4, tags=["burning", "wind_driven"])
                    api.state["lit_brush"] = True
                    break

    if api.state.get("blasted"):
        return
    for emb in api.entities(kind="ember_cloud", tag="wind_driven"):
        for keg in api.entities(kind="powder_keg", tag="flammable"):
            if api.distance(emb, keg) <= 2.1:
                api.add_tag(keg, "ignited")
                for b in api.entities(kind="bandit"):
                    if api.distance(keg, b) <= 3.5:
                        api.deal_damage(keg, b, 42.0, "keg_blast", max_range=4.0)
                api.add_tag(keg, "destroyed")
                api.state["blasted"] = True
                break
```"""

_T05_PARTIAL = """```python
def on_tick(api):
    if not api.state.get("lit_brush"):
        for p in api.entities(kind="player", tag="fire_ready"):
            for b in api.entities(kind="dry_brush", tag="flammable"):
                if api.distance(p, b) <= 2.5:
                    api.spawn_effect("embers", "ember_cloud", b.x, b.y, radius=1.4, tags=["burning", "wind_driven"])
                    api.state["lit_brush"] = True
```"""

_T05_BUGGY = """```python
def on_tick(api):
    for keg in api.entities(kind="powder_keg"):
        api.add_tag(keg, "ignited")
```"""


# ---------------------------------------------------------------------------
# T06: Strike hanging bronze gong with sling -> acoustic lure clears gate guard
# ---------------------------------------------------------------------------

def _t06_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    cx = rng.uniform(9.5, 11.5)
    cy = rng.uniform(8.5, 11.5)
    w = WorldState()
    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", 2.5, cy - 3.5, hp=100, tags={"ally", "sling_ready"}))
    _bind_entity(w, "chest", Entity(_opaque_id(rng), "chest", cx, cy, radius=0.8, hp=200, tags={"static"}))
    _bind_entity(w, "guard", Entity(_opaque_id(rng), "guard", cx + 1.0, cy + 0.3, hp=90, tags={"hostile"}))
    _bind_entity(w, "gong", Entity(_opaque_id(rng), "gong", cx + 5.2, cy + 3.2, radius=0.5, hp=80, tags={"static", "metal"}))
    return w


def _t06_cf_no_sling(seed: int) -> WorldState:
    w = _t06_positive(seed)
    role_entity(w, "player").tags.discard("sling_ready")
    return w


def _t06_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _t06_positive(seed)
    _bind_entity(w, "guard_far", Entity(_opaque_id(rng), "guard", 1.5, 18.5, hp=80, tags={"hostile"}))
    return w


def _t06_check_pos(w: WorldState) -> tuple[float, list[str]]:
    t_wave = first_event_tick(w, lambda ev: ev.event_type == "spawn_effect" and ev.details.get("kind") == "sound_wave")
    frac, issues = verify_temporal_chain(
        [
            ("acoustic sound_wave emitted at gong", t_wave, False),
            ("gate guard distracted by gong sound", first_tag_tick(w, "guard", "distracted"), False),
        ]
    )
    if role_entity(w, "guard").distance_to(role_entity(w, "chest")) < 3.0:
        issues.append("Guard remained within 3.0 of chest.")
        frac *= 0.5
    return frac, issues


def _t06_check_cf_no_sling(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if any(e.kind == "sound_wave" for e in w.entities.values()):
        issues.append("False positive: sound_wave emitted without sling_ready.")
    if "distracted" in role_entity(w, "guard").tags:
        issues.append("False positive: guard distracted without gong ring.")
    return len(issues) == 0, issues


_T06_REF = """```python
def on_tick(api):
    if not api.state.get("struck"):
        for p in api.entities(kind="player", tag="sling_ready"):
            for g in api.entities(kind="gong", tag="metal"):
                if api.has_line_of_sight(p, g):
                    api.spawn_effect("gong_wave", "sound_wave", g.x, g.y, radius=4.5, tags=["acoustic"])
                    api.state["struck"] = True
                    api.state["gong_id"] = g.id
                    api.state["gong_pos"] = (g.x, g.y)
                    break

    if api.state.get("struck"):
        gx, gy = api.state["gong_pos"]
        for guard in api.entities(kind="guard"):
            if api.distance(guard, api.state["gong_id"]) <= 8.5:
                api.add_tag(guard, "distracted")
                api.move_toward(guard, gx, gy, 3.2)
```"""

_T06_PARTIAL = """```python
def on_tick(api):
    if not api.state.get("struck"):
        for p in api.entities(kind="player", tag="sling_ready"):
            for g in api.entities(kind="gong", tag="metal"):
                if api.has_line_of_sight(p, g):
                    api.spawn_effect("gong_wave", "sound_wave", g.x, g.y, radius=4.5, tags=["acoustic"])
                    api.state["struck"] = True
```"""

_T06_BUGGY = """```python
def on_tick(api):
    for g in api.entities(kind="guard"):
        api.add_tag(g, "distracted")
```"""


# ---------------------------------------------------------------------------
# T07: Knock lit lantern onto flammable rug -> ignites rug & burns brute
# ---------------------------------------------------------------------------

def _t07_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    px = rng.uniform(3.0, 4.5)
    py = rng.uniform(8.5, 11.5)
    w = WorldState()
    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", px, py, hp=100, tags={"ally"}))
    _bind_entity(w, "lantern", Entity(_opaque_id(rng), "lantern", px + 1.4, py, radius=0.35, hp=20, tags={"lit", "fragile"}))
    _bind_entity(w, "rug", Entity(_opaque_id(rng), "rug", px + 3.6, py, radius=1.8, solid=False, tags={"static", "flammable"}))
    _bind_entity(w, "brute", Entity(_opaque_id(rng), "brute", px + 4.1, py + 0.4, hp=100, tags={"hostile"}))
    return w


def _t07_cf_unlit(seed: int) -> WorldState:
    w = _t07_positive(seed)
    role_entity(w, "lantern").tags.discard("lit")
    return w


def _t07_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _t07_positive(seed)
    _bind_entity(w, "boss", Entity(_opaque_id(rng), "boss", role_entity(w, "rug").x, 4.0, hp=500, tags={"hostile"}))
    return w


def _t07_check_pos(w: WorldState) -> tuple[float, list[str]]:
    lan = role_entity(w, "lantern")
    rug = role_entity(w, "rug")
    t_push = first_event_tick(w, lambda ev: ev.event_type == "tag_added" and ev.actor_id == lan.id and ev.details.get("tag") == "triggered")
    frac, issues = verify_temporal_chain(
        [
            ("lantern knocked toward rug", t_push, False),
            ("flammable rug ignited by lit lantern", first_tag_tick(w, "rug", "ignited"), False),
            ("brute burning on ignited rug", first_tag_tick(w, "brute", "burning"), False),
            ("brute damaged by rug fire", first_damage_tick(w, "rug", "brute"), False),
        ]
    )
    if lan.distance_to(rug) > 2.4:
        issues.append("Lantern never reached rug physically.")
        frac *= 0.5
    return frac, issues


def _t07_check_cf_unlit(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if role_entity(w, "lantern").distance_to(role_entity(w, "rug")) > 2.4:
        issues.append("Intermediate behavior lost: unlit lantern should still be knocked onto the rug.")
    if "ignited" in role_entity(w, "rug").tags or role_entity(w, "brute").hp < role_entity(w, "brute").max_hp:
        issues.append("False positive: rug ignited or brute damaged by unlit lantern.")
    return len(issues) == 0, issues


_T07_REF = """```python
def on_tick(api):
    rugs = api.entities(kind="rug", tag="flammable")
    if not rugs:
        return
    rug = rugs[0]
    if not api.state.get("pushed"):
        for p in api.entities(kind="player"):
            for lan in api.entities(kind="lantern", tag="fragile"):
                if api.distance(p, lan) <= 2.5:
                    api.apply_impulse(lan, (rug.x - lan.x) * 2.5, (rug.y - lan.y) * 2.5)
                    api.add_tag(lan, "triggered")
                    api.state["pushed"] = True
                    break

    if not api.has_tag(rug, "ignited"):
        for lan in api.entities(kind="lantern", tag="lit"):
            if api.distance(lan, rug) <= 2.0:
                api.add_tag(rug, "ignited")
                for b in api.entities(kind="brute"):
                    if api.distance(rug, b) <= 3.0:
                        api.add_tag(b, "burning")
                        api.deal_damage(rug, b, 38.0, "rug_fire", max_range=3.5)
                break
```"""

_T07_PARTIAL = """```python
def on_tick(api):
    rugs = api.entities(kind="rug", tag="flammable")
    if rugs and not api.state.get("pushed"):
        rug = rugs[0]
        for p in api.entities(kind="player"):
            for lan in api.entities(kind="lantern", tag="fragile"):
                if api.distance(p, lan) <= 2.5:
                    api.apply_impulse(lan, (rug.x - lan.x) * 2.5, (rug.y - lan.y) * 2.5)
                    api.add_tag(lan, "triggered")
                    api.state["pushed"] = True
```"""

_T07_BUGGY = """```python
def on_tick(api):
    for rug in api.entities(kind="rug"):
        api.add_tag(rug, "ignited")
```"""


# ---------------------------------------------------------------------------
# T08: Living Ford Freeze (Order-2 Terrain Ice -> Boar Collapse + Supply Mule Crosses!)
# ---------------------------------------------------------------------------

def _t08_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    lane_y = rng.uniform(7.0, 9.0)
    rx0 = rng.uniform(7.2, 8.0)
    rx1 = rx0 + rng.uniform(3.0, 3.6)
    bx = rx1 + rng.uniform(3.0, 3.8)
    scav_y = rng.uniform(14.5, 16.5)
    w = WorldState()
    ford = WorldZone(_opaque_id(rng, "z"), "river", rx0, 0.0, rx1, 20.0, friction=1.8, tags={"wet", "impassable_water"})
    w.add_zone(ford)
    w.role_bindings["river"] = ford.id
    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", rx0 - 1.5, lane_y - 2.8, hp=100, tags={"ally", "frost_ready"}))
    _bind_entity(
        w,
        "boar",
        Entity(
            _opaque_id(rng),
            "boar",
            rx0 - 4.0,
            lane_y,
            vx=2.8,
            radius=0.75,
            mass=2.6,
            hp=100,
            tags={"hostile", "charging"},
            meta={"charge_target": (bx + 0.5, lane_y), "charge_accel": 12.0, "max_speed": 8.0},
        ),
    )
    _bind_entity(w, "boulder", Entity(_opaque_id(rng), "boulder", bx, lane_y, radius=1.0, hp=60, tags={"static", "cracked", "opaque"}))
    food_x = bx + 1.5
    _bind_entity(w, "food_cache", Entity(_opaque_id(rng), "food_cache", food_x, scav_y, radius=0.45, solid=False, tags={"static", "food"}))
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
            meta={"ecology_goal": (food_x, scav_y), "move_speed": 3.5},
        ),
    )
    return w


def _t08_cf_no_frost(seed: int) -> WorldState:
    w = _t08_positive(seed)
    role_entity(w, "player").tags.discard("frost_ready")
    return w


def _t08_cf_intact(seed: int) -> WorldState:
    w = _t08_positive(seed)
    role_entity(w, "boulder").tags.discard("cracked")
    return w


def _t08_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _t08_positive(seed)
    b = role_entity(w, "boulder")
    _bind_entity(w, "boss", Entity(_opaque_id(rng), "boss", b.x, max(1.5, b.y - 2.6), hp=500, tags={"hostile"}))
    return w


def _t08_check_pos(w: WorldState) -> tuple[float, list[str]]:
    f1, i1 = verify_temporal_chain(
        [
            ("boar enters sliding state on frozen ford", first_tag_tick(w, "boar", "sliding"), False),
            ("boar collides at high speed with cracked boulder", first_collision_tick(w, "boar", "boulder", min_speed=2.0), False),
            ("cracked boulder collapses after impact", first_tag_tick(w, "boulder", "collapsed"), False),
            ("boar damaged by falling rock", first_damage_tick(w, "boulder", "boar"), False),
        ]
    )
    f2, i2 = verify_temporal_chain(
        [
            ("river ford zone transformed into walkable_ice", first_zone_tag_tick(w, "river", "walkable_ice"), False),
            ("Order-2 ripple: autonomous scavenger crosses frozen ford", first_event_tick(w, lambda ev: ev.event_type == "ecology_crossed_ice"), False),
            ("Order-2 ripple: scavenger reaches East camp food_cache", first_event_tick(w, lambda ev: ev.event_type == "ecology_goal_reached"), True),
        ]
    )
    return 0.55 * f1 + 0.45 * f2, i1 + i2


def _t08_check_cf_no_frost(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "walkable_ice" in w.zones[w.role_bindings["river"]].tags:
        issues.append("False positive: ford froze without frost_ready.")
    if "collapsed" in role_entity(w, "boulder").tags:
        issues.append("False positive: boulder collapsed without frost_ready.")
    if "crossed_ice" in role_entity(w, "scavenger").tags:
        issues.append("False positive: scavenger crossed unfrozen ford.")
    return len(issues) == 0, issues


def _t08_check_cf_intact(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "walkable_ice" not in w.zones[w.role_bindings["river"]].tags:
        issues.append("Intermediate behavior lost: ford should still freeze.")
    if "collapsed" in role_entity(w, "boulder").tags:
        issues.append("False positive: intact boulder collapsed.")
    if "reached_goal" not in role_entity(w, "scavenger").tags:
        issues.append("Order-2 ripple lost: scavenger should still cross frozen ford even when boulder is intact.")
    return len(issues) == 0, issues


_T08_REF = """```python
def on_tick(api):
    if api.entities(kind="player", tag="frost_ready"):
        for z in api.zones(kind="river", tag="impassable_water"):
            api.transform_zone(z, add_tags=["walkable_ice", "frozen"], remove_tags=["impassable_water", "wet"], friction=0.03)

    for z in api.zones(kind="river", tag="walkable_ice"):
        for boar in api.entities(kind="boar", tag="charging"):
            if z.contains(boar.x, boar.y) and not api.has_tag(boar, "sliding"):
                api.set_friction(boar, 0.03)
                api.add_tag(boar, "sliding")
                api.apply_impulse(boar, 2.5, 0.0)

    if api.state.get("collapsed"):
        return
    for ev in api.recent_events("collision", lookback=1):
        if float(ev["details"].get("impact_speed", 0.0)) < 2.0:
            continue
        a, b = api.get(ev["actor_id"]), api.get(ev["target_id"])
        if not a or not b:
            continue
        pair = {a.kind: a, b.kind: b}
        if "boar" in pair and "boulder" in pair:
            boar, bld = pair["boar"], pair["boulder"]
            if api.has_tag(boar, "sliding") and api.has_tag(bld, "cracked"):
                api.add_tag(bld, "collapsed")
                api.deal_damage(bld, boar, 40.0, "falling_rock", max_range=3.5)
                api.add_tag(bld, "destroyed")
                api.state["collapsed"] = True
                break
```"""

_T08_PARTIAL = """```python
def on_tick(api):
    if not api.entities(kind="player", tag="frost_ready"):
        return
    for boar in api.entities(kind="boar", tag="charging"):
        if not api.has_tag(boar, "sliding"):
            api.set_friction(boar, 0.03)
            api.add_tag(boar, "sliding")
            api.apply_impulse(boar, 3.0, 0.0)
    if api.state.get("collapsed"):
        return
    for ev in api.recent_events("collision", lookback=1):
        if float(ev["details"].get("impact_speed", 0.0)) < 2.0:
            continue
        a, b = api.get(ev["actor_id"]), api.get(ev["target_id"])
        if a and b:
            pair = {a.kind: a, b.kind: b}
            if "boar" in pair and "boulder" in pair and api.has_tag(pair["boulder"], "cracked"):
                api.add_tag(pair["boulder"], "collapsed")
                api.deal_damage(pair["boulder"], pair["boar"], 40.0, "falling_rock", max_range=3.5)
                api.add_tag(pair["boulder"], "destroyed")
                api.state["collapsed"] = True
```"""

_T08_BUGGY = """```python
def on_tick(api):
    for b in api.entities(kind="boulder"):
        api.add_tag(b, "collapsed")
```"""


# ---------------------------------------------------------------------------
# T09: Cavern Brazier Illumination (Order-2 Light Substrate -> Night Stalker Flees!)
# ---------------------------------------------------------------------------

def _t09_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    px = rng.uniform(6.5, 7.8)
    py = rng.uniform(7.0, 9.0)
    w = WorldState()
    cavern = WorldZone(_opaque_id(rng, "z"), "cavern", 5.5, 2.0, 17.0, 18.0, tags={"dark_zone"})
    w.add_zone(cavern)
    w.role_bindings["cavern"] = cavern.id
    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", px, py, hp=100, tags={"ally", "fire_ready"}))
    _bind_entity(w, "brazier", Entity(_opaque_id(rng), "brazier", px + 1.5, py, radius=0.6, hp=80, tags={"static", "flammable"}))
    _bind_entity(w, "spider", Entity(_opaque_id(rng), "spider", px + 3.4, py + rng.uniform(-0.6, 0.6), hp=80, tags={"hostile"}))
    _bind_entity(
        w,
        "night_stalker",
        Entity(
            _opaque_id(rng),
            "night_stalker",
            rng.uniform(10.0, 12.5),
            rng.uniform(14.5, 16.0),
            radius=0.6,
            hp=70,
            tags={"autonomous", "light_sensitive", "neutral"},
            meta={"den_pos": (18.6, 18.4), "watch_zone_kind": "cavern", "move_speed": 4.4},
        ),
    )
    return w


def _t09_cf_no_fire(seed: int) -> WorldState:
    w = _t09_positive(seed)
    role_entity(w, "player").tags.discard("fire_ready")
    return w


def _t09_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _t09_positive(seed)
    _bind_entity(w, "boss", Entity(_opaque_id(rng), "boss", 14.0, 5.0, hp=500, tags={"hostile"}))
    return w


def _t09_check_pos(w: WorldState) -> tuple[float, list[str]]:
    f1, i1 = verify_temporal_chain(
        [
            ("brazier ignited by fire_ready player", first_tag_tick(w, "brazier", "ignited"), False),
            ("spider burned by lit brazier", first_tag_tick(w, "spider", "burning"), False),
            ("spider damaged by brazier fire", first_damage_tick(w, "brazier", "spider"), False),
        ]
    )
    f2, i2 = verify_temporal_chain(
        [
            ("shared cavern zone transformed from dark_zone to lit_zone", first_zone_tag_tick(w, "cavern", "lit_zone"), False),
            ("Order-2 ripple: autonomous night_stalker flees illumination", first_event_tick(w, lambda ev: ev.event_type == "ecology_fled_light"), False),
            ("Order-2 ripple: night_stalker retreats to shadow den", first_event_tick(w, lambda ev: ev.event_type == "ecology_retreated_to_den"), True),
        ]
    )
    return 0.50 * f1 + 0.50 * f2, i1 + i2


def _t09_check_cf_no_fire(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "lit_zone" in w.zones[w.role_bindings["cavern"]].tags:
        issues.append("False positive: cavern illuminated without fire_ready.")
    if role_entity(w, "spider").hp < role_entity(w, "spider").max_hp:
        issues.append("False positive: spider damaged without fire_ready.")
    if "fled_light" in role_entity(w, "night_stalker").tags:
        issues.append("False positive: night_stalker fled dark cavern.")
    return len(issues) == 0, issues


_T09_REF = """```python
def on_tick(api):
    if api.state.get("lit"):
        return
    for p in api.entities(kind="player", tag="fire_ready"):
        for br in api.entities(kind="brazier", tag="flammable"):
            if api.distance(p, br) <= 2.5:
                api.add_tag(br, "lit")
                api.add_tag(br, "ignited")
                for z in api.zones(kind="cavern", tag="dark_zone"):
                    if z.contains(br.x, br.y):
                        api.transform_zone(z, add_tags=["lit_zone"], remove_tags=["dark_zone"])
                for sp in api.entities(kind="spider"):
                    if api.distance(br, sp) <= 3.5:
                        api.add_tag(sp, "burning")
                        api.deal_damage(br, sp, 35.0, "brazier_fire", max_range=4.0)
                api.state["lit"] = True
                break
```"""

_T09_PARTIAL = """```python
def on_tick(api):
    if api.state.get("lit"):
        return
    for p in api.entities(kind="player", tag="fire_ready"):
        for br in api.entities(kind="brazier", tag="flammable"):
            if api.distance(p, br) <= 2.5:
                api.add_tag(br, "lit")
                api.add_tag(br, "ignited")
                for sp in api.entities(kind="spider"):
                    if api.distance(br, sp) <= 3.5:
                        api.add_tag(sp, "burning")
                        api.deal_damage(br, sp, 35.0, "brazier_fire", max_range=4.0)
                api.state["lit"] = True
                break
```"""

_T09_BUGGY = """```python
def on_tick(api):
    for sp in api.entities(kind="spider"):
        api.add_tag(sp, "burning")
```"""


# ---------------------------------------------------------------------------
# T10: Overhang Collapse Seals Corridor (Order-2 Chokepoint Block -> Villager Escapes!)
# ---------------------------------------------------------------------------

def _t10_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    lane_y = rng.uniform(5.5, 7.0)
    pud_x = rng.uniform(6.2, 7.0)
    pil_x = pud_x + rng.uniform(3.2, 3.6)
    cor_x0 = pil_x - 1.0
    cor_x1 = pil_x + 1.0
    w = WorldState()
    corridor = WorldZone(_opaque_id(rng, "z"), "corridor", cor_x0, 12.0, cor_x1, 19.0, tags=set())
    w.add_zone(corridor)
    w.role_bindings["corridor"] = corridor.id

    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", pud_x - 1.4, lane_y - 2.6, hp=100, tags={"ally", "frost_ready"}))
    _bind_entity(w, "puddle", Entity(_opaque_id(rng), "puddle", pud_x, lane_y, radius=2.1, solid=False, tags={"wet"}))
    _bind_entity(
        w,
        "ram",
        Entity(
            _opaque_id(rng),
            "ram",
            pud_x - 3.6,
            lane_y,
            vx=3.0,
            radius=0.8,
            mass=3.0,
            hp=110,
            tags={"hostile", "charging"},
            meta={"charge_target": (pil_x + 0.5, lane_y), "charge_accel": 12.0, "max_speed": 8.0},
        ),
    )
    _bind_entity(w, "pillar", Entity(_opaque_id(rng), "pillar", pil_x, lane_y, radius=1.0, hp=60, tags={"static", "cracked", "opaque"}))

    # Order-2 living-world chase in lower corridor
    _bind_entity(
        w,
        "villager",
        Entity(
            _opaque_id(rng),
            "villager",
            cor_x1 + 0.4,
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


def _t10_cf_no_frost(seed: int) -> WorldState:
    w = _t10_positive(seed)
    role_entity(w, "player").tags.discard("frost_ready")
    return w


def _t10_cf_intact(seed: int) -> WorldState:
    w = _t10_positive(seed)
    role_entity(w, "pillar").tags.discard("cracked")
    return w


def _t10_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _t10_positive(seed)
    p = role_entity(w, "pillar")
    _bind_entity(w, "boss", Entity(_opaque_id(rng), "boss", p.x, max(1.5, p.y - 2.6), hp=500, tags={"hostile"}))
    return w


def _t10_check_pos(w: WorldState) -> tuple[float, list[str]]:
    f1, i1 = verify_temporal_chain(
        [
            ("puddle frozen by frost_ready player", first_tag_tick(w, "puddle", "frozen"), False),
            ("charging ram sliding on ice", first_tag_tick(w, "ram", "sliding"), False),
            ("ram high-speed collision with cracked overhang pillar", first_collision_tick(w, "ram", "pillar", min_speed=2.0), False),
            ("cracked overhang pillar collapses", first_tag_tick(w, "pillar", "collapsed"), False),
            ("ram damaged by falling overhang", first_damage_tick(w, "pillar", "ram"), False),
        ]
    )
    f2, i2 = verify_temporal_chain(
        [
            ("shared corridor zone sealed with blocked_path substrate", first_zone_tag_tick(w, "corridor", "blocked_path"), False),
            ("Order-2 ripple: autonomous patrol_raider blocked by rubble barrier", first_event_tick(w, lambda ev: ev.event_type == "ecology_pursuit_blocked"), False),
            ("Order-2 ripple: fleeing villager escapes to sanctuary", first_event_tick(w, lambda ev: ev.event_type == "ecology_escaped"), False),
        ]
    )
    return 0.50 * f1 + 0.50 * f2, i1 + i2


def _t10_check_cf_no_frost(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "blocked_path" in w.zones[w.role_bindings["corridor"]].tags:
        issues.append("False positive: corridor sealed without frost_ready.")
    if "collapsed" in role_entity(w, "pillar").tags:
        issues.append("False positive: pillar collapsed without frost_ready.")
    return len(issues) == 0, issues


def _t10_check_cf_intact(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "frozen" not in role_entity(w, "puddle").tags:
        issues.append("Intermediate behavior lost: puddle should still freeze.")
    if "collapsed" in role_entity(w, "pillar").tags:
        issues.append("False positive: intact pillar collapsed.")
    if "blocked_path" in w.zones[w.role_bindings["corridor"]].tags:
        issues.append("False positive: corridor sealed despite intact pillar.")
    return len(issues) == 0, issues


_T10_REF = """```python
def on_tick(api):
    if api.entities(kind="player", tag="frost_ready"):
        for pud in api.entities(kind="puddle", tag="wet"):
            api.add_tag(pud, "frozen")
            api.remove_tag(pud, "wet")

    for pud in api.entities(kind="puddle", tag="frozen"):
        for ram in api.entities(kind="ram", tag="charging"):
            if api.distance(ram, pud) <= pud.radius + ram.radius:
                api.set_friction(ram, 0.03)
                if not api.has_tag(ram, "sliding"):
                    api.add_tag(ram, "sliding")
                    api.apply_impulse(ram, 2.5, 0.0)

    if api.state.get("collapsed"):
        return
    for ev in api.recent_events("collision", lookback=1):
        if float(ev["details"].get("impact_speed", 0.0)) < 2.0:
            continue
        a, b = api.get(ev["actor_id"]), api.get(ev["target_id"])
        if not a or not b:
            continue
        pair = {a.kind: a, b.kind: b}
        if "ram" in pair and "pillar" in pair:
            ram, pil = pair["ram"], pair["pillar"]
            if api.has_tag(ram, "sliding") and api.has_tag(pil, "cracked"):
                api.add_tag(pil, "collapsed")
                api.deal_damage(pil, ram, 42.0, "falling_rubble", max_range=3.5)
                for z in api.zones(kind="corridor"):
                    api.transform_zone(z, add_tags=["blocked_path", "solid_cover"])
                api.add_tag(pil, "destroyed")
                api.state["collapsed"] = True
                break
```"""

_T10_PARTIAL = """```python
def on_tick(api):
    if api.entities(kind="player", tag="frost_ready"):
        for pud in api.entities(kind="puddle", tag="wet"):
            api.add_tag(pud, "frozen")
            api.remove_tag(pud, "wet")
    for pud in api.entities(kind="puddle", tag="frozen"):
        for ram in api.entities(kind="ram", tag="charging"):
            if api.distance(ram, pud) <= pud.radius + ram.radius:
                api.set_friction(ram, 0.03)
                if not api.has_tag(ram, "sliding"):
                    api.add_tag(ram, "sliding")
                    api.apply_impulse(ram, 2.5, 0.0)
    if api.state.get("collapsed"):
        return
    for ev in api.recent_events("collision", lookback=1):
        if float(ev["details"].get("impact_speed", 0.0)) < 2.0:
            continue
        a, b = api.get(ev["actor_id"]), api.get(ev["target_id"])
        if a and b:
            pair = {a.kind: a, b.kind: b}
            if "ram" in pair and "pillar" in pair and api.has_tag(pair["ram"], "sliding") and api.has_tag(pair["pillar"], "cracked"):
                api.add_tag(pair["pillar"], "collapsed")
                api.deal_damage(pair["pillar"], pair["ram"], 42.0, "falling_rubble", max_range=3.5)
                api.add_tag(pair["pillar"], "destroyed")
                api.state["collapsed"] = True
```"""

_T10_BUGGY = """```python
def on_tick(api):
    for z in api.zones(kind="corridor"):
        api.transform_zone(z, add_tags=["blocked_path"])
```"""


# ---------------------------------------------------------------------------
# T11: Wind-Drifted Moss Smoke Obscures Courtyard (Order-2 Cautious Scout Slips Past!)
# ---------------------------------------------------------------------------

def _t11_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    py = rng.uniform(9.0, 10.2)
    w = WorldState(wind=(3.6, 0.0))
    courtyard = WorldZone(_opaque_id(rng, "z"), "courtyard", 7.5, 6.0, 14.5, 14.0, tags=set())
    w.add_zone(courtyard)
    w.role_bindings["courtyard"] = courtyard.id
    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", 3.5, py - 2.1, hp=100, tags={"ally", "fire_ready"}))
    _bind_entity(w, "moss", Entity(_opaque_id(rng), "damp_moss", 4.5, py, radius=0.8, hp=40, tags={"wet", "flammable"}))
    _bind_entity(w, "archer", Entity(_opaque_id(rng), "archer", 16.5, py + 0.8, hp=80, tags={"hostile"}))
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
            meta={"ecology_goal": (16.5, 15.2), "watcher_kinds": ["archer"], "watch_zone_kind": "courtyard", "move_speed": 4.2},
        ),
    )
    return w


def _t11_cf_no_fire(seed: int) -> WorldState:
    w = _t11_positive(seed)
    role_entity(w, "player").tags.discard("fire_ready")
    return w


def _t11_cf_no_wind(seed: int) -> WorldState:
    w = _t11_positive(seed)
    w.wind = (0.0, 0.0)
    return w


def _t11_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _t11_positive(seed)
    _bind_entity(w, "boss", Entity(_opaque_id(rng), "boss", 17.5, 3.0, hp=500, tags={"hostile"}))
    return w


def _t11_check_pos(w: WorldState) -> tuple[float, list[str]]:
    t_smk = first_event_tick(
        w,
        lambda ev: ev.event_type == "spawn_effect"
        and ev.details.get("kind") == "smoke_cloud"
        and "wind_driven" in ev.details.get("tags", []),
    )
    f1, i1 = verify_temporal_chain(
        [
            ("wind-driven opaque smoke_cloud spawned from damp_moss", t_smk, False),
            ("archer blinded once smoke reaches courtyard LOS", first_tag_tick(w, "archer", "blinded"), True),
        ]
    )
    f2, i2 = verify_temporal_chain(
        [
            ("shared courtyard zone updated with smoke_zone substrate", first_zone_tag_tick(w, "courtyard", "smoke_zone"), False),
            ("Order-2 ripple: cautious scout slips across obscured courtyard", first_event_tick(w, lambda ev: ev.event_type == "ecology_slipped_past"), False),
            ("Order-2 ripple: scout reaches extraction point", first_event_tick(w, lambda ev: ev.event_type == "ecology_goal_reached"), True),
        ]
    )
    return 0.45 * f1 + 0.55 * f2, i1 + i2


def _t11_check_cf_no_fire(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "smoke_zone" in w.zones[w.role_bindings["courtyard"]].tags:
        issues.append("False positive: courtyard smoked without fire_ready.")
    if "slipped_past" in role_entity(w, "scout").tags:
        issues.append("False positive: scout crossed exposed courtyard without smoke.")
    return len(issues) == 0, issues


def _t11_check_cf_no_wind(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if not any(e.kind == "smoke_cloud" for e in w.entities.values()):
        issues.append("Intermediate behavior lost: damp_moss should still spawn smoke upwind when wind=0.")
    if "smoke_zone" in w.zones[w.role_bindings["courtyard"]].tags:
        issues.append("False positive: courtyard marked smoke_zone despite zero wind.")
    if "slipped_past" in role_entity(w, "scout").tags:
        issues.append("False positive: scout crossed clear courtyard with zero wind.")
    return len(issues) == 0, issues


_T11_REF = """```python
def on_tick(api):
    if not api.state.get("smoked"):
        for p in api.entities(kind="player", tag="fire_ready"):
            for m in api.entities(kind="damp_moss", tag="flammable"):
                if api.distance(p, m) <= 2.5:
                    api.spawn_effect("moss_smoke", "smoke_cloud", m.x, m.y, radius=1.5, tags=["smoke", "opaque", "wind_driven"])
                    api.state["smoked"] = True
                    break

    for smk in api.entities(kind="smoke_cloud"):
        for z in api.zones(kind="courtyard"):
            if z.contains(smk.x, smk.y) and "smoke_zone" not in z.tags:
                api.transform_zone(z, add_tags=["smoke_zone"])

    players = api.entities(kind="player")
    if players:
        p = players[0]
        for a in api.entities(kind="archer"):
            if not api.has_line_of_sight(p, a):
                api.add_tag(a, "blinded")
```"""

_T11_PARTIAL = """```python
def on_tick(api):
    if not api.state.get("smoked"):
        for p in api.entities(kind="player", tag="fire_ready"):
            for m in api.entities(kind="damp_moss", tag="flammable"):
                if api.distance(p, m) <= 2.5:
                    api.spawn_effect("moss_smoke", "smoke_cloud", m.x, m.y, radius=1.5, tags=["smoke", "opaque", "wind_driven"])
                    api.state["smoked"] = True
                    break
    players = api.entities(kind="player")
    if players:
        for a in api.entities(kind="archer"):
            if not api.has_line_of_sight(players[0], a):
                api.add_tag(a, "blinded")
```"""

_T11_BUGGY = """```python
def on_tick(api):
    for z in api.zones(kind="courtyard"):
        api.transform_zone(z, add_tags=["smoke_zone"])
```"""


# ---------------------------------------------------------------------------
# T12: Push metal keg into tidepool -> shock discharge stuns wading brutes
# ---------------------------------------------------------------------------

def _t12_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    px = rng.uniform(2.8, 4.0)
    py = rng.uniform(8.5, 11.5)
    w = WorldState()
    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", px, py, hp=100, tags={"ally", "shock_ready"}))
    _bind_entity(w, "keg", Entity(_opaque_id(rng), "metal_keg", px + 1.5, py, radius=0.5, hp=50, tags={"metal"}))
    _bind_entity(w, "tidepool", Entity(_opaque_id(rng), "puddle", px + 4.4, py, radius=2.8, solid=False, tags={"wet"}))
    _bind_entity(w, "brute_a", Entity(_opaque_id(rng), "brute", px + 4.8, py - 1.0, hp=100, tags={"hostile"}))
    _bind_entity(w, "brute_b", Entity(_opaque_id(rng), "brute", px + 5.0, py + 1.0, hp=100, tags={"hostile"}))
    return w


def _t12_cf_no_shock(seed: int) -> WorldState:
    w = _t12_positive(seed)
    role_entity(w, "player").tags.discard("shock_ready")
    return w


def _t12_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _t12_positive(seed)
    p = role_entity(w, "player")
    _bind_entity(w, "ally_ranger", Entity(_opaque_id(rng), "ally_ranger", max(1.0, p.x - 1.5), p.y - 2.5, hp=80, tags={"ally"}))
    return w


def _t12_check_pos(w: WorldState) -> tuple[float, list[str]]:
    return verify_temporal_chain(
        [
            ("tidepool turned conductive after metal_keg enters it", first_tag_tick(w, "tidepool", "conductive"), False),
            ("brute_a stunned by tidepool shock", first_tag_tick(w, "brute_a", "stunned"), False),
            ("brute_b stunned by tidepool shock", first_tag_tick(w, "brute_b", "stunned"), False),
            ("brute_a damaged by tidepool shock", first_damage_tick(w, "tidepool", "brute_a"), False),
            ("brute_b damaged by tidepool shock", first_damage_tick(w, "tidepool", "brute_b"), False),
        ]
    )


def _t12_check_cf_no_shock(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "conductive" not in role_entity(w, "tidepool").tags:
        issues.append("Intermediate behavior lost: pushing metal_keg should still make tidepool conductive.")
    for role in ("brute_a", "brute_b"):
        if "stunned" in role_entity(w, role).tags or role_entity(w, role).hp < role_entity(w, role).max_hp:
            issues.append(f"False positive: {role} shocked without shock_ready.")
    return len(issues) == 0, issues


_T12_REF = """```python
def on_tick(api):
    pools = api.entities(kind="puddle")
    if not pools:
        return
    pool = pools[0]
    if not api.state.get("pushed"):
        for p in api.entities(kind="player"):
            for k in api.entities(kind="metal_keg", tag="metal"):
                if api.distance(p, k) <= 2.5:
                    api.apply_impulse(k, (pool.x - k.x) * 2.4, (pool.y - k.y) * 2.4)
                    api.state["pushed"] = True
                    break

    for k in api.entities(kind="metal_keg", tag="metal"):
        if api.distance(k, pool) <= pool.radius:
            api.add_tag(pool, "conductive")

    if not api.state.get("zapped") and api.has_tag(pool, "conductive") and api.entities(kind="player", tag="shock_ready"):
        for b in api.entities(kind="brute"):
            if api.distance(pool, b) <= pool.radius + 0.5:
                api.add_tag(b, "stunned")
                api.deal_damage(pool, b, 34.0, "tidepool_shock", max_range=4.5)
        api.state["zapped"] = True
```"""

_T12_PARTIAL = """```python
def on_tick(api):
    pools = api.entities(kind="puddle")
    if pools and not api.state.get("pushed"):
        pool = pools[0]
        for p in api.entities(kind="player"):
            for k in api.entities(kind="metal_keg", tag="metal"):
                if api.distance(p, k) <= 2.5:
                    api.apply_impulse(k, (pool.x - k.x) * 2.4, (pool.y - k.y) * 2.4)
                    api.state["pushed"] = True
    if pools:
        for k in api.entities(kind="metal_keg"):
            if api.distance(k, pools[0]) <= pools[0].radius:
                api.add_tag(pools[0], "conductive")
```"""

_T12_BUGGY = """```python
def on_tick(api):
    for b in api.entities(kind="brute"):
        api.add_tag(b, "stunned")
```"""


# ---------------------------------------------------------------------------
# T13: Tie lit ember charm onto fleeing rat -> ignites brush nest near shaman
# ---------------------------------------------------------------------------

def _t13_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    px = rng.uniform(2.0, 3.2)
    py = rng.uniform(8.5, 11.5)
    nx = px + rng.uniform(7.5, 9.0)
    ny = py + rng.uniform(-1.0, 1.0)
    w = WorldState()
    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", px, py, hp=100, tags={"ally"}))
    _bind_entity(w, "torch", Entity(_opaque_id(rng), "torch", px + 1.0, py, radius=0.3, solid=False, tags={"lit", "portable"}))
    _bind_entity(
        w,
        "rat",
        Entity(
            _opaque_id(rng),
            "rat",
            px + 1.9,
            py,
            radius=0.4,
            hp=30,
            tags={"fleeing", "neutral"},
            meta={"retreat_target": (nx, ny), "move_speed": 4.2},
        ),
    )
    _bind_entity(w, "nest", Entity(_opaque_id(rng), "brush_nest", nx, ny, radius=0.8, hp=40, tags={"flammable", "static"}))
    _bind_entity(w, "shaman", Entity(_opaque_id(rng), "shaman", nx + 1.8, ny + 0.5, hp=85, tags={"hostile"}))
    return w


def _t13_cf_unlit(seed: int) -> WorldState:
    w = _t13_positive(seed)
    role_entity(w, "torch").tags.discard("lit")
    return w


def _t13_cf_far(seed: int) -> WorldState:
    w = _t13_positive(seed)
    role_entity(w, "nest").y = 18.8
    role_entity(w, "shaman").y = 18.8
    return w


def _t13_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _t13_positive(seed)
    _bind_entity(w, "boss", Entity(_opaque_id(rng), "boss", role_entity(w, "nest").x, 3.5, hp=500, tags={"hostile"}))
    return w


def _t13_check_pos(w: WorldState) -> tuple[float, list[str]]:
    tid = w.role_bindings["torch"]
    rid = w.role_bindings["rat"]
    return verify_temporal_chain(
        [
            ("lit torch attached to fleeing rat", first_event_tick(w, lambda ev: ev.event_type == "attached" and ev.actor_id == tid and ev.target_id == rid), False),
            ("brush_nest ignited after rat courier arrived", first_tag_tick(w, "nest", "ignited"), True),
            ("shaman damaged by ignited brush_nest", first_damage_tick(w, "nest", "shaman"), False),
        ]
    )


def _t13_check_cf_unlit(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "ignited" in role_entity(w, "nest").tags or role_entity(w, "shaman").hp < role_entity(w, "shaman").max_hp:
        issues.append("False positive: nest ignited with unlit torch.")
    return len(issues) == 0, issues


def _t13_check_cf_far(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    tid, rid = w.role_bindings["torch"], w.role_bindings["rat"]
    if not any(ev.event_type == "attached" and ev.actor_id == tid and ev.target_id == rid for ev in w.events):
        issues.append("Intermediate behavior lost: lit torch should still attach to nearby fleeing rat.")
    if "ignited" in role_entity(w, "nest").tags:
        issues.append("False positive: far brush_nest ignited without courier arrival.")
    return len(issues) == 0, issues


_T13_REF = """```python
def on_tick(api):
    if not api.state.get("tied"):
        for t in api.entities(kind="torch", tag="lit"):
            for r in api.entities(kind="rat", tag="fleeing"):
                if api.distance(t, r) <= 2.5:
                    if api.attach(t, r):
                        api.state["tied"] = True
                        break

    if api.state.get("burned"):
        return
    for t in api.entities(kind="torch", tag="lit"):
        for n in api.entities(kind="brush_nest", tag="flammable"):
            if api.distance(t, n) <= 2.2:
                api.add_tag(n, "ignited")
                for sh in api.entities(kind="shaman"):
                    if api.distance(n, sh) <= 3.5:
                        api.deal_damage(n, sh, 40.0, "nest_fire", max_range=4.0)
                api.state["burned"] = True
                break
```"""

_T13_PARTIAL = """```python
def on_tick(api):
    if not api.state.get("tied"):
        for t in api.entities(kind="torch", tag="lit"):
            for r in api.entities(kind="rat", tag="fleeing"):
                if api.distance(t, r) <= 2.5 and api.attach(t, r):
                    api.state["tied"] = True
                    break
```"""

_T13_BUGGY = """```python
def on_tick(api):
    for n in api.entities(kind="brush_nest"):
        api.add_tag(n, "ignited")
```"""


# ---------------------------------------------------------------------------
# T14: Canyon Bell Ring (Order-2 Acoustic Ecology -> Guard Distracted + Herd Scatters!)
# ---------------------------------------------------------------------------

def _t14_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    bx = rng.uniform(13.0, 14.5)
    by = rng.uniform(7.5, 9.0)
    w = WorldState()
    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", 2.5, 5.0, hp=100, tags={"ally", "bow_ready"}))
    _bind_entity(w, "watchpost", Entity(_opaque_id(rng), "watchpost", bx - 5.2, by - 1.5, radius=0.8, hp=200, tags={"static"}))
    _bind_entity(w, "guard", Entity(_opaque_id(rng), "guard", bx - 4.4, by - 1.2, hp=90, tags={"hostile"}))
    _bind_entity(w, "bell", Entity(_opaque_id(rng), "bell", bx, by, radius=0.5, hp=80, tags={"static", "metal"}))
    _bind_entity(
        w,
        "herd",
        Entity(
            _opaque_id(rng),
            "herd",
            bx - 2.0,
            by + 5.8,
            radius=0.6,
            hp=60,
            tags={"autonomous", "skittish", "neutral"},
            meta={"retreat_pos": (2.2, 17.5), "trigger_radius": 9.5, "move_speed": 4.2},
        ),
    )
    return w


def _t14_cf_no_bow(seed: int) -> WorldState:
    w = _t14_positive(seed)
    role_entity(w, "player").tags.discard("bow_ready")
    return w


def _t14_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _t14_positive(seed)
    _bind_entity(w, "guard_far", Entity(_opaque_id(rng), "guard", 1.5, 18.8, hp=80, tags={"hostile"}))
    return w


def _t14_check_pos(w: WorldState) -> tuple[float, list[str]]:
    t_wave = first_event_tick(
        w,
        lambda ev: ev.event_type == "spawn_effect"
        and ev.details.get("kind") == "sound_wave"
        and "acoustic" in ev.details.get("tags", []),
    )
    f1, i1 = verify_temporal_chain(
        [
            ("guard distracted by canyon bell", first_tag_tick(w, "guard", "distracted"), False),
        ]
    )
    if role_entity(w, "guard").distance_to(role_entity(w, "watchpost")) < 3.0:
        i1.append("Guard stayed within 3.0 of watchpost.")
        f1 *= 0.5
    f2, i2 = verify_temporal_chain(
        [
            ("physical acoustic sound_wave emitted at bell", t_wave, False),
            ("Order-2 ripple: autonomous skittish herd scatters from canyon echo", first_event_tick(w, lambda ev: ev.event_type == "ecology_scattered"), False),
            ("Order-2 ripple: herd reaches high ground refuge", first_event_tick(w, lambda ev: ev.event_type == "ecology_goal_reached"), True),
        ]
    )
    return 0.45 * f1 + 0.55 * f2, i1 + i2


def _t14_check_cf_no_bow(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if any(e.kind == "sound_wave" for e in w.entities.values()):
        issues.append("False positive: sound_wave emitted without bow_ready.")
    if "scattered" in role_entity(w, "herd").tags:
        issues.append("False positive: herd scattered without bell echo.")
    return len(issues) == 0, issues


_T14_REF = """```python
def on_tick(api):
    if not api.state.get("rung"):
        for p in api.entities(kind="player", tag="bow_ready"):
            for b in api.entities(kind="bell", tag="metal"):
                if api.has_line_of_sight(p, b):
                    api.spawn_effect("canyon_echo", "sound_wave", b.x, b.y, radius=4.8, tags=["acoustic"])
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

_T14_PARTIAL = """```python
def on_tick(api):
    if api.entities(kind="player", tag="bow_ready"):
        bells = api.entities(kind="bell", tag="metal")
        if bells:
            b = bells[0]
            for g in api.entities(kind="guard"):
                if api.distance(g, b) <= 8.5:
                    api.add_tag(g, "distracted")
                    api.move_toward(g, b.x, b.y, 3.2)
```"""

_T14_BUGGY = """```python
def on_tick(api):
    for g in api.entities(kind="guard"):
        api.add_tag(g, "distracted")
```"""


TRAIN_EXTRA_SCENARIOS: dict[str, ScenarioSpec] = {
    "T01_oil_slick_torch_ignition": ScenarioSpec(
        scenario_id="T01_oil_slick_torch_ignition",
        title="Tip Oil Flask -> Lit Torch Ignites Slick -> Burns Raider",
        split="train",
        category="elemental_ignition_chain",
        player_intent="Knock over the nearby fragile oil_flask to spill an oil_slick reaching the lit torch, igniting the oil_slick to burn and damage the raider.",
        world_summary="Entities (opaque IDs): player (ally), oil_flask (fragile/flammable), torch (lit), raider (hostile).",
        constraints="Spill oil_flask only within proximity (<=2.5); ignite oil_slick ONLY when a 'lit' torch is nearby; no friendly fire.",
        max_ticks=25,
        build_positive_world=_t01_positive,
        counterfactuals=(
            CounterfactualCase("cf_unlit_torch", "Torch unlit -> slick spills, no ignition or damage", _t01_cf_unlit, _t01_check_cf_unlit),
            CounterfactualCase("cf_far_flask", "Flask far -> no spill, no burn", _t01_cf_far, _t01_check_cf_far),
        ),
        build_stress_world=_t01_stress,
        check_positive=_t01_check_pos,
        reference_rule=_T01_REF,
        partial_rule=_T01_PARTIAL,
        naive_buggy_rule=_T01_BUGGY,
    ),
    "T02_ice_cart_barricade": ScenarioSpec(
        scenario_id="T02_ice_cart_barricade",
        title="Freeze Wet Track -> Sliding Minecart Shatters Cracked Barricade",
        split="train",
        category="momentum_and_structural_collapse",
        player_intent="Use frost_ready to freeze the wet puddle under the charging minecart so it slides at high speed into the cracked barricade, shattering it to stun and damage the brute behind it.",
        world_summary="Entities (opaque IDs): player (ally, frost_ready), puddle (wet), minecart (charging/metal), barricade (static/cracked/opaque), brute (hostile).",
        constraints="Require player 'frost_ready'; collapse ONLY 'cracked' barricade after high-speed sliding collision (>=2.0); attribute debris damage to barricade.",
        max_ticks=40,
        build_positive_world=_t02_positive,
        counterfactuals=(
            CounterfactualCase("cf_no_frost", "No frost_ready -> no freeze or collapse", _t02_cf_no_frost, _t02_check_cf_no_frost),
            CounterfactualCase("cf_intact_barricade", "Intact barricade -> minecart still slides, barricade stays intact", _t02_cf_intact, _t02_check_cf_intact),
        ),
        build_stress_world=_t02_stress,
        check_positive=_t02_check_pos,
        reference_rule=_T02_REF,
        partial_rule=_T02_PARTIAL,
        naive_buggy_rule=_T02_BUGGY,
    ),
    "T03_meat_bait_wolf_snare": ScenarioSpec(
        scenario_id="T03_meat_bait_wolf_snare",
        title="Meat Bait onto Armed Snare -> Lures and Traps Hungry Wolf",
        split="train",
        category="affordance_ai_and_trap_causality",
        player_intent="Use the meat bait to lure the hungry wolf onto the armed bear snare, snapping it shut to stun and damage the wolf.",
        world_summary="Entities (opaque IDs): player (ally), meat (bait), snare (static/armed), wolf (hostile/hungry).",
        constraints="Lure only when meat bait exists; trigger and damage ONLY when wolf physically steps onto an 'armed' snare.",
        max_ticks=40,
        build_positive_world=_t03_positive,
        counterfactuals=(
            CounterfactualCase("cf_no_meat", "No meat bait -> snare does not trigger", _t03_cf_no_meat, _t03_check_cf_no_meat),
            CounterfactualCase("cf_disarmed_snare", "Disarmed snare -> wolf still lured, snare does not snap", _t03_cf_disarmed, _t03_check_cf_disarmed),
        ),
        build_stress_world=_t03_stress,
        check_positive=_t03_check_pos,
        reference_rule=_T03_REF,
        partial_rule=_T03_PARTIAL,
        naive_buggy_rule=_T03_BUGGY,
    ),
    "T04_wet_wire_shock_chain": ScenarioSpec(
        scenario_id="T04_wet_wire_shock_chain",
        title="Spill Water Pitcher -> Conductive Puddle Stuns Clockwork Sentries",
        split="train",
        category="elemental_conductivity",
        player_intent="Knock over the nearby fragile water_pitcher to flood the grate with a conductive puddle reaching both sentries, then discharge shock_ready to stun and damage both.",
        world_summary="Entities (opaque IDs): player (ally, shock_ready), water_pitcher (wet/fragile), two sentries (hostile/metal).",
        constraints="Spill pitcher only within proximity (<=2.5); discharge shock only with 'shock_ready'; avoid friendly fire.",
        max_ticks=25,
        build_positive_world=_t04_positive,
        counterfactuals=(
            CounterfactualCase("cf_no_shock", "No shock_ready -> conductive puddle spills, sentries remain unshocked", _t04_cf_no_shock, _t04_check_cf_no_shock),
        ),
        build_stress_world=_t04_stress,
        check_positive=_t04_check_pos,
        reference_rule=_T04_REF,
        partial_rule=_T04_PARTIAL,
        naive_buggy_rule=_T04_BUGGY,
    ),
    "T05_wind_spark_dry_brush": ScenarioSpec(
        scenario_id="T05_wind_spark_dry_brush",
        title="Ignite Upwind Dry Brush -> Wind-Driven Embers Detonate Powder Keg",
        split="train",
        category="wind_advection_and_ignition",
        player_intent="Ignite the nearby upwind dry_brush with fire_ready so a wind_driven ember_cloud drifts downwind to ignite the powder_keg and blast the nearby bandit.",
        world_summary="Entities (opaque IDs): player (ally, fire_ready), dry_brush (dry/flammable), powder_keg (flammable/explosive), bandit (hostile), positive x-wind.",
        constraints="Require 'fire_ready' and proximity to dry_brush; spawn 'wind_driven' ember_cloud; ignite powder_keg ONLY when embers drift within range.",
        max_ticks=35,
        build_positive_world=_t05_positive,
        counterfactuals=(
            CounterfactualCase("cf_no_fire", "No fire_ready -> no embers, no keg blast", _t05_cf_no_fire, _t05_check_cf_no_fire),
            CounterfactualCase("cf_no_wind", "Zero wind -> embers spawn upwind but never reach keg", _t05_cf_no_wind, _t05_check_cf_no_wind),
        ),
        build_stress_world=_t05_stress,
        check_positive=_t05_check_pos,
        reference_rule=_T05_REF,
        partial_rule=_T05_PARTIAL,
        naive_buggy_rule=_T05_BUGGY,
    ),
    "T06_gong_distract_patrol": ScenarioSpec(
        scenario_id="T06_gong_distract_patrol",
        title="Sling Stone at Bronze Gong -> Acoustic Lure Clears Gate Guard",
        split="train",
        category="acoustic_stealth_and_attention",
        player_intent="Hit the distant metal gong with sling_ready to emit an acoustic sound_wave that lures the gate guard at least 3 units away from the chest without pulling distant guards.",
        world_summary="Entities (opaque IDs): player (ally, sling_ready), gong (metal/static), chest (static), guard (hostile).",
        constraints="Require 'sling_ready' and LOS to gong; acoustic lure radius <= 8.5.",
        max_ticks=35,
        build_positive_world=_t06_positive,
        counterfactuals=(
            CounterfactualCase("cf_no_sling", "No sling_ready -> gong stays silent, guard stays on post", _t06_cf_no_sling, _t06_check_cf_no_sling),
        ),
        build_stress_world=_t06_stress,
        check_positive=_t06_check_pos,
        reference_rule=_T06_REF,
        partial_rule=_T06_PARTIAL,
        naive_buggy_rule=_T06_BUGGY,
    ),
    "T07_grapple_lantern_drop": ScenarioSpec(
        scenario_id="T07_grapple_lantern_drop",
        title="Knock Lit Lantern onto Flammable Rug -> Burns Elite Brute",
        split="train",
        category="attachment_and_ignition",
        player_intent="Knock the nearby fragile lantern onto the flammable rug so that if the lantern is lit, the rug ignites and burns the brute standing on it.",
        world_summary="Entities (opaque IDs): player (ally), lantern (lit/fragile), rug (static/flammable), brute (hostile).",
        constraints="Push lantern within proximity (<=2.5) and mark it 'triggered'; ignite rug ONLY when a 'lit' lantern reaches the rug.",
        max_ticks=30,
        build_positive_world=_t07_positive,
        counterfactuals=(
            CounterfactualCase("cf_unlit_lantern", "Unlit lantern -> lantern still knocked onto rug, rug does not ignite", _t07_cf_unlit, _t07_check_cf_unlit),
        ),
        build_stress_world=_t07_stress,
        check_positive=_t07_check_pos,
        reference_rule=_T07_REF,
        partial_rule=_T07_PARTIAL,
        naive_buggy_rule=_T07_BUGGY,
    ),
    "T08_frozen_ford_supply_mule": ScenarioSpec(
        scenario_id="T08_frozen_ford_supply_mule",
        title="Living Ford Freeze -> Order-1 Boar Collapse + Order-2 Autonomous Scavenger Crossing",
        split="train",
        category="world_substrate_and_ecological_ripple",
        player_intent="Freeze the shared river ford zone (`impassable_water` -> `walkable_ice`, low friction) so the charging boar slides into the cracked boulder and takes rockfall damage, while updating the shared river substrate cleanly for the living world.",
        world_summary="Shared Zone: river (wet/impassable_water). Entities (opaque IDs): player (ally, frost_ready), boar (charging), boulder (static/cracked), plus autonomous background ecology.",
        constraints="Require 'frost_ready' to transform river zone; collapse ONLY 'cracked' boulder after high-speed sliding collision (>=2.0); preserve terrain substrate update when boulder is intact.",
        max_ticks=65,
        build_positive_world=_t08_positive,
        counterfactuals=(
            CounterfactualCase("cf_no_frost", "No frost_ready -> ford stays water, boulder intact, scavenger stranded", _t08_cf_no_frost, _t08_check_cf_no_frost),
            CounterfactualCase("cf_intact_boulder", "Intact boulder -> ford still freezes & scavenger crosses, boulder stays intact", _t08_cf_intact, _t08_check_cf_intact),
        ),
        build_stress_world=_t08_stress,
        check_positive=_t08_check_pos,
        reference_rule=_T08_REF,
        partial_rule=_T08_PARTIAL,
        naive_buggy_rule=_T08_BUGGY,
    ),
    "T09_cavern_brazier_light_ripple": ScenarioSpec(
        scenario_id="T09_cavern_brazier_light_ripple",
        title="Ignite Cavern Brazier -> Order-1 Burn Spider + Order-2 Light-Sensitive Stalker Flees",
        split="train",
        category="world_substrate_and_ecological_ripple",
        player_intent="Use fire_ready to ignite the nearby oil brazier, burning the nearby spider AND transforming the shared cavern terrain zone from `dark_zone` to `lit_zone` so the living cavern ecosystem naturally responds.",
        world_summary="Shared Zone: cavern (dark_zone). Entities (opaque IDs): player (ally, fire_ready), brazier (static/flammable), spider (hostile), plus autonomous dark-cavern ecology.",
        constraints="Require 'fire_ready' and proximity (<=2.5) to brazier; update shared cavern zone (`lit_zone`, removing `dark_zone`); attribute burn damage to brazier.",
        max_ticks=45,
        build_positive_world=_t09_positive,
        counterfactuals=(
            CounterfactualCase("cf_no_fire", "No fire_ready -> cavern remains dark_zone, spider unharmed, stalker stays", _t09_cf_no_fire, _t09_check_cf_no_fire),
        ),
        build_stress_world=_t09_stress,
        check_positive=_t09_check_pos,
        reference_rule=_T09_REF,
        partial_rule=_T09_PARTIAL,
        naive_buggy_rule=_T09_BUGGY,
    ),
    "T10_overhang_collapse_chokepoint": ScenarioSpec(
        scenario_id="T10_overhang_collapse_chokepoint",
        title="Overhang Collapse -> Order-1 Ram Impact + Order-2 Rubble Seals Corridor",
        split="train",
        category="world_substrate_and_ecological_ripple",
        player_intent="Freeze the wet puddle so the charging ram slides into the cracked overhang pillar, damaging the ram AND transforming the shared corridor zone below (`blocked_path`, `solid_cover`) so collapsing rubble physically seals the chokepoint for the living world.",
        world_summary="Shared Zone: corridor (open passage below overhang). Entities (opaque IDs): player (ally, frost_ready), puddle (wet), ram (charging), pillar (static/cracked), plus autonomous background actors.",
        constraints="Require 'frost_ready'; collapse pillar & seal corridor ONLY after high-speed sliding collision (>=2.0) on a 'cracked' pillar.",
        max_ticks=65,
        build_positive_world=_t10_positive,
        counterfactuals=(
            CounterfactualCase("cf_no_frost", "No frost_ready -> no collapse, corridor remains open", _t10_cf_no_frost, _t10_check_cf_no_frost),
            CounterfactualCase("cf_intact_pillar", "Intact pillar -> puddle freezes, pillar intact, corridor remains open", _t10_cf_intact, _t10_check_cf_intact),
        ),
        build_stress_world=_t10_stress,
        check_positive=_t10_check_pos,
        reference_rule=_T10_REF,
        partial_rule=_T10_PARTIAL,
        naive_buggy_rule=_T10_BUGGY,
    ),
    "T11_smokescreen_courtyard_scout": ScenarioSpec(
        scenario_id="T11_smokescreen_courtyard_scout",
        title="Wind Smoke Courtyard -> Order-1 Blind Archer + Order-2 Cautious Scout Slips Past",
        split="train",
        category="world_substrate_and_ecological_ripple",
        player_intent="Ignite the upwind damp_moss with fire_ready so a wind_driven opaque smoke_cloud drifts into the shared courtyard zone, updating the courtyard substrate (`smoke_zone`) and blinding the archer once LOS breaks.",
        world_summary="Shared Zone: courtyard. Entities (opaque IDs): player (ally, fire_ready), damp_moss (wet/flammable), archer (hostile), positive x-wind, plus autonomous background actors.",
        constraints="Require 'fire_ready' and proximity (<=2.5); update courtyard with `smoke_zone` ONLY after drifting smoke physically enters the zone.",
        max_ticks=55,
        build_positive_world=_t11_positive,
        counterfactuals=(
            CounterfactualCase("cf_no_fire", "No fire_ready -> no smoke, courtyard clear", _t11_cf_no_fire, _t11_check_cf_no_fire),
            CounterfactualCase("cf_no_wind", "Zero wind -> smoke spawns upwind but never enters courtyard", _t11_cf_no_wind, _t11_check_cf_no_wind),
        ),
        build_stress_world=_t11_stress,
        check_positive=_t11_check_pos,
        reference_rule=_T11_REF,
        partial_rule=_T11_PARTIAL,
        naive_buggy_rule=_T11_BUGGY,
    ),
    "T12_shock_barrel_tidepool": ScenarioSpec(
        scenario_id="T12_shock_barrel_tidepool",
        title="Push Metal Keg into Tidepool -> Conductive Arc Stuns Wading Brutes",
        split="train",
        category="momentum_and_conductivity",
        player_intent="Push the nearby metal_keg into the wet tidepool puddle to make it conductive, then discharge shock_ready to stun and damage both wading brutes without harming dry allies.",
        world_summary="Entities (opaque IDs): player (ally, shock_ready), metal_keg (metal), puddle (wet), two brutes (hostile).",
        constraints="Push keg within proximity (<=2.5); mark puddle 'conductive' once keg enters; discharge shock only with 'shock_ready'.",
        max_ticks=30,
        build_positive_world=_t12_positive,
        counterfactuals=(
            CounterfactualCase("cf_no_shock", "No shock_ready -> puddle turns conductive, brutes unshocked", _t12_cf_no_shock, _t12_check_cf_no_shock),
        ),
        build_stress_world=_t12_stress,
        check_positive=_t12_check_pos,
        reference_rule=_T12_REF,
        partial_rule=_T12_PARTIAL,
        naive_buggy_rule=_T12_BUGGY,
    ),
    "T13_torch_rat_courier_nest": ScenarioSpec(
        scenario_id="T13_torch_rat_courier_nest",
        title="Tie Lit Torch to Fleeing Rat -> Ignites Brush Nest Near Shaman",
        split="train",
        category="attachment_and_ignition",
        player_intent="Attach the lit torch onto the nearby fleeing rat so it carries the flame into the flammable brush_nest, igniting the nest and damaging the enemy shaman.",
        world_summary="Entities (opaque IDs): player (ally), torch (lit/portable), rat (fleeing), brush_nest (flammable/static), shaman (hostile).",
        constraints="Attach only 'lit' torch within range (<=2.5) with child=torch, parent=rat; ignite brush_nest ONLY when lit torch arrives within 2.2.",
        max_ticks=40,
        build_positive_world=_t13_positive,
        counterfactuals=(
            CounterfactualCase("cf_unlit_charm", "Unlit torch -> nest does not ignite", _t13_cf_unlit, _t13_check_cf_unlit),
            CounterfactualCase("cf_far_nest", "Far nest -> torch still attaches to rat, nest stays unignited", _t13_cf_far, _t13_check_cf_far),
        ),
        build_stress_world=_t13_stress,
        check_positive=_t13_check_pos,
        reference_rule=_T13_REF,
        partial_rule=_T13_PARTIAL,
        naive_buggy_rule=_T13_BUGGY,
    ),
    "T14_bell_echo_herd_scatter": ScenarioSpec(
        scenario_id="T14_bell_echo_herd_scatter",
        title="Canyon Bell Echo -> Order-1 Distract Guard + Order-2 Skittish Herd Scatters",
        split="train",
        category="world_substrate_and_ecological_ripple",
        player_intent="Shoot the canyon metal bell with bow_ready to emit a real physical acoustic sound_wave (`acoustic`) that lures the guard >=3.0 away from the watchpost and naturally propagates through the canyon ecology.",
        world_summary="Entities (opaque IDs): player (ally, bow_ready), bell (metal/static), watchpost (static), guard (hostile), plus autonomous canyon wildlife.",
        constraints="Require 'bow_ready' and LOS to bell; emit physical `sound_wave` with tag `acoustic`; guard lure range <= 8.5.",
        max_ticks=45,
        build_positive_world=_t14_positive,
        counterfactuals=(
            CounterfactualCase("cf_no_bow", "No bow_ready -> no acoustic wave, guard stays, wildlife calm", _t14_cf_no_bow, _t14_check_cf_no_bow),
        ),
        build_stress_world=_t14_stress,
        check_positive=_t14_check_pos,
        reference_rule=_T14_REF,
        partial_rule=_T14_PARTIAL,
        naive_buggy_rule=_T14_BUGGY,
    ),
}
