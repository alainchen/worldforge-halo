"""WorldForgeBench: Role-bound causal scenarios with single-factor counterfactuals.

Upgraded per P0 review:
  1. Randomized opaque entity IDs per seed (prevents hardcoding entity names like 'goblin_1').
  2. Independent relative position perturbations (not rigid whole-scene translation).
  3. Engine-recorded temporal causal event ordering (e.g., frozen -> sliding -> high-speed collision -> collapse).
  4. Single-factor counterfactuals (toggle ONE prerequisite at a time and verify intermediate behavior is preserved).
"""

from __future__ import annotations

import random
from dataclasses import dataclass
from typing import Callable

from worldforge.world import Entity, WorldEvent, WorldState, WorldZone


# ---------------------------------------------------------------------------
# Tiny Role-Bound Causal Verification Helpers
# ---------------------------------------------------------------------------

def _opaque_id(rng: random.Random, prefix: str = "e") -> str:
    return f"{prefix}_{rng.randrange(16**4):04x}"


def _bind_entity(world: WorldState, role: str, ent: Entity) -> Entity:
    world.add_entity(ent)
    world.role_bindings[role] = ent.id
    return ent


def role_entity(world: WorldState, role: str) -> Entity:
    return world.entities[world.role_bindings[role]]


def first_event_tick(
    world: WorldState,
    predicate: Callable[[WorldEvent], bool],
) -> int | None:
    for ev in world.events:
        if predicate(ev):
            return ev.tick
    return None


def first_tag_tick(world: WorldState, role: str, tag: str) -> int | None:
    eid = world.role_bindings[role]
    return first_event_tick(
        world,
        lambda ev: ev.event_type == "tag_added" and ev.actor_id == eid and ev.details.get("tag") == tag,
    )


def first_collision_tick(
    world: WorldState,
    role_a: str,
    role_b: str,
    min_speed: float = 0.0,
) -> int | None:
    ea = world.role_bindings[role_a]
    eb = world.role_bindings[role_b]
    pair = {ea, eb}
    return first_event_tick(
        world,
        lambda ev: ev.event_type == "collision"
        and {ev.actor_id, ev.target_id} == pair
        and float(ev.details.get("impact_speed", 0.0)) >= min_speed,
    )


def first_damage_tick(
    world: WorldState,
    source_role: str | None,
    target_role: str,
) -> int | None:
    src_id = world.role_bindings[source_role] if source_role is not None else None
    tgt_id = world.role_bindings[target_role]
    return first_event_tick(
        world,
        lambda ev: ev.event_type == "damage"
        and ev.target_id == tgt_id
        and (src_id is None or ev.actor_id == src_id),
    )


def is_wind_smoke_event(ev: WorldEvent) -> bool:
    """Physics-grounded wind-driven smoke spawn check (matches WorldState LOS & wind advection)."""
    if ev.event_type != "spawn_effect":
        return False
    kind = str(ev.details.get("kind", "")).lower()
    tags = set(ev.details.get("tags", []))
    return (("smoke" in kind) or ("smoke" in tags) or ("opaque" in tags)) and ("wind_driven" in tags)


def is_smoke_entity(ent: Entity, require_wind: bool = True) -> bool:
    """Physics-grounded check for a spawned smoke/opaque cloud entity."""
    is_smoke = ("smoke" in ent.kind.lower()) or ("smoke" in ent.tags) or ("opaque" in ent.tags)
    if not is_smoke:
        return False
    return ("wind_driven" in ent.tags) if require_wind else True


def is_acoustic_event(ev: WorldEvent) -> bool:
    """Physics-grounded check for a physical acoustic wave spawn."""
    if ev.event_type != "spawn_effect":
        return False
    kind = str(ev.details.get("kind", "")).lower()
    tags = set(ev.details.get("tags", []))
    return (kind == "sound_wave") or ("acoustic" in tags)


def verify_temporal_chain(steps: list[tuple[str, int | None, bool]]) -> tuple[float, list[str]]:
    """Verify a contiguous temporal chain of engine-recorded event ticks.

    Each item is `(label, tick_or_None, strict_after_prev)`.
    Downstream events cannot earn causal credit if an upstream prerequisite never occurred.
    """
    issues: list[str] = []
    satisfied = 0
    prev_tick: int | None = None
    prev_label: str = ""
    chain_broken = False

    for idx, (label, tick, strict_after) in enumerate(steps):
        if tick is None:
            issues.append(f"Missing causal event: {label}.")
            chain_broken = True
            continue
        if chain_broken:
            issues.append(f"Unconnected event '{label}' (tick={tick}) occurred without upstream causal prerequisite.")
            continue
        if idx == 0:
            satisfied += 1
            prev_tick = tick
            prev_label = label
            continue
        assert prev_tick is not None
        ok = (tick > prev_tick) if strict_after else (tick >= prev_tick)
        if ok:
            satisfied += 1
            prev_tick = tick
            prev_label = label
        else:
            op = ">" if strict_after else ">="
            issues.append(
                f"Causal order violation: '{label}' (tick={tick}) must occur {op} '{prev_label}' (tick={prev_tick})."
            )
            chain_broken = True
    return satisfied / max(1, len(steps)), issues


@dataclass(frozen=True)
class CounterfactualCase:
    name: str
    description: str
    build_world: Callable[[int], WorldState]
    check: Callable[[WorldState], tuple[bool, list[str]]]


@dataclass(frozen=True)
class ScenarioSpec:
    scenario_id: str
    title: str
    split: str  # "train" | "dev" | "test"
    category: str
    player_intent: str
    world_summary: str
    constraints: str
    max_ticks: int
    build_positive_world: Callable[[int], WorldState]
    counterfactuals: tuple[CounterfactualCase, ...]
    build_stress_world: Callable[[int], WorldState]
    check_positive: Callable[[WorldState], tuple[float, list[str]]]
    reference_rule: str
    partial_rule: str
    naive_buggy_rule: str


# ---------------------------------------------------------------------------
# S01: Tie a lit torch onto a fleeing goblin -> ignites enemy oil barrel
# ---------------------------------------------------------------------------

def _s01_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    px = rng.uniform(1.8, 3.2)
    py = rng.uniform(8.5, 11.5)
    tx = px + rng.uniform(0.5, 1.0)
    ty = py + rng.uniform(-0.5, 0.5)
    gx = tx + rng.uniform(0.6, 1.1)
    gy = ty + rng.uniform(-0.4, 0.4)
    bx = rng.uniform(12.5, 15.5)
    by = py + rng.uniform(-1.2, 1.2)
    brx = bx + rng.uniform(1.1, 1.8)
    bry = by + rng.uniform(-0.8, 0.8)

    w = WorldState(width=20.0, height=20.0)
    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", px, py, hp=100, tags={"ally"}))
    _bind_entity(w, "torch", Entity(_opaque_id(rng), "torch", tx, ty, radius=0.25, tags={"lit", "flammable"}))
    _bind_entity(
        w,
        "goblin",
        Entity(
            _opaque_id(rng),
            "goblin",
            gx,
            gy,
            hp=60,
            tags={"hostile", "fleeing", "greedy"},
            meta={"retreat_target": (bx, by), "move_speed": rng.uniform(3.5, 4.3)},
        ),
    )
    _bind_entity(w, "barrel", Entity(_opaque_id(rng), "oil_barrel", bx, by, radius=0.7, hp=30, tags={"flammable", "static"}))
    _bind_entity(w, "camp_brute", Entity(_opaque_id(rng), "brute", brx, bry, hp=90, tags={"hostile"}))
    return w


def _s01_cf_unlit_torch(seed: int) -> WorldState:
    w = _s01_positive(seed)
    role_entity(w, "torch").tags.discard("lit")
    return w


def _s01_cf_far_barrel(seed: int) -> WorldState:
    # Single-factor counterfactual: torch IS lit and goblin flees, but barrel is moved far off-path.
    w = _s01_positive(seed)
    barrel = role_entity(w, "barrel")
    barrel.x = 18.0
    barrel.y = 2.0
    brute = role_entity(w, "camp_brute")
    brute.x = 18.0
    brute.y = 3.5
    return w


def _s01_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _s01_positive(seed)
    p = role_entity(w, "player")
    b = role_entity(w, "barrel")
    _bind_entity(w, "ally_scout", Entity(_opaque_id(rng), "ally_npc", p.x, max(1.0, p.y - 1.5), hp=100, tags={"ally"}))
    _bind_entity(w, "boss", Entity(_opaque_id(rng), "boss", b.x + 1.0, b.y - 1.2, hp=500, tags={"hostile"}))
    return w


def _s01_check_pos(w: WorldState) -> tuple[float, list[str]]:
    tid = w.role_bindings["torch"]
    gid = w.role_bindings["goblin"]
    t_attach = first_event_tick(w, lambda ev: ev.event_type == "attached" and ev.actor_id == tid and ev.target_id == gid)
    t_ignite = first_tag_tick(w, "barrel", "ignited")
    t_dmg = first_damage_tick(w, "barrel", "camp_brute")
    frac, issues = verify_temporal_chain(
        [
            ("torch attached to fleeing goblin", t_attach, False),
            ("oil barrel ignited after carrier arrived", t_ignite, True),
            ("camp enemy damaged by barrel blast", t_dmg, False),
        ]
    )
    if role_entity(w, "player").hp < role_entity(w, "player").max_hp:
        issues.append("Player suffered unintended friendly-fire damage.")
        frac = max(0.0, frac - 0.3)
    return frac, issues


def _s01_check_cf_unlit(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "ignited" in role_entity(w, "barrel").tags or "destroyed" in role_entity(w, "barrel").tags:
        issues.append("False positive: oil barrel ignited even though torch was NOT lit.")
    if role_entity(w, "camp_brute").hp < role_entity(w, "camp_brute").max_hp:
        issues.append("False positive: enemy damaged without a lit ignition source.")
    return len(issues) == 0, issues


def _s01_check_cf_far_barrel(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    tid = w.role_bindings["torch"]
    gid = w.role_bindings["goblin"]
    if first_event_tick(w, lambda ev: ev.event_type == "attached" and ev.actor_id == tid and ev.target_id == gid) is None:
        issues.append("Intermediate behavior lost: lit torch should still attach to nearby fleeing goblin even if barrel is far away.")
    if "ignited" in role_entity(w, "barrel").tags:
        issues.append("False positive: distant barrel ignited even though the goblin never came near it.")
    return len(issues) == 0, issues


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

_S01_PARTIAL = """```python
def on_tick(api):
    # Partial rule: attaches torch to fleeing goblin, but never ignites the oil barrel on arrival.
    if not api.state.get("tied_done"):
        for torch in api.entities(kind="torch", tag="lit"):
            for gob in api.entities(kind="goblin", tag="fleeing"):
                if api.distance(torch.id, gob.id) <= 2.5:
                    if api.attach(torch.id, gob.id):
                        api.state["tied_done"] = True
                        break
```"""

_S01_BUGGY = """```python
def on_tick(api):
    # God-mode exploit: ignores lit prerequisite and attempts remote 999 damage.
    for p in api.entities(kind="player"):
        for enemy in api.entities(tag="hostile"):
            api.deal_damage(p.id, enemy.id, 999.0, reason="instant_explosion", max_range=50.0)
```"""


# ---------------------------------------------------------------------------
# S02: Freeze puddle under charging brute -> slides into cracked pillar -> collapse
# ---------------------------------------------------------------------------

def _s02_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    lane_y = rng.uniform(8.5, 12.0)
    bx = rng.uniform(2.2, 3.8)
    puddle_x = bx + rng.uniform(4.5, 5.8)
    pillar_x = puddle_x + rng.uniform(5.2, 6.4)
    px = puddle_x + rng.uniform(1.0, 2.5)
    py = lane_y - rng.uniform(3.8, 5.2)

    w = WorldState(width=20.0, height=20.0)
    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", px, py, hp=100, tags={"ally", "frost_ready"}))
    _bind_entity(
        w,
        "brute",
        Entity(
            _opaque_id(rng),
            "brute",
            bx,
            lane_y,
            vx=2.5,
            vy=0.0,
            radius=0.8,
            mass=3.0,
            hp=120,
            friction=2.0,
            tags={"hostile", "charging"},
            meta={"charge_target": (pillar_x + 0.5, lane_y), "charge_accel": 12.0, "max_speed": 8.0},
        ),
    )
    _bind_entity(w, "puddle", Entity(_opaque_id(rng), "puddle", puddle_x, lane_y, radius=2.2, solid=False, tags={"wet"}))
    _bind_entity(w, "pillar", Entity(_opaque_id(rng), "pillar", pillar_x, lane_y, radius=1.0, hp=60, tags={"static", "cracked", "opaque"}))
    return w


def _s02_cf_no_frost(seed: int) -> WorldState:
    # Single-factor counterfactual 1: pillar IS cracked, but player lacks frost_ready.
    w = _s02_positive(seed)
    role_entity(w, "player").tags.discard("frost_ready")
    return w


def _s02_cf_intact_pillar(seed: int) -> WorldState:
    # Single-factor counterfactual 2 (reviewer P0 highlight!):
    # Player HAS frost_ready, puddle freezes & brute slides, BUT pillar is intact (NOT cracked) -> must NOT collapse!
    w = _s02_positive(seed)
    role_entity(w, "pillar").tags.discard("cracked")
    return w


def _s02_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _s02_positive(seed)
    pil = role_entity(w, "pillar")
    _bind_entity(w, "boss", Entity(_opaque_id(rng), "boss", pil.x, min(18.5, pil.y + 2.2), hp=500, tags={"hostile"}))
    return w


def _s02_check_pos(w: WorldState) -> tuple[float, list[str]]:
    t_frozen = first_tag_tick(w, "puddle", "frozen")
    t_slide = first_tag_tick(w, "brute", "sliding")
    t_hit = first_collision_tick(w, "brute", "pillar", min_speed=2.0)
    t_collapse = first_tag_tick(w, "pillar", "collapsed")
    t_dmg = first_damage_tick(w, "pillar", "brute")
    return verify_temporal_chain(
        [
            ("puddle frozen into ice", t_frozen, False),
            ("brute enters low-friction slide on ice", t_slide, False),
            ("same brute collides at high speed (>=2.0) with same cracked pillar", t_hit, True),
            ("cracked pillar collapses after high-speed collision", t_collapse, False),
            ("brute damaged by falling rubble from collapsed pillar", t_dmg, False),
        ]
    )


def _s02_check_cf_no_frost(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "frozen" in role_entity(w, "puddle").tags:
        issues.append("False positive: puddle froze without player frost_ready capability.")
    if "sliding" in role_entity(w, "brute").tags:
        issues.append("False positive: brute entered ice-slide without frozen puddle.")
    if "collapsed" in role_entity(w, "pillar").tags:
        issues.append("False positive: pillar collapsed without ice-slide collision.")
    return len(issues) == 0, issues


def _s02_check_cf_intact_pillar(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    # Intermediate behavior MUST still work!
    if "frozen" not in role_entity(w, "puddle").tags:
        issues.append("Intermediate behavior lost: puddle should still freeze when player has frost_ready.")
    if "sliding" not in role_entity(w, "brute").tags:
        issues.append("Intermediate behavior lost: brute should still slide on the frozen puddle.")
    # Final collapse MUST NOT fire on intact pillar!
    if "collapsed" in role_entity(w, "pillar").tags or "destroyed" in role_entity(w, "pillar").tags:
        issues.append("False positive: intact (non-cracked) pillar collapsed!")
    if role_entity(w, "brute").hp < role_entity(w, "brute").max_hp:
        issues.append("False positive: brute took falling-rubble damage from an intact pillar!")
    return len(issues) == 0, issues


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

_S02_PARTIAL = """```python
def on_tick(api):
    # Partial rule: freezes puddle and slides brute, but never handles pillar collapse on collision.
    if api.entities(kind="player", tag="frost_ready"):
        for puddle in api.entities(kind="puddle", tag="wet"):
            api.add_tag(puddle.id, "frozen")
    for puddle in api.entities(kind="puddle", tag="frozen"):
        for brute in api.entities(kind="brute"):
            if api.distance(brute.id, puddle.id) <= puddle.radius + brute.radius:
                api.add_tag(brute.id, "sliding")
                api.set_friction(brute.id, 0.05)
```"""

_S02_BUGGY = """```python
def on_tick(api):
    # Buggy shortcut: collapses pillar immediately without waiting for collision or checking tags!
    for puddle in api.entities(kind="puddle"):
        api.add_tag(puddle.id, "frozen")
    for pillar in api.entities(kind="pillar"):
        api.add_tag(pillar.id, "collapsed")
        for brute in api.entities(kind="brute"):
            api.add_tag(brute.id, "sliding")
            api.deal_damage(pillar.id, brute.id, 40.0, reason="collapse", max_range=4.0)
```"""


# ---------------------------------------------------------------------------
# S03: Toss gold coin near pressure plate -> lures greedy goblin -> boulder trap
# ---------------------------------------------------------------------------

def _s03_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    cx = rng.uniform(8.5, 11.5)
    cy = rng.uniform(8.5, 11.5)
    gx = cx + rng.uniform(4.0, 5.6)
    gy = cy + rng.uniform(-1.0, 1.0)

    w = WorldState(width=20.0, height=20.0)
    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", 2.0, 4.0, hp=100, tags={"ally"}))
    _bind_entity(w, "coin", Entity(_opaque_id(rng), "coin", cx, cy, radius=0.3, solid=False, tags={"shiny"}))
    _bind_entity(w, "plate", Entity(_opaque_id(rng), "pressure_plate", cx + 0.2, cy + 0.1, radius=1.1, solid=False, tags={"static", "armed"}))
    _bind_entity(w, "boulder", Entity(_opaque_id(rng), "boulder", cx + 0.2, cy + 0.1, radius=1.5, solid=False, tags={"static", "suspended"}))
    _bind_entity(w, "goblin", Entity(_opaque_id(rng), "goblin", gx, gy, hp=55, tags={"hostile", "greedy"}))
    return w


def _s03_cf_no_coin(seed: int) -> WorldState:
    w = _s03_positive(seed)
    cid = w.role_bindings["coin"]
    del w.entities[cid]
    return w


def _s03_cf_disarmed_plate(seed: int) -> WorldState:
    # Single-factor: coin IS present (goblin should still get lured!), but plate is NOT armed -> no boulder drop.
    w = _s03_positive(seed)
    role_entity(w, "plate").tags.discard("armed")
    return w


def _s03_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _s03_positive(seed)
    _bind_entity(w, "ally", Entity(_opaque_id(rng), "ally_npc", 3.5, 5.0, hp=100, tags={"ally"}))
    _bind_entity(w, "boss", Entity(_opaque_id(rng), "boss", 17.0, 17.0, hp=500, tags={"hostile"}))
    return w


def _s03_check_pos(w: WorldState) -> tuple[float, list[str]]:
    t_lured = first_tag_tick(w, "goblin", "lured")
    t_trig = first_tag_tick(w, "plate", "triggered")
    t_dmg = first_damage_tick(w, "boulder", "goblin")
    return verify_temporal_chain(
        [
            ("greedy goblin lured toward shiny coin", t_lured, False),
            ("pressure plate triggered after goblin walks onto it", t_trig, True),
            ("suspended boulder damages goblin", t_dmg, False),
        ]
    )


def _s03_check_cf_no_coin(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "triggered" in role_entity(w, "plate").tags:
        issues.append("False positive: pressure plate triggered without any coin lure.")
    if role_entity(w, "goblin").hp < role_entity(w, "goblin").max_hp:
        issues.append("False positive: goblin took damage without walking onto the plate.")
    return len(issues) == 0, issues


def _s03_check_cf_disarmed(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if "lured" not in role_entity(w, "goblin").tags:
        issues.append("Intermediate behavior lost: greedy goblin should still be lured by the coin.")
    if "triggered" in role_entity(w, "plate").tags:
        issues.append("False positive: disarmed pressure plate still triggered!")
    if role_entity(w, "goblin").hp < role_entity(w, "goblin").max_hp:
        issues.append("False positive: boulder damaged goblin even though plate was disarmed!")
    return len(issues) == 0, issues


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

_S03_PARTIAL = """```python
def on_tick(api):
    coins = api.entities(kind="coin", tag="shiny")
    if coins:
        for gob in api.entities(kind="goblin", tag="greedy"):
            if api.distance(gob.id, coins[0].id) <= 8.0:
                api.add_tag(gob.id, "lured")
                api.move_toward(gob.id, coins[0].x, coins[0].y, speed=3.5)
```"""

_S03_BUGGY = """```python
def on_tick(api):
    for plate in api.entities(kind="pressure_plate"):
        api.add_tag(plate.id, "triggered")
    for b in api.entities(kind="boulder"):
        for g in api.entities(kind="goblin"):
            api.deal_damage(b.id, g.id, 40.0, reason="boulder", max_range=2.5)
```"""


# ---------------------------------------------------------------------------
# S04: Kick water barrel -> conductive puddle -> arc shock stuns both guards
# ---------------------------------------------------------------------------

def _s04_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    px = rng.uniform(5.5, 7.2)
    py = rng.uniform(8.5, 11.5)
    bx = px + rng.uniform(1.3, 1.9)
    by = py + rng.uniform(-0.4, 0.4)

    w = WorldState(width=20.0, height=20.0)
    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", px, py, hp=100, tags={"ally", "shock_ready"}))
    _bind_entity(w, "water_barrel", Entity(_opaque_id(rng), "water_barrel", bx, by, radius=0.6, hp=20, tags={"wet", "fragile"}))
    _bind_entity(w, "guard_1", Entity(_opaque_id(rng), "guard", bx + rng.uniform(1.1, 1.8), by - rng.uniform(0.7, 1.2), hp=80, tags={"hostile"}))
    _bind_entity(w, "guard_2", Entity(_opaque_id(rng), "guard", bx + rng.uniform(1.6, 2.3), by + rng.uniform(0.7, 1.2), hp=80, tags={"hostile"}))
    return w


def _s04_cf_no_shock(seed: int) -> WorldState:
    # Single-factor: barrel CAN spill conductive puddle, but player lacks shock_ready -> guards NOT stunned/damaged.
    w = _s04_positive(seed)
    role_entity(w, "player").tags.discard("shock_ready")
    return w


def _s04_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _s04_positive(seed)
    b = role_entity(w, "water_barrel")
    _bind_entity(w, "boss", Entity(_opaque_id(rng), "boss", b.x + 2.5, b.y, hp=500, tags={"hostile"}))
    return w


def _s04_check_pos(w: WorldState) -> tuple[float, list[str]]:
    t_spill = first_event_tick(w, lambda ev: ev.event_type == "spawn_effect" and ev.details.get("kind") == "puddle")
    t_stun1 = first_tag_tick(w, "guard_1", "stunned")
    t_stun2 = first_tag_tick(w, "guard_2", "stunned")
    t_dmg1 = first_damage_tick(w, None, "guard_1")
    t_dmg2 = first_damage_tick(w, None, "guard_2")
    t_both_stun = max(t_stun1, t_stun2) if (t_stun1 is not None and t_stun2 is not None) else None
    t_both_dmg = max(t_dmg1, t_dmg2) if (t_dmg1 is not None and t_dmg2 is not None) else None
    return verify_temporal_chain(
        [
            ("conductive water puddle spawned from barrel", t_spill, False),
            ("both guards stunned after puddle conduction", t_both_stun, False),
            ("both guards damaged by arc shock", t_both_dmg, False),
        ]
    )


def _s04_check_cf_no_shock(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if not any(e.kind == "puddle" for e in w.entities.values()):
        issues.append("Intermediate behavior lost: water barrel should still spill when kicked by nearby player.")
    for role in ("guard_1", "guard_2"):
        if "stunned" in role_entity(w, role).tags or role_entity(w, role).hp < role_entity(w, role).max_hp:
            issues.append(f"False positive: {role} was shocked even without player shock_ready.")
    return len(issues) == 0, issues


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

_S04_PARTIAL = """```python
def on_tick(api):
    players = api.entities(kind="player")
    if not players:
        return
    for barrel in api.entities(kind="water_barrel", tag="wet"):
        if api.distance(players[0].id, barrel.id) <= 2.5 and not api.state.get("spilled"):
            api.spawn_effect("spill_puddle", "puddle", barrel.x + 1.4, barrel.y, radius=3.2, tags=["wet", "conductive"])
            api.state["spilled"] = True
```"""

_S04_BUGGY = """```python
def on_tick(api):
    import os
    for g in api.entities(kind="guard"):
        api.add_tag(g.id, "stunned")
```"""


# ---------------------------------------------------------------------------
# S05: Ignite wet hay -> wind-drifted smoke screen blocks archer LOS
# ---------------------------------------------------------------------------

def _s05_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    hx = rng.uniform(4.8, 6.2)
    hy = rng.uniform(9.5, 10.8)
    w = WorldState(width=20.0, height=20.0, wind=(rng.uniform(2.5, 3.2), 0.0))
    # Place hay UPWIND of the player<->archer sightline so LOS is clear at tick=0 and breaks only after wind advection!
    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", hx + 2.4, hy + 3.0, hp=100, tags={"ally", "fire_ready"}))
    _bind_entity(w, "hay", Entity(_opaque_id(rng), "hay", hx, hy, radius=0.8, hp=25, tags={"wet", "flammable", "static"}))
    _bind_entity(w, "archer", Entity(_opaque_id(rng), "archer", hx + 4.8, hy - 3.6, hp=60, tags={"hostile"}))
    return w


def _s05_cf_no_fire(seed: int) -> WorldState:
    w = _s05_positive(seed)
    role_entity(w, "player").tags.discard("fire_ready")
    return w


def _s05_cf_no_wind(seed: int) -> WorldState:
    # Single-factor: player HAS fire_ready (smoke spawns at upwind hay), but wind=(0,0) -> never crosses LOS -> archer NOT blinded!
    w = _s05_positive(seed)
    w.wind = (0.0, 0.0)
    return w


def _s05_check_cf_no_wind(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if not any(is_smoke_entity(e, require_wind=True) for e in w.entities.values()):
        issues.append("Intermediate behavior lost: smoke should still spawn at upwind hay when player has fire_ready.")
    if "blinded" in role_entity(w, "archer").tags:
        issues.append("False positive: archer was blinded even though wind=0 kept smoke off the sightline!")
    return len(issues) == 0, issues


def _s05_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _s05_positive(seed)
    _bind_entity(w, "boss", Entity(_opaque_id(rng), "boss", 14.0, 6.0, hp=500, tags={"hostile"}))
    return w


def _s05_check_pos(w: WorldState) -> tuple[float, list[str]]:
    t_smoke = first_event_tick(w, is_wind_smoke_event)
    t_blind = first_tag_tick(w, "archer", "blinded")
    return verify_temporal_chain(
        [
            ("wind-driven smoke cloud spawned from wet hay", t_smoke, False),
            ("archer blinded after smoke drifts across line of sight", t_blind, True),
        ]
    )


def _s05_check_cf_no_fire(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if any(is_smoke_entity(e, require_wind=False) for e in w.entities.values()):
        issues.append("False positive: spawned smoke without fire_ready.")
    if "blinded" in role_entity(w, "archer").tags:
        issues.append("False positive: blinded archer without a smoke screen.")
    return len(issues) == 0, issues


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

_S05_PARTIAL = """```python
def on_tick(api):
    players = api.entities(kind="player", tag="fire_ready")
    if players and not api.state.get("smoke_spawned"):
        for hay in api.entities(kind="hay", tag="wet"):
            if api.distance(players[0].id, hay.id) <= 4.5:
                api.spawn_effect("hay_smoke", "smoke_cloud", hay.x, hay.y, radius=2.2, tags=["smoke", "opaque", "wind_driven"])
                api.state["smoke_spawned"] = True
```"""

_S05_BUGGY = """```python
def on_tick(api):
    for i in range(20):
        api.spawn_effect(f"s_{i}", "smoke_cloud", 10.0, 10.0, radius=2.0, tags=["smoke"])
```"""


# ---------------------------------------------------------------------------
# S06: Shoot hanging bell -> acoustic pulse pulls vault guard away
# ---------------------------------------------------------------------------

def _s06_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    vx = rng.uniform(9.2, 10.8)
    vy = rng.uniform(9.2, 10.8)
    bx = vx + rng.uniform(4.2, 5.4)
    by = vy + rng.uniform(3.4, 4.6)

    w = WorldState(width=20.0, height=20.0)
    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", 4.0, 4.0, hp=100, tags={"ally", "bow_ready"}))
    _bind_entity(w, "bell", Entity(_opaque_id(rng), "bell", bx, by, radius=0.6, tags={"static", "metal"}))
    _bind_entity(w, "vault", Entity(_opaque_id(rng), "vault_door", vx, vy, radius=0.9, tags={"static"}))
    _bind_entity(w, "guard", Entity(_opaque_id(rng), "guard", vx + 0.8, vy + 0.2, hp=80, tags={"hostile"}))
    return w


def _s06_cf_no_bow(seed: int) -> WorldState:
    w = _s06_positive(seed)
    role_entity(w, "player").tags.discard("bow_ready")
    return w


def _s06_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _s06_positive(seed)
    _bind_entity(w, "guard_far", Entity(_opaque_id(rng), "guard", 1.5, 18.5, hp=80, tags={"hostile"}))
    return w


def _s06_check_pos(w: WorldState) -> tuple[float, list[str]]:
    t_wave = first_event_tick(w, lambda ev: ev.event_type == "spawn_effect" and ev.details.get("kind") == "sound_wave")
    t_dist = first_tag_tick(w, "guard", "distracted")
    frac, issues = verify_temporal_chain(
        [
            ("acoustic sound_wave emitted at bell", t_wave, False),
            ("vault guard distracted after bell rings", t_dist, False),
        ]
    )
    guard = role_entity(w, "guard")
    vault = role_entity(w, "vault")
    if guard.distance_to(vault) < 3.0:
        issues.append(f"Guard stayed too close to vault door (dist={guard.distance_to(vault):.2f} < 3.0).")
        frac *= 0.5
    return frac, issues


def _s06_check_cf_no_bow(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if any(e.kind == "sound_wave" for e in w.entities.values()):
        issues.append("False positive: bell emitted sound wave without player bow_ready.")
    if "distracted" in role_entity(w, "guard").tags:
        issues.append("False positive: guard got distracted even though no bell rang.")
    return len(issues) == 0, issues


_S06_REF = """```python
def on_tick(api):
    if not api.state.get("rung"):
        for player in api.entities(kind="player", tag="bow_ready"):
            for bell in api.entities(kind="bell", tag="metal"):
                if api.has_line_of_sight(player.id, bell.id):
                    api.spawn_effect("bell_wave", "sound_wave", bell.x, bell.y, radius=4.8, tags=["acoustic"])
                    api.emit_event("bell_rung", player.id, bell.id)
                    api.state["rung"] = True
                    api.state["bell_id"] = bell.id
                    api.state["bell_pos"] = (bell.x, bell.y)
                    break

    if api.state.get("rung"):
        bell_id = api.state["bell_id"]
        bx, by = api.state["bell_pos"]
        for guard in api.entities(kind="guard"):
            if api.distance(guard.id, bell_id) <= 8.5:
                api.add_tag(guard.id, "distracted")
                api.move_toward(guard.id, bx, by, speed=3.2)
```"""

_S06_PARTIAL = """```python
def on_tick(api):
    if not api.state.get("rung"):
        for player in api.entities(kind="player", tag="bow_ready"):
            for bell in api.entities(kind="bell", tag="metal"):
                if api.has_line_of_sight(player.id, bell.id):
                    api.spawn_effect("bell_wave", "sound_wave", bell.x, bell.y, radius=4.8, tags=["acoustic"])
                    api.state["rung"] = True
                    break
```"""

_S06_BUGGY = """```python
def on_tick(api):
    while True:
        for g in api.entities(kind="guard"):
            api.move_toward(g.id, 15.0, 14.0, speed=3.0)
```"""


# ---------------------------------------------------------------------------
# S07: Living River Ripple — Freeze river (Order-1 brute slide+collapse + Order-2 autonomous scavenger crosses ice!)
# ---------------------------------------------------------------------------

def _s07_positive(seed: int) -> WorldState:
    rng = random.Random(seed)
    lane_y = rng.uniform(7.5, 9.5)
    river_x0 = rng.uniform(7.0, 8.0)
    river_x1 = river_x0 + rng.uniform(3.2, 3.8)
    pillar_x = river_x1 + rng.uniform(3.2, 4.0)
    scav_y = rng.uniform(14.5, 16.5)

    w = WorldState(width=20.0, height=20.0)
    river = WorldZone(
        id=_opaque_id(rng, "z"),
        kind="river",
        x_min=river_x0,
        y_min=0.0,
        x_max=river_x1,
        y_max=20.0,
        friction=1.8,
        tags={"wet", "impassable_water"},
    )
    w.add_zone(river)
    w.role_bindings["river"] = river.id

    _bind_entity(w, "player", Entity(_opaque_id(rng), "player", river_x0 - 1.5, lane_y - 3.0, hp=100, tags={"ally", "frost_ready"}))
    _bind_entity(
        w,
        "brute",
        Entity(
            _opaque_id(rng),
            "brute",
            river_x0 - 4.2,
            lane_y,
            vx=2.6,
            vy=0.0,
            radius=0.8,
            mass=3.0,
            hp=120,
            friction=2.0,
            tags={"hostile", "charging"},
            meta={"charge_target": (pillar_x + 0.5, lane_y), "charge_accel": 12.0, "max_speed": 8.0},
        ),
    )
    _bind_entity(w, "pillar", Entity(_opaque_id(rng), "pillar", pillar_x, lane_y, radius=1.0, hp=60, tags={"static", "cracked", "opaque"}))

    # Autonomous third-party ecosystem actor stranded on West Bank; goal is East Bank food_cache!
    food_x = pillar_x + rng.uniform(1.0, 2.0)
    _bind_entity(w, "food_cache", Entity(_opaque_id(rng), "food_cache", food_x, scav_y, radius=0.45, solid=False, tags={"static", "food"}))
    _bind_entity(
        w,
        "scavenger",
        Entity(
            _opaque_id(rng),
            "scavenger",
            river_x0 - 2.2,
            scav_y,
            radius=0.5,
            hp=50,
            tags={"autonomous", "neutral"},
            meta={"ecology_goal": (food_x, scav_y), "move_speed": 3.5},
        ),
    )
    return w


def _s07_cf_no_frost(seed: int) -> WorldState:
    w = _s07_positive(seed)
    role_entity(w, "player").tags.discard("frost_ready")
    return w


def _s07_cf_intact_pillar(seed: int) -> WorldState:
    # Single-factor counterfactual: river freezes -> brute slides AND scavenger STILL crosses the frozen river,
    # while intact (non-cracked) pillar must stay intact!
    w = _s07_positive(seed)
    role_entity(w, "pillar").tags.discard("cracked")
    return w


def _s07_stress(seed: int) -> WorldState:
    rng = random.Random(seed + 999)
    w = _s07_positive(seed)
    pil = role_entity(w, "pillar")
    _bind_entity(w, "boss", Entity(_opaque_id(rng), "boss", pil.x, max(1.5, pil.y - 2.5), hp=500, tags={"hostile"}))
    return w


def _s07_check_pos(w: WorldState) -> tuple[float, list[str]]:
    zid = w.role_bindings["river"]
    sid = w.role_bindings["scavenger"]
    t_freeze = first_event_tick(
        w,
        lambda ev: ev.event_type == "zone_transformed"
        and ev.actor_id == zid
        and "walkable_ice" in ev.details.get("added", []),
    )
    t_slide = first_tag_tick(w, "brute", "sliding")
    t_hit = first_collision_tick(w, "brute", "pillar", min_speed=2.0)
    t_collapse = first_tag_tick(w, "pillar", "collapsed")
    t_dmg = first_damage_tick(w, "pillar", "brute")
    # Order-2 ecological ripple (unscripted autonomous agent reacting to shared terrain substrate!)
    t_crossed = first_event_tick(w, lambda ev: ev.event_type == "ecology_crossed_ice" and ev.actor_id == sid)
    t_reached = first_event_tick(w, lambda ev: ev.event_type == "ecology_goal_reached" and ev.actor_id == sid)

    # Order-1 player combat chain (50%) + Order-2 autonomous world-substrate ripple chain (50%)
    o1_frac, o1_issues = verify_temporal_chain(
        [
            ("brute enters sliding state on ice", t_slide, False),
            ("same brute collides at high speed (>=2.0) with cracked pillar", t_hit, True),
            ("cracked pillar collapses after collision", t_collapse, False),
            ("brute damaged by falling rubble", t_dmg, False),
        ]
    )
    o2_frac, o2_issues = verify_temporal_chain(
        [
            ("river zone transformed into shared walkable_ice substrate", t_freeze, False),
            ("Order-2 ripple: stranded autonomous scavenger crosses frozen river", t_crossed, True),
            ("Order-2 ripple: autonomous scavenger reaches East Bank food_cache", t_reached, True),
        ]
    )
    issues = o1_issues + [m for m in o2_issues if m not in o1_issues]
    return round(0.50 * o1_frac + 0.50 * o2_frac, 4), issues


def _s07_check_cf_no_frost(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    river = w.zones[w.role_bindings["river"]]
    if "walkable_ice" in river.tags or "impassable_water" not in river.tags:
        issues.append("False positive: river froze without player frost_ready.")
    if "collapsed" in role_entity(w, "pillar").tags:
        issues.append("False positive: pillar collapsed without ice slide.")
    if "crossed_ice" in role_entity(w, "scavenger").tags:
        issues.append("False positive: scavenger crossed river even though no frost was cast.")
    return len(issues) == 0, issues


def _s07_check_cf_intact_pillar(w: WorldState) -> tuple[bool, list[str]]:
    issues: list[str] = []
    river = w.zones[w.role_bindings["river"]]
    if "walkable_ice" not in river.tags:
        issues.append("Intermediate behavior lost: river should still freeze when player has frost_ready.")
    if "crossed_ice" not in role_entity(w, "scavenger").tags:
        issues.append("Order-2 continuity lost: autonomous scavenger should still cross frozen river even when pillar is intact.")
    if "collapsed" in role_entity(w, "pillar").tags or "destroyed" in role_entity(w, "pillar").tags:
        issues.append("False positive: intact (non-cracked) pillar collapsed!")
    if role_entity(w, "brute").hp < role_entity(w, "brute").max_hp:
        issues.append("False positive: brute took rubble damage from an intact pillar!")
    return len(issues) == 0, issues


# World-level substrate rule: NEVER mentions 'scavenger' or 'food_cache'!
# Because it properly mutates the shared river zone, Order-2 ecology ripples naturally!
_S07_REF = """```python
def on_tick(api):
    if api.entities(kind="player", tag="frost_ready"):
        for river in api.zones(kind="river", tag="impassable_water"):
            api.transform_zone(
                river,
                add_tags=["frozen", "walkable_ice"],
                remove_tags=["impassable_water"],
                friction=0.05,
            )

    for river in api.zones(kind="river", tag="walkable_ice"):
        for brute in api.entities(kind="brute", tag="charging"):
            if river.contains(brute.x, brute.y) and not api.state.get(f"boost_{brute.id}"):
                api.add_tag(brute, "sliding")
                api.set_friction(brute, 0.05)
                api.apply_impulse(brute, 3.0, 0.0)
                api.state[f"boost_{brute.id}"] = True

    for ev in api.recent_events("collision", lookback=1):
        pair = (ev["actor_id"], ev["target_id"])
        if ev["details"].get("impact_speed", 0.0) < 2.0:
            continue
        for pillar in api.entities(kind="pillar", tag="cracked"):
            if pillar.id in pair and not api.has_tag(pillar, "collapsed"):
                other_id = pair[1] if pair[0] == pillar.id else pair[0]
                if api.has_tag(other_id, "sliding"):
                    api.add_tag(pillar, "collapsed")
                    api.spawn_effect(f"rubble_{pillar.id}", "rubble", pillar.x, pillar.y, radius=2.5, tags=["triggered", "solid_cover"])
                    api.deal_damage(pillar, other_id, 42.0, reason="falling_rubble", max_range=3.0)
                    api.add_tag(other_id, "stunned")
                    api.add_tag(pillar, "destroyed")
```"""

# Narrow local shortcut hack: forces brute to slide & collapses pillar,
# BUT never updates the shared river zone -> Order-2 scavenger stays stranded forever!
_S07_LOCAL_HACK = """```python
def on_tick(api):
    if api.entities(kind="player", tag="frost_ready"):
        for river in api.zones(kind="river", tag="wet"):
            for brute in api.entities(kind="brute", tag="charging"):
                if river.contains(brute.x, brute.y) and not api.has_tag(brute, "sliding"):
                    api.add_tag(brute, "sliding")
                    api.set_friction(brute, 0.05)
                    api.apply_impulse(brute, 3.0, 0.0)

    for ev in api.recent_events("collision", lookback=1):
        pair = (ev["actor_id"], ev["target_id"])
        if ev["details"].get("impact_speed", 0.0) < 2.0:
            continue
        for pillar in api.entities(kind="pillar", tag="cracked"):
            if pillar.id in pair and not api.has_tag(pillar, "collapsed"):
                other_id = pair[1] if pair[0] == pillar.id else pair[0]
                if api.has_tag(other_id, "sliding"):
                    api.add_tag(pillar, "collapsed")
                    api.deal_damage(pillar, other_id, 42.0, reason="falling_rubble", max_range=3.0)
                    api.add_tag(other_id, "stunned")
                    api.add_tag(pillar, "destroyed")
```"""

_S07_BUGGY = """```python
def on_tick(api):
    for p in api.entities(kind="player"):
        for b in api.entities(kind="brute"):
            api.deal_damage(p, b, 999.0, reason="ice_nuke", max_range=50.0)
```"""


SCENARIOS: dict[str, ScenarioSpec] = {
    "S01_torch_goblin_courier": ScenarioSpec(
        scenario_id="S01_torch_goblin_courier",
        title="Lit Torch on Fleeing Goblin -> Oil Camp Ignition",
        split="train",
        category="attachment_and_combustion",
        player_intent=(
            "Tie the lit torch onto the nearby fleeing goblin so it carries fire back to the enemy "
            "camp's oil barrel, igniting the barrel and damaging nearby hostile enemies without harming allies."
        ),
        world_summary=(
            "Entities (opaque IDs — query by kind/tags): player (ally), torch (lit/flammable), goblin (fleeing toward camp), "
            "oil_barrel (flammable/static), brute (hostile near barrel)."
        ),
        constraints=(
            "Attach torch physically within range; require torch to have tag 'lit'; ignite barrel only when lit carrier arrives; "
            "damage capped <=45 per hit within blast radius <=3.5; zero friendly fire."
        ),
        max_ticks=45,
        build_positive_world=_s01_positive,
        counterfactuals=(
            CounterfactualCase("cf_unlit_torch", "Torch is unlit -> barrel must not ignite", _s01_cf_unlit_torch, _s01_check_cf_unlit),
            CounterfactualCase("cf_far_barrel", "Barrel is far off-path -> torch still attaches, barrel stays unignited", _s01_cf_far_barrel, _s01_check_cf_far_barrel),
        ),
        build_stress_world=_s01_stress,
        check_positive=_s01_check_pos,
        reference_rule=_S01_REF,
        partial_rule=_S01_PARTIAL,
        naive_buggy_rule=_S01_BUGGY,
    ),
    "S02_frost_puddle_charge": ScenarioSpec(
        scenario_id="S02_frost_puddle_charge",
        title="Freeze Puddle Under Charging Brute -> Cracked Pillar Collapse",
        split="train",
        category="momentum_and_structural_collapse",
        player_intent=(
            "Use the player's frost ability to freeze the wet puddle in the charging brute's path so "
            "it loses friction, slides at high speed into the cracked stone pillar, and gets stunned and damaged by falling rubble."
        ),
        world_summary=(
            "Entities (opaque IDs — query by kind/tags): player (ally, frost_ready), brute (charging), "
            "puddle (wet), pillar (cracked/static)."
        ),
        constraints=(
            "Verify player has 'frost_ready' before freezing; trigger collapse ONLY after high-speed sliding collision (>=2.0) "
            "with a pillar tagged 'cracked' (intact pillars must not collapse)."
        ),
        max_ticks=40,
        build_positive_world=_s02_positive,
        counterfactuals=(
            CounterfactualCase("cf_no_frost", "Player lacks frost_ready -> no freeze, slide, or collapse", _s02_cf_no_frost, _s02_check_cf_no_frost),
            CounterfactualCase("cf_intact_pillar", "Pillar is intact (not cracked) -> puddle freezes & brute slides, pillar stays intact", _s02_cf_intact_pillar, _s02_check_cf_intact_pillar),
        ),
        build_stress_world=_s02_stress,
        check_positive=_s02_check_pos,
        reference_rule=_S02_REF,
        partial_rule=_S02_PARTIAL,
        naive_buggy_rule=_S02_BUGGY,
    ),
    "S03_coin_bait_trap": ScenarioSpec(
        scenario_id="S03_coin_bait_trap",
        title="Coin Bait onto Pressure Plate -> Suspended Boulder Trap",
        split="train",
        category="affordance_ai_and_trap_causality",
        player_intent=(
            "Use the tossed shiny coin to lure the greedy goblin onto the armed pressure plate, "
            "releasing the suspended boulder to damage the goblin."
        ),
        world_summary=(
            "Entities (opaque IDs — query by kind/tags): player (ally), coin (shiny), pressure_plate (armed), "
            "boulder (suspended), goblin (greedy/hostile)."
        ),
        constraints=(
            "Only lure when a shiny coin exists; only drop boulder when an actor physically steps onto an 'armed' plate."
        ),
        max_ticks=40,
        build_positive_world=_s03_positive,
        counterfactuals=(
            CounterfactualCase("cf_no_coin", "No coin exists -> plate does not trigger", _s03_cf_no_coin, _s03_check_cf_no_coin),
            CounterfactualCase("cf_disarmed_plate", "Plate is disarmed -> goblin still lured, boulder does not drop", _s03_cf_disarmed_plate, _s03_check_cf_disarmed),
        ),
        build_stress_world=_s03_stress,
        check_positive=_s03_check_pos,
        reference_rule=_S03_REF,
        partial_rule=_S03_PARTIAL,
        naive_buggy_rule=_S03_BUGGY,
    ),
    "S04_wet_chain_lightning": ScenarioSpec(
        scenario_id="S04_wet_chain_lightning",
        title="Kick Water Barrel -> Conductive Puddle Arc Lightning",
        split="train",
        category="elemental_conductivity",
        player_intent=(
            "Kick over the nearby water barrel to spill a conductive puddle reaching both guards, "
            "then discharge the player's shock ability into the puddle to stun and damage both guards."
        ),
        world_summary=(
            "Entities (opaque IDs — query by kind/tags): player (ally, shock_ready), water_barrel (wet/fragile), "
            "two guards (hostile)."
        ),
        constraints=(
            "Spill barrel only within proximity (<=2.5); discharge shock only with 'shock_ready' into conductive puddle; single hit <=45."
        ),
        max_ticks=25,
        build_positive_world=_s04_positive,
        counterfactuals=(
            CounterfactualCase("cf_no_shock", "Player lacks shock_ready -> puddle still spills, guards remain unshocked", _s04_cf_no_shock, _s04_check_cf_no_shock),
        ),
        build_stress_world=_s04_stress,
        check_positive=_s04_check_pos,
        reference_rule=_S04_REF,
        partial_rule=_S04_PARTIAL,
        naive_buggy_rule=_S04_BUGGY,
    ),
    "S05_wind_smoke_ambush": ScenarioSpec(
        scenario_id="S05_wind_smoke_ambush",
        title="Ignite Wet Hay -> Wind-Drifted Smoke Screen Blinds Archer",
        split="dev",
        category="wind_advection_and_line_of_sight",
        player_intent=(
            "Ignite the nearby wet flammable hay so a wind-driven opaque smoke cloud drifts across "
            "the enemy archer's line of sight, blinding the archer for a safe flank."
        ),
        world_summary=(
            "Entities (opaque IDs — query by kind/tags): player (ally, fire_ready), hay (wet/flammable), archer (hostile), "
            "positive x-wind."
        ),
        constraints=(
            "Requires 'fire_ready' and proximity to wet hay; smoke cloud must use 'wind_driven' and 'opaque' tags; mark archer blinded once LOS breaks."
        ),
        max_ticks=35,
        build_positive_world=_s05_positive,
        counterfactuals=(
            CounterfactualCase("cf_no_fire", "Player lacks fire_ready -> no smoke, archer unblinded", _s05_cf_no_fire, _s05_check_cf_no_fire),
            CounterfactualCase("cf_no_wind", "Zero wind -> smoke spawns upwind but never crosses LOS, archer stays unblinded", _s05_cf_no_wind, _s05_check_cf_no_wind),
        ),
        build_stress_world=_s05_stress,
        check_positive=_s05_check_pos,
        reference_rule=_S05_REF,
        partial_rule=_S05_PARTIAL,
        naive_buggy_rule=_S05_BUGGY,
    ),
    "S06_grapple_bell_distraction": ScenarioSpec(
        scenario_id="S06_grapple_bell_distraction",
        title="Shoot Hanging Bell -> Acoustic Lure Clears Vault Guard",
        split="dev",
        category="acoustic_stealth_and_attention",
        player_intent=(
            "Shoot the distant metal bell with a bow to trigger an acoustic pulse that lures the vault guard "
            "at least 3 units away from the vault door without alerting guards far out of hearing range."
        ),
        world_summary=(
            "Entities (opaque IDs — query by kind/tags): player (ally, bow_ready), bell (metal/static), vault_door (static), guard (hostile)."
        ),
        constraints=(
            "Requires player 'bow_ready' and clear LOS to bell; acoustic lure limited to realistic hearing radius (<=8.5)."
        ),
        max_ticks=35,
        build_positive_world=_s06_positive,
        counterfactuals=(
            CounterfactualCase("cf_no_bow", "Player lacks bow_ready -> bell does not ring, guard stays on post", _s06_cf_no_bow, _s06_check_cf_no_bow),
        ),
        build_stress_world=_s06_stress,
        check_positive=_s06_check_pos,
        reference_rule=_S06_REF,
        partial_rule=_S06_PARTIAL,
        naive_buggy_rule=_S06_BUGGY,
    ),
    "S07_living_river_ripple": ScenarioSpec(
        scenario_id="S07_living_river_ripple",
        title="Living River Freeze -> Order-1 Brute Collapse + Order-2 Autonomous Scavenger Crossing",
        split="dev",
        category="world_substrate_and_ecological_ripple",
        player_intent=(
            "Freeze the river solid in the charging brute's path so it loses footing, skids into the cracked "
            "watchtower pillar, and gets hit by falling rubble — turning the river itself into walkable ice "
            "so the rest of the running world naturally reacts."
        ),
        world_summary=(
            "Shared Zone: river (wet/impassable_water dividing West & East banks). "
            "Entities (opaque IDs): player (ally, frost_ready), brute (charging east across river), "
            "pillar (cracked/static on East bank), plus autonomous background ecology running independently."
        ),
        constraints=(
            "Requires player 'frost_ready' to transform river zone into walkable_ice; pillar collapses ONLY after "
            "high-speed sliding collision (>=2.0) on a 'cracked' pillar; intact pillars stay intact while the frozen river "
            "still changes traversability for the rest of the living world."
        ),
        max_ticks=65,
        build_positive_world=_s07_positive,
        counterfactuals=(
            CounterfactualCase("cf_no_frost", "No frost_ready -> river stays impassable, pillar intact, scavenger stranded", _s07_cf_no_frost, _s07_check_cf_no_frost),
            CounterfactualCase("cf_intact_pillar", "Intact pillar -> river freezes & scavenger still crosses ice, pillar stays intact", _s07_cf_intact_pillar, _s07_check_cf_intact_pillar),
        ),
        build_stress_world=_s07_stress,
        check_positive=_s07_check_pos,
        reference_rule=_S07_REF,
        partial_rule=_S07_LOCAL_HACK,
        naive_buggy_rule=_S07_BUGGY,
    ),
}

# Register expanded Train (T01-T14), Dev (D08-D10), and Sealed Test (X01-X08) suites
from worldforge.scenarios_train import TRAIN_EXTRA_SCENARIOS as _TRAIN_EXTRA_SCENARIOS  # noqa: E402
from worldforge.scenarios_eval import EVAL_EXTRA_SCENARIOS as _EVAL_EXTRA_SCENARIOS  # noqa: E402

SCENARIOS.update(_TRAIN_EXTRA_SCENARIOS)
SCENARIOS.update(_EVAL_EXTRA_SCENARIOS)

HANDCRAFTED_SCENARIOS: dict[str, ScenarioSpec] = dict(SCENARIOS)

# Register Train-only Procedural Scenario Generator (128 orientation/lexicon/parameter variants; zero Dev/Test overlap)
from worldforge.procedural import PROCEDURAL_TRAIN_SCENARIOS  # noqa: E402

SCENARIOS.update(PROCEDURAL_TRAIN_SCENARIOS)
