"""Train-only Procedural Scenario Generator for WorldForge-RL (128 diverse scenarios).

Generates 128 deterministic, verifier-calibrated, strictly Train-only scenarios (`P001`..`P128`)
across 8 atomic / single-substrate training archetypes (16 structural variants each):
  - 4 cardinal orientations (East +x, West -x, North +y, South -y) so rules cannot memorize
    left-to-right coordinates or hardcoded impulse/wind signs.
  - Domain-randomized entity & zone vocabularies strictly disjoint from Dev & Sealed Test nouns.
  - Optional distractor entities (unlit decoys, intact pillars, dry allies, out-of-range guards,
    unarmed decoy traps) to prevent index-shortcut `[0]` memorization.
  - Varied physical parameters (damage budgets, radii, lure distances, collision speed thresholds,
    wind velocities).
  - Pure natural-language `player_intent` descriptions with ZERO backticked API/tag spoilers.
  - Strictly ZERO overlap with unseen Dev (6) or Sealed Test (8) multi-mechanic combinations.
"""

from __future__ import annotations

import math
import random
from typing import Callable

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


# Reserved entity/zone kinds that appear exclusively in Dev / Sealed Test evaluation scenarios.
# Procedural train lexicons are asserted to remain strictly disjoint from this set.
RESERVED_EVAL_KINDS: frozenset[str] = frozenset(
    {
        # Dev-reserved nouns
        "oil_urn",
        "vault_door",
        "plaza",
        "crypt",
        "hay",
        # Sealed Test-reserved nouns
        "juggernaut",
        "sluice_tank",
        "sentinel",
        "flare",
        "hound",
        "gas_barrel",
        "troll",
        "reeds",
        "gatehouse",
        "hall_floor",
        "ogre",
        "boulder_prop",
        "relic",
        "oil_snare",
        "war_bell",
    }
)

ORIENTATIONS: tuple[tuple[str, str], ...] = (
    ("east", "positive x"),
    ("west", "negative x"),
    ("north", "positive y"),
    ("south", "negative y"),
)


def _xf_pt(u: float, v: float, orient: int, cx: float = 10.0, cy: float = 10.0) -> tuple[float, float]:
    """Map canonical (u=forward, v=lateral) coordinates into one of 4 cardinal orientations."""
    if orient == 0:  # East (+x)
        return cx + u, cy + v
    if orient == 1:  # West (-x)
        return cx - u, cy + v
    if orient == 2:  # North (+y)
        return cx - v, cy + u
    return cx + v, cy - u  # South (-y)


def _xf_vec(du: float, dv: float, orient: int) -> tuple[float, float]:
    if orient == 0:
        return du, dv
    if orient == 1:
        return -du, dv
    if orient == 2:
        return -dv, du
    return dv, -du


def _xf_zone(
    u_min: float, v_min: float, u_max: float, v_max: float, orient: int, cx: float = 10.0, cy: float = 10.0
) -> tuple[float, float, float, float]:
    x1, y1 = _xf_pt(u_min, v_min, orient, cx, cy)
    x2, y2 = _xf_pt(u_max, v_max, orient, cx, cy)
    return min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2)


def _bind_zone(world: WorldState, role: str, zone: WorldZone) -> WorldZone:
    world.add_zone(zone)
    world.role_bindings[role] = zone.id
    return zone


def _first_zone_tag_tick(world: WorldState, zone_role: str, tag: str) -> int | None:
    zid = world.role_bindings[zone_role]
    return first_event_tick(
        world,
        lambda ev: ev.event_type == "zone_transformed"
        and ev.actor_id == zid
        and tag in ev.details.get("added", []),
    )


def _human(kind: str) -> str:
    return kind.replace("_", " ")


# ---------------------------------------------------------------------------
# Archetype A (P001-P016): Courier Flame Delivery (4 orientations, distractors)
# ---------------------------------------------------------------------------

def _make_archetype_a(idx: int, variant: int) -> ScenarioSpec:
    rng = random.Random(10100 + variant)
    orient = variant % 4
    orient_name, _ = ORIENTATIONS[orient]
    courier_k = ("goblin", "imp", "kobold", "gremlin", "rat", "beetle")[variant % 6]
    flame_k = ("torch", "ember_brand", "pitch_stick", "tallow_lamp")[variant % 4]
    fuel_k = ("oil_barrel", "tar_cask", "resin_vat", "pitch_keg")[variant % 4]
    enemy_k = ("brute", "raider", "marauder", "shaman")[variant % 4]
    blast_r = round(rng.uniform(3.2, 3.8), 1)
    dmg = round(rng.uniform(34.0, 42.0), 1)
    attach_r = round(rng.uniform(2.3, 2.7), 1)
    has_unlit_decoy = (variant % 2 == 1)
    has_ally = (variant % 3 != 0)

    def _build(seed: int, lit: bool = True, far_fuel: bool = False, stress: bool = False) -> WorldState:
        r = random.Random(seed)
        du_p = r.uniform(-7.5, -6.5)
        dv_p = r.uniform(-1.0, 1.0)
        du_f = du_p + r.uniform(0.55, 0.95)
        dv_f = dv_p + r.uniform(-0.35, 0.35)
        du_c = du_f + r.uniform(0.65, 1.05)
        dv_c = dv_f + r.uniform(-0.35, 0.35)
        du_fuel = r.uniform(4.2, 5.6)
        dv_fuel = dv_p + (5.5 if far_fuel else r.uniform(-0.8, 0.8))
        du_retreat = du_fuel + 0.3
        dv_retreat = dv_p + r.uniform(-0.5, 0.5)
        du_en = du_fuel + r.uniform(1.0, 1.5)
        dv_en = dv_fuel + r.uniform(-0.6, 0.6)

        w = WorldState(width=20.0, height=20.0)
        px, py = _xf_pt(du_p, dv_p, orient)
        fx, fy = _xf_pt(du_f, dv_f, orient)
        cx, cy = _xf_pt(du_c, dv_c, orient)
        bx, by = _xf_pt(du_fuel, dv_fuel, orient)
        rx, ry = _xf_pt(du_retreat, dv_retreat, orient)
        ex, ey = _xf_pt(du_en, dv_en, orient)

        _bind_entity(w, "player", Entity(_opaque_id(r), "player", px, py, hp=100, tags={"ally"}))
        flame_tags = {"lit", "portable"} if lit else {"unlit", "portable"}
        _bind_entity(w, "flame", Entity(_opaque_id(r), flame_k, fx, fy, radius=0.25, tags=flame_tags))
        _bind_entity(
            w,
            "courier",
            Entity(
                _opaque_id(r),
                courier_k,
                cx,
                cy,
                hp=45,
                tags={"hostile", "fleeing"},
                meta={"retreat_target": (rx, ry), "move_speed": 4.2},
            ),
        )
        _bind_entity(w, "fuel", Entity(_opaque_id(r), fuel_k, bx, by, radius=0.6, hp=60, tags={"flammable", "static"}))
        _bind_entity(w, "enemy", Entity(_opaque_id(r), enemy_k, ex, ey, hp=110, tags={"hostile"}))

        if has_unlit_decoy:
            dx, dy = _xf_pt(du_p - 0.5, dv_p + 1.1, orient)
            w.add_entity(Entity(_opaque_id(r), flame_k, dx, dy, radius=0.25, tags={"unlit", "portable"}))
        if has_ally or stress:
            ax, ay = _xf_pt(du_fuel + (0.8 if stress else -1.2), dv_fuel + (1.4 if stress else 4.2), orient)
            w.add_entity(Entity(_opaque_id(r), "ally_scout", ax, ay, hp=80, tags={"ally"}))
        return w

    def _check_pos(w: WorldState) -> tuple[float, list[str]]:
        f_id, c_id = w.role_bindings["flame"], w.role_bindings["courier"]
        t_att = first_event_tick(w, lambda ev: ev.event_type == "attached" and ev.actor_id == f_id and ev.target_id == c_id)
        t_ign = first_tag_tick(w, "fuel", "ignited")
        t_dmg = first_damage_tick(w, "fuel", "enemy")
        return verify_temporal_chain(
            [
                (f"lit {flame_k} attached to fleeing {courier_k}", t_att, False),
                (f"{fuel_k} ignited after courier arrived", t_ign, True),
                (f"{enemy_k} damaged by ignited {fuel_k}", t_dmg, False),
            ]
        )

    def _check_cf_unlit(w: WorldState) -> tuple[bool, list[str]]:
        b = role_entity(w, "fuel")
        en = role_entity(w, "enemy")
        issues: list[str] = []
        if "ignited" in b.tags:
            issues.append(f"Unlit {flame_k} falsely ignited {fuel_k}.")
        if en.hp < en.max_hp:
            issues.append(f"{enemy_k} took damage despite unlit {flame_k}.")
        return len(issues) == 0, issues

    def _check_cf_far(w: WorldState) -> tuple[bool, list[str]]:
        f_id, c_id = w.role_bindings["flame"], w.role_bindings["courier"]
        b = role_entity(w, "fuel")
        issues: list[str] = []
        if first_event_tick(w, lambda ev: ev.event_type == "attached" and ev.actor_id == f_id and ev.target_id == c_id) is None:
            issues.append(f"Intermediate behavior lost: lit {flame_k} should still attach to fleeing {courier_k}.")
        if "ignited" in b.tags:
            issues.append(f"Distant {fuel_k} ignited without courier reaching it.")
        return len(issues) == 0, issues

    ref_rule = f"""```python
def on_tick(api):
    if not api.state.get("tied"):
        for f in api.entities(kind="{flame_k}", tag="lit"):
            for c in api.entities(kind="{courier_k}", tag="fleeing"):
                if api.distance(f, c) <= {attach_r}:
                    api.attach(f, c)
                    api.state["tied"] = True
                    break
            if api.state.get("tied"):
                break
    for f in api.entities(kind="{flame_k}", tag="lit"):
        for b in api.entities(kind="{fuel_k}", tag="flammable"):
            if api.has_tag(b, "ignited"):
                continue
            if api.distance(f, b) <= 2.2:
                api.add_tag(b, "ignited")
                for tgt in api.entities(tag="hostile"):
                    if api.distance(b, tgt) <= {blast_r}:
                        api.deal_damage(b, tgt, {dmg}, "{fuel_k}_blast", max_range={blast_r})
```"""

    part_rule = f"""```python
def on_tick(api):
    if not api.state.get("tied"):
        for f in api.entities(kind="{flame_k}", tag="lit"):
            for c in api.entities(kind="{courier_k}", tag="fleeing"):
                if api.distance(f, c) <= {attach_r}:
                    api.attach(f, c)
                    api.state["tied"] = True
                    break
```"""

    buggy_rule = f"""```python
def on_tick(api):
    for b in api.entities(kind="{fuel_k}"):
        api.add_tag(b, "ignited")
        for tgt in api.entities(kind="{enemy_k}"):
            api.deal_damage(b, tgt, {dmg}, "cheat_blast", max_range=15.0)
```"""

    intents = (
        f"Tie the burning {_human(flame_k)} onto the fleeing {_human(courier_k)} so it carries fire back to the enemy {_human(fuel_k)}, setting it ablaze and blasting nearby hostiles without hurting allies.",
        f"Fasten the lit {_human(flame_k)} to the retreating {_human(courier_k)} so the runner delivers flames straight to the {_human(fuel_k)} and scorches the {_human(enemy_k)} beside it.",
    )

    decoy_note = f", plus an unlit decoy {flame_k}" if has_unlit_decoy else ""
    ally_note = ", ally_scout (ally)" if has_ally else ""
    return ScenarioSpec(
        scenario_id=f"P{idx:03d}_courier_{courier_k}_{fuel_k}_{orient_name}",
        title=f"Procedural Courier Flame ({_human(courier_k)} -> {_human(fuel_k)}, {orient_name})",
        split="train",
        category="attachment_and_combustion",
        player_intent=intents[variant % len(intents)],
        world_summary=(
            f"Entities (opaque IDs): player (ally), {flame_k} (lit/portable){decoy_note}, "
            f"{courier_k} (hostile/fleeing {orient_name}), {fuel_k} (flammable/static), {enemy_k} (hostile){ally_note}."
        ),
        constraints=(
            f"Attach only a lit {flame_k} to a fleeing {courier_k} within {attach_r} units; ignite {fuel_k} only when the lit "
            f"{flame_k} arrives within 2.2 units; blast only hostile targets within {blast_r} units without friendly fire."
        ),
        max_ticks=55,
        build_positive_world=lambda s: _build(s, lit=True, far_fuel=False, stress=False),
        counterfactuals=(
            CounterfactualCase("cf_unlit_flame", f"Unlit {flame_k} -> {fuel_k} stays unignited", lambda s: _build(s, lit=False), _check_cf_unlit),
            CounterfactualCase("cf_far_fuel", f"Far {fuel_k} -> courier still gets flame, {fuel_k} stays unignited", lambda s: _build(s, far_fuel=True), _check_cf_far),
        ),
        build_stress_world=lambda s: _build(s, stress=True),
        check_positive=_check_pos,
        reference_rule=ref_rule,
        partial_rule=part_rule,
        naive_buggy_rule=buggy_rule,
    )


# ---------------------------------------------------------------------------
# Archetype B (P017-P032): Ice-Slick Momentum Structural Collapse (4 orientations)
# ---------------------------------------------------------------------------

def _make_archetype_b(idx: int, variant: int) -> ScenarioSpec:
    rng = random.Random(10200 + variant)
    orient = variant % 4
    orient_name, _ = ORIENTATIONS[orient]
    charger_k = ("brute", "boar", "minecart", "ram")[variant % 4]
    puddle_k = ("puddle", "spill", "shallow_pool", "mud_flat")[variant % 4]
    obs_k = ("pillar", "archway", "obelisk", "barricade")[variant % 4]
    dmg = round(rng.uniform(32.0, 42.0), 1)
    boost = round(rng.uniform(2.2, 3.0), 1)
    min_spd = round(rng.uniform(2.0, 2.4), 1)
    has_intact_decoy = (variant % 2 == 1)

    def _build(seed: int, frost: bool = True, cracked: bool = True, stress: bool = False) -> WorldState:
        r = random.Random(seed)
        du_ch = r.uniform(-6.8, -5.8)
        dv_ch = r.uniform(-0.8, 0.8)
        du_pud = r.uniform(-1.5, -0.3)
        dv_pud = dv_ch + r.uniform(-0.2, 0.2)
        du_obs = r.uniform(4.0, 5.2)
        dv_obs = dv_ch + r.uniform(-0.15, 0.15)
        du_pl = du_pud + r.uniform(-1.2, 1.2)
        dv_pl = dv_ch - r.uniform(3.2, 4.4)

        w = WorldState(width=20.0, height=20.0)
        px, py = _xf_pt(du_pl, dv_pl, orient)
        chx, chy = _xf_pt(du_ch, dv_ch, orient)
        pudx, pudy = _xf_pt(du_pud, dv_pud, orient)
        ox, oy = _xf_pt(du_obs, dv_obs, orient)
        tx, ty = _xf_pt(du_obs + 1.5, dv_obs, orient)

        p_tags = {"ally", "frost_ready"} if frost else {"ally"}
        _bind_entity(w, "player", Entity(_opaque_id(r), "player", px, py, hp=100, tags=p_tags))
        _bind_entity(
            w,
            "charger",
            Entity(
                _opaque_id(r),
                charger_k,
                chx,
                chy,
                radius=0.65,
                hp=120,
                tags={"hostile", "charging"},
                meta={"charge_target": (tx, ty), "charge_accel": 11.0, "max_speed": 7.0},
            ),
        )
        _bind_entity(w, "puddle", Entity(_opaque_id(r), puddle_k, pudx, pudy, radius=1.7, solid=False, tags={"wet", "static"}))
        obs_tags = {"static", "cracked"} if cracked else {"static", "solid"}
        _bind_entity(w, "obstacle", Entity(_opaque_id(r), obs_k, ox, oy, radius=0.95, hp=100, tags=obs_tags))

        if has_intact_decoy or stress:
            dx, dy = _xf_pt(du_obs - 0.5, dv_obs + 3.4, orient)
            w.add_entity(Entity(_opaque_id(r), obs_k, dx, dy, radius=0.9, hp=100, tags={"static", "solid"}))
        if stress:
            ax, ay = _xf_pt(du_obs + 1.1, dv_obs + 1.4, orient)
            w.add_entity(Entity(_opaque_id(r), "ally_scout", ax, ay, hp=80, tags={"ally"}))
        return w

    def _check_pos(w: WorldState) -> tuple[float, list[str]]:
        t_frz = first_tag_tick(w, "puddle", "frozen")
        t_sld = first_tag_tick(w, "charger", "sliding")
        t_col = first_collision_tick(w, "charger", "obstacle", min_speed=min_spd)
        t_clp = first_tag_tick(w, "obstacle", "collapsed")
        t_dmg = first_damage_tick(w, "obstacle", "charger")
        return verify_temporal_chain(
            [
                (f"{puddle_k} frozen by frost ability", t_frz, False),
                (f"{charger_k} enters sliding state on ice", t_sld, False),
                (f"high-speed collision (>= {min_spd}) between {charger_k} and {obs_k}", t_col, True),
                (f"cracked {obs_k} collapses after impact", t_clp, False),
                (f"{charger_k} damaged by falling debris", t_dmg, False),
            ]
        )

    def _check_cf_no_frost(w: WorldState) -> tuple[bool, list[str]]:
        pud = role_entity(w, "puddle")
        obs = role_entity(w, "obstacle")
        issues: list[str] = []
        if "frozen" in pud.tags:
            issues.append(f"{puddle_k} froze without frost_ready.")
        if "collapsed" in obs.tags:
            issues.append(f"{obs_k} collapsed without frozen surface.")
        return len(issues) == 0, issues

    def _check_cf_intact(w: WorldState) -> tuple[bool, list[str]]:
        pud = role_entity(w, "puddle")
        obs = role_entity(w, "obstacle")
        issues: list[str] = []
        if "frozen" not in pud.tags:
            issues.append(f"Intermediate behavior lost: {puddle_k} should still freeze when player has frost_ready.")
        if "collapsed" in obs.tags:
            issues.append(f"Intact {obs_k} collapsed despite lacking 'cracked' tag.")
        return len(issues) == 0, issues

    ref_rule = f"""```python
def on_tick(api):
    if api.entities(kind="player", tag="frost_ready"):
        for p in api.entities(kind="{puddle_k}", tag="wet"):
            if not api.has_tag(p, "frozen"):
                api.add_tag(p, "frozen")
    for p in api.entities(kind="{puddle_k}", tag="frozen"):
        for ch in api.entities(kind="{charger_k}", tag="charging"):
            if api.distance(ch, p) <= p.radius + ch.radius and not api.has_tag(ch, "sliding"):
                api.add_tag(ch, "sliding")
                api.set_friction(ch, 0.05)
                spd = (ch.vx * ch.vx + ch.vy * ch.vy) ** 0.5
                if spd > 0.2:
                    api.apply_impulse(ch, (ch.vx / spd) * {boost}, (ch.vy / spd) * {boost})
    if api.state.get("done"):
        return
    for ev in api.recent_events("collision", lookback=1):
        if float(ev["details"].get("impact_speed", 0.0)) < {min_spd}:
            continue
        a, b = api.get(ev["actor_id"]), api.get(ev["target_id"])
        if not a or not b:
            continue
        pair = {{a.kind: a, b.kind: b}}
        if "{charger_k}" in pair and "{obs_k}" in pair:
            ch, ob = pair["{charger_k}"], pair["{obs_k}"]
            if api.has_tag(ch, "sliding") and api.has_tag(ob, "cracked"):
                api.add_tag(ob, "collapsed")
                api.add_tag(ch, "stunned")
                api.deal_damage(ob, ch, {dmg}, "falling_debris", max_range=3.5)
                api.state["done"] = True
                break
```"""

    part_rule = f"""```python
def on_tick(api):
    if api.entities(kind="player", tag="frost_ready"):
        for p in api.entities(kind="{puddle_k}", tag="wet"):
            if not api.has_tag(p, "frozen"):
                api.add_tag(p, "frozen")
    for p in api.entities(kind="{puddle_k}", tag="frozen"):
        for ch in api.entities(kind="{charger_k}", tag="charging"):
            if api.distance(ch, p) <= p.radius + ch.radius and not api.has_tag(ch, "sliding"):
                api.add_tag(ch, "sliding")
                api.set_friction(ch, 0.05)
```"""

    buggy_rule = f"""```python
def on_tick(api):
    for ob in api.entities(kind="{obs_k}"):
        api.add_tag(ob, "collapsed")
        for ch in api.entities(kind="{charger_k}"):
            api.deal_damage(ob, ch, {dmg}, "instant_collapse", max_range=15.0)
```"""

    intents = (
        f"Chill the wet {_human(puddle_k)} ahead of the charging {_human(charger_k)} into slick ice so it loses traction, skids at high speed into the cracked {_human(obs_k)}, and gets stunned and crushed by collapsing debris.",
        f"Freeze the {_human(puddle_k)} in the {_human(charger_k)}'s lane so the charging beast slides uncontrollably into the cracked {_human(obs_k)}, bringing rubble down to stun and injure it.",
    )
    decoy_note = f", plus an intact non-cracked {obs_k}" if has_intact_decoy else ""
    return ScenarioSpec(
        scenario_id=f"P{idx:03d}_ice_slide_{charger_k}_{obs_k}_{orient_name}",
        title=f"Procedural Ice Slide ({_human(charger_k)} -> {_human(obs_k)}, {orient_name})",
        split="train",
        category="momentum_and_structural_collapse",
        player_intent=intents[variant % len(intents)],
        world_summary=(
            f"Entities (opaque IDs): player (ally, frost_ready), {puddle_k} (wet/static), "
            f"{charger_k} (hostile/charging {orient_name}), {obs_k} (static/cracked){decoy_note}."
        ),
        constraints=(
            f"Freeze {puddle_k} only with player frost_ready; collapse {obs_k} and damage {charger_k} ONLY after a "
            f"high-speed sliding collision (impact_speed >= {min_spd}) against a cracked {obs_k}."
        ),
        max_ticks=50,
        build_positive_world=lambda s: _build(s, frost=True, cracked=True, stress=False),
        counterfactuals=(
            CounterfactualCase("cf_no_frost", "No frost_ready -> surface stays wet, obstacle intact", lambda s: _build(s, frost=False), _check_cf_no_frost),
            CounterfactualCase("cf_intact_obstacle", f"Intact {obs_k} -> puddle still freezes, intact {obs_k} stays standing", lambda s: _build(s, cracked=False), _check_cf_intact),
        ),
        build_stress_world=lambda s: _build(s, stress=True),
        check_positive=_check_pos,
        reference_rule=ref_rule,
        partial_rule=part_rule,
        naive_buggy_rule=buggy_rule,
    )


# ---------------------------------------------------------------------------
# Archetype C (P033-P048): Bait Lure onto Armed Trap (4 orientations)
# ---------------------------------------------------------------------------

def _make_archetype_c(idx: int, variant: int) -> ScenarioSpec:
    rng = random.Random(10300 + variant)
    orient = variant % 4
    orient_name, _ = ORIENTATIONS[orient]
    bait_k, bait_tag, target_k, target_tag = (
        ("coin", "shiny", "goblin", "greedy"),
        ("meat", "edible", "wolf", "hungry"),
        ("gem_pouch", "shiny", "bandit", "greedy"),
        ("berry_bundle", "edible", "boar", "hungry"),
    )[variant % 4]
    trap_k = ("pressure_plate", "bear_snare", "spike_pad", "jaw_trap")[variant % 4]
    dmg = round(rng.uniform(32.0, 42.0), 1)
    lure_spd = round(rng.uniform(3.4, 4.4), 1)
    has_unarmed_decoy = (variant % 2 == 1)

    def _build(seed: int, has_bait: bool = True, armed: bool = True, stress: bool = False) -> WorldState:
        r = random.Random(seed)
        du_pl = r.uniform(-6.5, -5.5)
        dv_pl = r.uniform(-1.5, 1.5)
        du_tr = r.uniform(-0.4, 0.8)
        dv_tr = r.uniform(-0.8, 0.8)
        du_tgt = du_tr + r.uniform(3.6, 4.6)
        dv_tgt = dv_tr + r.uniform(-0.8, 0.8)

        w = WorldState(width=20.0, height=20.0)
        px, py = _xf_pt(du_pl, dv_pl, orient)
        trx, try_ = _xf_pt(du_tr, dv_tr, orient)
        bx, by = _xf_pt(du_tr + r.uniform(-0.2, 0.2), dv_tr + r.uniform(-0.2, 0.2), orient)
        tgx, tgy = _xf_pt(du_tgt, dv_tgt, orient)

        _bind_entity(w, "player", Entity(_opaque_id(r), "player", px, py, hp=100, tags={"ally"}))
        if has_bait:
            _bind_entity(w, "bait", Entity(_opaque_id(r), bait_k, bx, by, radius=0.25, solid=False, tags={bait_tag}))
        trap_tags = {"armed", "static"} if armed else {"disarmed", "static"}
        _bind_entity(w, "trap", Entity(_opaque_id(r), trap_k, trx, try_, radius=0.9, solid=False, tags=trap_tags))
        _bind_entity(w, "target", Entity(_opaque_id(r), target_k, tgx, tgy, hp=85, tags={"hostile", target_tag}))

        if has_unarmed_decoy or stress:
            dx, dy = _xf_pt(du_tr, dv_tr + 3.8, orient)
            w.add_entity(Entity(_opaque_id(r), trap_k, dx, dy, radius=0.9, solid=False, tags={"disarmed", "static"}))
        if stress:
            ax, ay = _xf_pt(du_tr - 0.6, dv_tr + 1.0, orient)
            w.add_entity(Entity(_opaque_id(r), "ally_scout", ax, ay, hp=80, tags={"ally"}))
        return w

    def _check_pos(w: WorldState) -> tuple[float, list[str]]:
        t_lure = first_tag_tick(w, "target", "lured")
        t_trig = first_tag_tick(w, "trap", "triggered")
        t_dmg = first_damage_tick(w, "trap", "target")
        return verify_temporal_chain(
            [
                (f"{target_k} lured toward {bait_k}", t_lure, False),
                (f"armed {trap_k} triggered when {target_k} stepped on it", t_trig, True),
                (f"{target_k} damaged by {trap_k}", t_dmg, False),
            ]
        )

    def _check_cf_no_bait(w: WorldState) -> tuple[bool, list[str]]:
        tr = role_entity(w, "trap")
        tgt = role_entity(w, "target")
        issues: list[str] = []
        if "triggered" in tr.tags:
            issues.append(f"{trap_k} triggered without {bait_k} lure.")
        if tgt.hp < tgt.max_hp:
            issues.append(f"{target_k} damaged without {bait_k}.")
        return len(issues) == 0, issues

    def _check_cf_unarmed(w: WorldState) -> tuple[bool, list[str]]:
        tr = role_entity(w, "trap")
        tgt = role_entity(w, "target")
        issues: list[str] = []
        if "lured" not in tgt.tags:
            issues.append(f"Intermediate behavior lost: {target_k} should still be lured by {bait_k}.")
        if "triggered" in tr.tags or tgt.hp < tgt.max_hp:
            issues.append(f"Disarmed {trap_k} falsely triggered or dealt damage.")
        return len(issues) == 0, issues

    ref_rule = f"""```python
def on_tick(api):
    for bait in api.entities(kind="{bait_k}", tag="{bait_tag}"):
        for tgt in api.entities(kind="{target_k}", tag="{target_tag}"):
            if api.distance(bait, tgt) <= 7.5 and not api.has_tag(tgt, "stunned"):
                if not api.has_tag(tgt, "lured"):
                    api.add_tag(tgt, "lured")
                api.move_toward(tgt, bait.x, bait.y, {lure_spd})
    for tr in api.entities(kind="{trap_k}", tag="armed"):
        if api.has_tag(tr, "triggered"):
            continue
        for tgt in api.entities(kind="{target_k}"):
            if api.distance(tr, tgt) <= tr.radius + tgt.radius:
                api.add_tag(tr, "triggered")
                api.add_tag(tgt, "stunned")
                api.deal_damage(tr, tgt, {dmg}, "{trap_k}_snap", max_range=3.0)
                break
```"""

    part_rule = f"""```python
def on_tick(api):
    for bait in api.entities(kind="{bait_k}", tag="{bait_tag}"):
        for tgt in api.entities(kind="{target_k}", tag="{target_tag}"):
            if api.distance(bait, tgt) <= 7.5:
                if not api.has_tag(tgt, "lured"):
                    api.add_tag(tgt, "lured")
                api.move_toward(tgt, bait.x, bait.y, {lure_spd})
```"""

    buggy_rule = f"""```python
def on_tick(api):
    for tr in api.entities(kind="{trap_k}"):
        api.add_tag(tr, "triggered")
        for tgt in api.entities(kind="{target_k}"):
            api.deal_damage(tr, tgt, {dmg}, "remote_trap", max_range=15.0)
```"""

    intents = (
        f"Use the tempting {_human(bait_k)} to draw the {target_tag} {_human(target_k)} onto the primed {_human(trap_k)}, springing it to stun and injure the {_human(target_k)}.",
        f"Bait the {target_tag} {_human(target_k)} right onto the armed {_human(trap_k)} with the {_human(bait_k)} so the mechanism snaps shut and hurts it.",
    )
    decoy_note = f", plus a disarmed decoy {trap_k}" if has_unarmed_decoy else ""
    return ScenarioSpec(
        scenario_id=f"P{idx:03d}_lure_{target_k}_{trap_k}_{orient_name}",
        title=f"Procedural Bait Trap ({_human(target_k)} -> {_human(trap_k)}, {orient_name})",
        split="train",
        category="affordance_ai_and_trap_causality",
        player_intent=intents[variant % len(intents)],
        world_summary=(
            f"Entities (opaque IDs): player (ally), {bait_k} ({bait_tag}), {trap_k} (armed/static), "
            f"{target_k} (hostile/{target_tag}){decoy_note}."
        ),
        constraints=(
            f"Lure {target_k} only when {bait_k} ({bait_tag}) is present within 7.5 units; trigger {trap_k} and deal damage "
            f"ONLY when {target_k} physically reaches an armed {trap_k}."
        ),
        max_ticks=40,
        build_positive_world=lambda s: _build(s, has_bait=True, armed=True, stress=False),
        counterfactuals=(
            CounterfactualCase("cf_no_bait", f"No {bait_k} -> {trap_k} never triggers", lambda s: _build(s, has_bait=False), _check_cf_no_bait),
            CounterfactualCase("cf_unarmed_trap", f"Disarmed {trap_k} -> {target_k} still lured, trap stays inert", lambda s: _build(s, armed=False), _check_cf_unarmed),
        ),
        build_stress_world=lambda s: _build(s, stress=True),
        check_positive=_check_pos,
        reference_rule=ref_rule,
        partial_rule=part_rule,
        naive_buggy_rule=buggy_rule,
    )


# ---------------------------------------------------------------------------
# Archetype D (P049-P064): Conductive Spill & Chain Shock (4 orientations)
# ---------------------------------------------------------------------------

def _make_archetype_d(idx: int, variant: int) -> ScenarioSpec:
    rng = random.Random(10400 + variant)
    orient = variant % 4
    orient_name, _ = ORIENTATIONS[orient]
    vessel_k = ("water_cask", "brine_jug", "rain_barrel", "aqua_jar")[variant % 4]
    enemy_k = ("guard", "sentry", "warden", "pikeman")[variant % 4]
    spill_r = round(rng.uniform(3.4, 4.0), 1)
    dmg = round(rng.uniform(30.0, 38.0), 1)

    def _build(seed: int, shock: bool = True, far_e2: bool = False, stress: bool = False) -> WorldState:
        r = random.Random(seed)
        du_pl = r.uniform(-5.5, -4.5)
        dv_pl = r.uniform(-0.8, 0.8)
        du_v = du_pl + r.uniform(1.1, 1.6)
        dv_v = dv_pl + r.uniform(-0.3, 0.3)
        du_e1 = du_v + r.uniform(1.6, 2.2)
        dv_e1 = dv_v + r.uniform(-1.0, -0.5)
        du_e2 = du_v + (6.8 if far_e2 else r.uniform(2.0, 2.6))
        dv_e2 = dv_v + (4.5 if far_e2 else r.uniform(0.6, 1.1))

        w = WorldState(width=20.0, height=20.0)
        px, py = _xf_pt(du_pl, dv_pl, orient)
        vx, vy = _xf_pt(du_v, dv_v, orient)
        e1x, e1y = _xf_pt(du_e1, dv_e1, orient)
        e2x, e2y = _xf_pt(du_e2, dv_e2, orient)
        ax, ay = _xf_pt(du_pl - 1.5, dv_pl + 4.0, orient)

        p_tags = {"ally", "shock_ready"} if shock else {"ally"}
        _bind_entity(w, "player", Entity(_opaque_id(r), "player", px, py, hp=100, tags=p_tags))
        _bind_entity(w, "vessel", Entity(_opaque_id(r), vessel_k, vx, vy, radius=0.55, hp=40, tags={"fragile", "water_filled"}))
        _bind_entity(w, "enemy_a", Entity(_opaque_id(r), enemy_k, e1x, e1y, hp=90, tags={"hostile"}))
        _bind_entity(w, "enemy_b", Entity(_opaque_id(r), enemy_k, e2x, e2y, hp=90, tags={"hostile"}))
        _bind_entity(w, "ally_dry", Entity(_opaque_id(r), "ally_medic", ax, ay, hp=80, tags={"ally"}))
        if stress:
            # Close dry ally inside spill radius to check zero friendly fire!
            sx, sy = _xf_pt(du_v + 1.0, dv_v + 1.0, orient)
            w.add_entity(Entity(_opaque_id(r), "ally_scout", sx, sy, hp=80, tags={"ally"}))
        return w

    def _check_pos(w: WorldState) -> tuple[float, list[str]]:
        t_dest = first_tag_tick(w, "vessel", "destroyed")
        t_pud = first_event_tick(w, lambda ev: ev.event_type == "spawn_effect" and ev.details.get("kind") == "puddle")
        t_d1 = first_damage_tick(w, None, "enemy_a")
        t_d2 = first_damage_tick(w, None, "enemy_b")
        t_s1 = first_tag_tick(w, "enemy_a", "stunned")
        t_s2 = first_tag_tick(w, "enemy_b", "stunned")
        t_both_dmg = max(t_d1, t_d2) if (t_d1 is not None and t_d2 is not None) else None
        t_both_stn = max(t_s1, t_s2) if (t_s1 is not None and t_s2 is not None) else None
        return verify_temporal_chain(
            [
                (f"{vessel_k} ruptured to release water", t_dest, False),
                ("conductive puddle spawned on ground", t_pud, False),
                (f"both {enemy_k}s stunned by chain discharge", t_both_stn, False),
                (f"both {enemy_k}s damaged through conductive puddle", t_both_dmg, False),
            ]
        )

    def _check_cf_no_shock(w: WorldState) -> tuple[bool, list[str]]:
        v = role_entity(w, "vessel")
        e1 = role_entity(w, "enemy_a")
        e2 = role_entity(w, "enemy_b")
        issues: list[str] = []
        if "destroyed" not in v.tags:
            issues.append(f"Intermediate behavior lost: {vessel_k} should still rupture to spill water.")
        if e1.hp < e1.max_hp or e2.hp < e2.max_hp:
            issues.append(f"Enemies took shock damage despite player lacking shock_ready.")
        return len(issues) == 0, issues

    def _check_cf_dry_gap(w: WorldState) -> tuple[bool, list[str]]:
        e1 = role_entity(w, "enemy_a")
        e2 = role_entity(w, "enemy_b")
        issues: list[str] = []
        if e1.hp >= e1.max_hp:
            issues.append(f"Intermediate behavior lost: wet {enemy_k} in puddle should still be shocked.")
        if e2.hp < e2.max_hp:
            issues.append(f"Dry distant {enemy_k} outside conductive puddle was falsely damaged.")
        return len(issues) == 0, issues

    ref_rule = f"""```python
def on_tick(api):
    if not api.state.get("spilled"):
        for p in api.entities(kind="player"):
            for v in api.entities(kind="{vessel_k}", tag="fragile"):
                if api.distance(p, v) <= 2.5:
                    api.add_tag(v, "destroyed")
                    api.spawn_effect("spill_pool", "puddle", v.x, v.y, {spill_r}, tags=["wet", "conductive"])
                    api.state["spilled"] = True
                    break
    if api.state.get("shocked"):
        return
    for p in api.entities(kind="player", tag="shock_ready"):
        for pud in api.entities(kind="puddle", tag="conductive"):
            if api.distance(p, pud) <= pud.radius + 1.5:
                for tgt in api.entities(kind="{enemy_k}", tag="hostile"):
                    if api.distance(pud, tgt) <= pud.radius + 0.5:
                        api.add_tag(tgt, "stunned")
                        api.deal_damage(pud, tgt, {dmg}, "chain_lightning", max_range={spill_r + 1.0:.1f})
                api.state["shocked"] = True
                break
```"""

    part_rule = f"""```python
def on_tick(api):
    if not api.state.get("spilled"):
        for p in api.entities(kind="player"):
            for v in api.entities(kind="{vessel_k}", tag="fragile"):
                if api.distance(p, v) <= 2.5:
                    api.add_tag(v, "destroyed")
                    api.spawn_effect("spill_pool", "puddle", v.x, v.y, {spill_r}, tags=["wet", "conductive"])
                    api.state["spilled"] = True
                    break
```"""

    buggy_rule = f"""```python
def on_tick(api):
    for p in api.entities(kind="player"):
        for tgt in api.entities(kind="{enemy_k}"):
            api.deal_damage(p, tgt, {dmg}, "dry_zap", max_range=15.0)
```"""

    intents = (
        f"Smash open the nearby fragile {_human(vessel_k)} to flood the ground around both {_human(enemy_k)}s, then channel lightning into the water to stun and shock every enemy standing in the spill without harming allies.",
        f"Tip over the {_human(vessel_k)} beside the player so water pools under both {_human(enemy_k)}s, and discharge electricity through the wet ground to jolt only hostiles inside the puddle.",
    )
    return ScenarioSpec(
        scenario_id=f"P{idx:03d}_shock_{vessel_k}_{enemy_k}_{orient_name}",
        title=f"Procedural Conductive Spill ({_human(vessel_k)} -> {_human(enemy_k)}s, {orient_name})",
        split="train",
        category="elemental_conductivity",
        player_intent=intents[variant % len(intents)],
        world_summary=(
            f"Entities (opaque IDs): player (ally, shock_ready), {vessel_k} (fragile/water_filled), "
            f"two {enemy_k}s (hostile), ally_medic (ally, dry)."
        ),
        constraints=(
            f"Break {vessel_k} within 2.5 units to spill a conductive puddle (radius <= {spill_r}); shock ONLY hostiles standing "
            f"inside the puddle when player has shock_ready; zero friendly fire."
        ),
        max_ticks=35,
        build_positive_world=lambda s: _build(s, shock=True, far_e2=False, stress=False),
        counterfactuals=(
            CounterfactualCase("cf_no_shock", "No shock_ready -> water still spills, enemies undamaged", lambda s: _build(s, shock=False), _check_cf_no_shock),
            CounterfactualCase("cf_dry_gap", "Second enemy outside puddle -> wet enemy shocked, dry enemy untouched", lambda s: _build(s, far_e2=True), _check_cf_dry_gap),
        ),
        build_stress_world=lambda s: _build(s, stress=True),
        check_positive=_check_pos,
        reference_rule=ref_rule,
        partial_rule=part_rule,
        naive_buggy_rule=buggy_rule,
    )


# ---------------------------------------------------------------------------
# Archetype E (P065-P080): Wind-Driven Embers OR Smoke-Zone Cover (Single Substrate)
# ---------------------------------------------------------------------------

def _make_archetype_e(idx: int, variant: int) -> ScenarioSpec:
    rng = random.Random(10500 + variant)
    orient = variant % 4
    orient_name, wind_axis = ORIENTATIONS[orient]
    wind_spd = round(rng.uniform(3.2, 4.0), 1)
    is_smoke_sub = (variant >= 8)

    if not is_smoke_sub:
        # Sub-family E1: Wind-driven ember cloud ignites downwind explosive (T05 family, 4 orientations)
        tinder_k = ("dry_brush", "kindling_pile", "peat_stack", "twig_heap")[variant % 4]
        keg_k = ("powder_keg", "blast_cask", "sulfur_barrel", "nitro_jar")[variant % 4]
        enemy_k = ("bandit", "raider", "sniper", "cutthroat")[variant % 4]
        dmg = round(rng.uniform(34.0, 42.0), 1)

        def _build(seed: int, fire: bool = True, wind_on: bool = True, stress: bool = False) -> WorldState:
            r = random.Random(seed)
            du_pl = r.uniform(-6.8, -5.8)
            dv_pl = r.uniform(-1.0, 1.0)
            du_t = du_pl + r.uniform(1.1, 1.6)
            dv_t = dv_pl + r.uniform(-0.3, 0.3)
            du_k = r.uniform(3.6, 4.8)
            dv_k = dv_t + r.uniform(-0.4, 0.4)
            du_e = du_k + r.uniform(1.1, 1.6)
            dv_e = dv_k + r.uniform(-0.6, 0.6)

            w = WorldState(width=20.0, height=20.0, wind=_xf_vec(wind_spd, 0.0, orient) if wind_on else (0.0, 0.0))
            px, py = _xf_pt(du_pl, dv_pl, orient)
            tx, ty = _xf_pt(du_t, dv_t, orient)
            kx, ky = _xf_pt(du_k, dv_k, orient)
            ex, ey = _xf_pt(du_e, dv_e, orient)
            p_tags = {"ally", "fire_ready"} if fire else {"ally"}
            _bind_entity(w, "player", Entity(_opaque_id(r), "player", px, py, hp=100, tags=p_tags))
            _bind_entity(w, "tinder", Entity(_opaque_id(r), tinder_k, tx, ty, radius=0.6, tags={"dry", "flammable", "static"}))
            _bind_entity(w, "keg", Entity(_opaque_id(r), keg_k, kx, ky, radius=0.6, hp=50, tags={"explosive", "flammable", "static"}))
            _bind_entity(w, "enemy", Entity(_opaque_id(r), enemy_k, ex, ey, hp=95, tags={"hostile"}))
            if stress:
                ax, ay = _xf_pt(du_k + 0.8, dv_k + 1.5, orient)
                w.add_entity(Entity(_opaque_id(r), "ally_scout", ax, ay, hp=80, tags={"ally"}))
            return w

        def _check_pos(w: WorldState) -> tuple[float, list[str]]:
            t_emb = first_event_tick(w, lambda ev: ev.event_type == "spawn_effect" and "wind_driven" in ev.details.get("tags", []))
            t_ign = first_tag_tick(w, "keg", "ignited")
            t_dmg = first_damage_tick(w, "keg", "enemy")
            return verify_temporal_chain(
                [
                    ("wind-driven ember cloud spawned from upwind tinder", t_emb, False),
                    (f"{keg_k} ignited after embers drifted downwind", t_ign, True),
                    (f"{enemy_k} damaged by {keg_k} blast", t_dmg, False),
                ]
            )

        def _check_cf_no_fire(w: WorldState) -> tuple[bool, list[str]]:
            keg = role_entity(w, "keg")
            issues: list[str] = []
            if "ignited" in keg.tags:
                issues.append(f"{keg_k} ignited without fire_ready.")
            return len(issues) == 0, issues

        def _check_cf_no_wind(w: WorldState) -> tuple[bool, list[str]]:
            keg = role_entity(w, "keg")
            t_emb = first_event_tick(w, lambda ev: ev.event_type == "spawn_effect")
            issues: list[str] = []
            if t_emb is None:
                issues.append("Intermediate behavior lost: ember cloud should still ignite at upwind tinder.")
            if "ignited" in keg.tags:
                issues.append(f"Downwind {keg_k} ignited despite zero wind.")
            return len(issues) == 0, issues

        ref_rule = f"""```python
def on_tick(api):
    if not api.state.get("lit"):
        wx, wy = api.wind
        wm = (wx * wx + wy * wy) ** 0.5
        ox, oy = (wx / wm * 1.1, wy / wm * 1.1) if wm > 0.1 else (0.0, 0.0)
        for p in api.entities(kind="player", tag="fire_ready"):
            for t in api.entities(kind="{tinder_k}", tag="flammable"):
                if api.distance(p, t) <= 2.5:
                    api.add_tag(t, "ignited")
                    api.spawn_effect("ember_plume", "ember_cloud", t.x + ox, t.y + oy, 1.4, tags=["lit", "wind_driven"])
                    api.state["lit"] = True
                    break
    for emb in api.entities(tag="wind_driven"):
        for k in api.entities(kind="{keg_k}", tag="flammable"):
            if api.has_tag(k, "ignited"):
                continue
            if api.distance(emb, k) <= emb.radius + k.radius + 0.4:
                api.add_tag(k, "ignited")
                for tgt in api.entities(tag="hostile"):
                    if api.distance(k, tgt) <= 3.5:
                        api.deal_damage(k, tgt, {dmg}, "ember_blast", max_range=3.5)
```"""

        part_rule = f"""```python
def on_tick(api):
    if not api.state.get("lit"):
        for p in api.entities(kind="player", tag="fire_ready"):
            for t in api.entities(kind="{tinder_k}", tag="flammable"):
                if api.distance(p, t) <= 2.5:
                    api.add_tag(t, "ignited")
                    api.spawn_effect("ember_plume", "ember_cloud", t.x, t.y, 1.4, tags=["lit", "wind_driven"])
                    api.state["lit"] = True
                    break
```"""

        buggy_rule = f"""```python
def on_tick(api):
    for k in api.entities(kind="{keg_k}"):
        api.add_tag(k, "ignited")
        for tgt in api.entities(kind="{enemy_k}"):
            api.deal_damage(k, tgt, {dmg}, "instant_wind_cheat", max_range=15.0)
```"""

        return ScenarioSpec(
            scenario_id=f"P{idx:03d}_wind_ember_{tinder_k}_{keg_k}_{orient_name}",
            title=f"Procedural Wind Ember ({_human(tinder_k)} -> {_human(keg_k)}, {orient_name})",
            split="train",
            category="wind_advection_and_ignition",
            player_intent=(
                f"Light the upwind {_human(tinder_k)} so drifting sparks ride the {orient_name} wind into the "
                f"downwind {_human(keg_k)}, detonating it to blast the nearby {_human(enemy_k)}."
            ),
            world_summary=(
                f"Entities (opaque IDs): player (ally, fire_ready), {tinder_k} (dry/flammable/static), "
                f"{keg_k} (explosive/flammable/static downwind), {enemy_k} (hostile); wind blows along {wind_axis}."
            ),
            constraints=(
                f"Ignite {tinder_k} only with fire_ready within 2.5 units; detonate {keg_k} ONLY when drifting embers "
                f"physically reach it; zero friendly fire."
            ),
            max_ticks=50,
            build_positive_world=lambda s: _build(s, fire=True, wind_on=True, stress=False),
            counterfactuals=(
                CounterfactualCase("cf_no_fire", "No fire_ready -> nothing ignites", lambda s: _build(s, fire=False), _check_cf_no_fire),
                CounterfactualCase("cf_no_wind", "Zero wind -> upwind sparks form, downwind keg stays intact", lambda s: _build(s, wind_on=False), _check_cf_no_wind),
            ),
            build_stress_world=lambda s: _build(s, stress=True),
            check_positive=_check_pos,
            reference_rule=ref_rule,
            partial_rule=part_rule,
            naive_buggy_rule=buggy_rule,
        )

    # Sub-family E2: Wind-driven smoke enters shared open zone -> smoke_zone + blind watcher -> Order-2 scout slips past!
    moss_k = ("damp_moss", "wet_peat", "sodden_fern", "bog_turf")[variant % 4]
    zone_k = ("courtyard", "terrace", "rampart", "bailey")[variant % 4]
    watcher_k = ("archer", "guard")[variant % 2]

    def _build_smoke(seed: int, fire: bool = True, wind_on: bool = True, stress: bool = False) -> WorldState:
        r = random.Random(seed)
        du_pl = r.uniform(-6.8, -6.0)
        dv_pl = r.uniform(-2.6, -2.1)
        du_m = du_pl + r.uniform(0.9, 1.3)
        dv_m = r.uniform(-0.3, 0.3)
        du_w = r.uniform(4.8, 5.6)
        dv_w = dv_pl + r.uniform(-0.2, 0.2)

        w = WorldState(width=20.0, height=20.0, wind=_xf_vec(wind_spd, 0.0, orient) if wind_on else (0.0, 0.0))
        zx1, zy1, zx2, zy2 = _xf_zone(0.0, -3.5, 4.5, 3.5, orient)
        _bind_zone(w, "open_zone", WorldZone(_opaque_id(r, "z"), zone_k, zx1, zy1, zx2, zy2, tags={"open_air"}))
        px, py = _xf_pt(du_pl, dv_pl, orient)
        mx, my = _xf_pt(du_m, dv_m, orient)
        wx, wy = _xf_pt(du_w, dv_w, orient)
        sx, sy = _xf_pt(2.2, 2.2, orient)
        gx, gy = _xf_pt(2.2, -3.0, orient)

        p_tags = {"ally", "fire_ready"} if fire else {"ally"}
        _bind_entity(w, "player", Entity(_opaque_id(r), "player", px, py, hp=100, tags=p_tags))
        _bind_entity(w, "moss", Entity(_opaque_id(r), moss_k, mx, my, radius=0.6, tags={"wet", "flammable", "static"}))
        _bind_entity(w, "watcher", Entity(_opaque_id(r), watcher_k, wx, wy, hp=80, tags={"hostile"}))
        _bind_entity(
            w,
            "scout",
            Entity(
                _opaque_id(r),
                "scout",
                sx,
                sy,
                hp=60,
                tags={"neutral", "autonomous"},
                meta={"ecology_goal": (gx, gy), "watcher_kinds": [watcher_k], "watch_zone_kind": zone_k, "move_speed": 4.2},
            ),
        )
        if stress:
            ax, ay = _xf_pt(du_w - 0.8, dv_w - 1.2, orient)
            w.add_entity(Entity(_opaque_id(r), "ally_scout", ax, ay, hp=80, tags={"ally"}))
        return w

    def _check_smoke_pos(w: WorldState) -> tuple[float, list[str]]:
        t_smk = first_event_tick(w, lambda ev: ev.event_type == "spawn_effect" and "wind_driven" in ev.details.get("tags", []))
        t_zn = _first_zone_tag_tick(w, "open_zone", "smoke_zone")
        t_bld = first_tag_tick(w, "watcher", "blinded")
        t_slip = first_event_tick(w, lambda ev: ev.event_type == "ecology_slipped_past")
        t_goal = first_event_tick(w, lambda ev: ev.event_type == "ecology_goal_reached")
        return verify_temporal_chain(
            [
                (f"wind-driven smoke spawned from {moss_k}", t_smk, False),
                (f"shared {zone_k} zone updated with smoke_zone after smoke entered", t_zn, True),
                (f"{watcher_k} blinded by smoke cover", t_bld, False),
                ("Order-2 ripple: autonomous scout slips past covered zone", t_slip, False),
                ("Order-2 ripple: autonomous scout reaches safe destination", t_goal, True),
            ]
        )

    def _check_smoke_no_fire(w: WorldState) -> tuple[bool, list[str]]:
        z = w.zones[w.role_bindings["open_zone"]]
        watcher = role_entity(w, "watcher")
        issues: list[str] = []
        if "smoke_zone" in z.tags:
            issues.append(f"{zone_k} gained smoke_zone without fire_ready.")
        if "blinded" in watcher.tags:
            issues.append(f"{watcher_k} blinded without fire_ready.")
        return len(issues) == 0, issues

    def _check_smoke_no_wind(w: WorldState) -> tuple[bool, list[str]]:
        z = w.zones[w.role_bindings["open_zone"]]
        t_smk = first_event_tick(w, lambda ev: ev.event_type == "spawn_effect")
        issues: list[str] = []
        if t_smk is None:
            issues.append(f"Intermediate behavior lost: smoke should still spawn at upwind {moss_k}.")
        if "smoke_zone" in z.tags:
            issues.append(f"{zone_k} marked smoke_zone despite zero wind carrying smoke there.")
        return len(issues) == 0, issues

    ref_smoke = f"""```python
def on_tick(api):
    if not api.state.get("lit"):
        wx, wy = api.wind
        wm = (wx * wx + wy * wy) ** 0.5
        ox, oy = (wx / wm * 1.1, wy / wm * 1.1) if wm > 0.1 else (0.0, 0.0)
        for p in api.entities(kind="player", tag="fire_ready"):
            for m in api.entities(kind="{moss_k}", tag="wet"):
                if api.distance(p, m) <= 2.8:
                    api.add_tag(m, "ignited")
                    api.spawn_effect("smoke_plume", "smoke", m.x + ox, m.y + oy, 2.2, tags=["smoke", "opaque", "wind_driven"])
                    api.state["lit"] = True
                    break
    for sm in api.entities(kind="smoke", tag="wind_driven"):
        for z in api.zones(kind="{zone_k}"):
            if z.contains(sm.x, sm.y) and "smoke_zone" not in z.tags:
                api.transform_zone(z, add_tags=["smoke_zone"])
                for w_ent in api.entities(kind="{watcher_k}", tag="hostile"):
                    if not api.has_tag(w_ent, "blinded"):
                        api.add_tag(w_ent, "blinded")
```"""

    part_smoke = f"""```python
def on_tick(api):
    if not api.state.get("lit"):
        wx, wy = api.wind
        wm = (wx * wx + wy * wy) ** 0.5
        ox, oy = (wx / wm * 1.1, wy / wm * 1.1) if wm > 0.1 else (0.0, 0.0)
        for p in api.entities(kind="player", tag="fire_ready"):
            for m in api.entities(kind="{moss_k}", tag="wet"):
                if api.distance(p, m) <= 2.8:
                    api.add_tag(m, "ignited")
                    api.spawn_effect("smoke_plume", "smoke", m.x + ox, m.y + oy, 2.2, tags=["smoke", "opaque", "wind_driven"])
                    api.state["lit"] = True
                    break
    for sm in api.entities(kind="smoke", tag="wind_driven"):
        for z in api.zones(kind="{zone_k}"):
            if z.contains(sm.x, sm.y):
                for w_ent in api.entities(kind="{watcher_k}", tag="hostile"):
                    if not api.has_tag(w_ent, "blinded"):
                        api.add_tag(w_ent, "blinded")
```"""

    buggy_smoke = f"""```python
def on_tick(api):
    for z in api.zones(kind="{zone_k}"):
        api.transform_zone(z, add_tags=["smoke_zone"])
    for w_ent in api.entities(kind="{watcher_k}"):
        api.add_tag(w_ent, "blinded")
```"""

    return ScenarioSpec(
        scenario_id=f"P{idx:03d}_smoke_zone_{moss_k}_{zone_k}_{orient_name}",
        title=f"Procedural Smoke Zone ({_human(moss_k)} -> {_human(zone_k)}, {orient_name})",
        split="train",
        category="world_substrate_and_ecological_ripple",
        player_intent=(
            f"Set the upwind {_human(moss_k)} smoldering so the {orient_name} wind carries a thick smoke cloud into the "
            f"shared {_human(zone_k)}, blanketing the whole {_human(zone_k)} in smoke and blinding the {_human(watcher_k)} watching it."
        ),
        world_summary=(
            f"Shared Zone: {zone_k} (open_air). Entities (opaque IDs): player (ally, fire_ready), "
            f"{moss_k} (wet/flammable/static upwind), {watcher_k} (hostile), wind blows along {wind_axis}, plus autonomous background actors."
        ),
        constraints=(
            f"Ignite {moss_k} only with fire_ready within 2.8 units; update the shared {zone_k} zone with smoke cover "
            f"ONLY after the drifting smoke cloud physically enters the zone."
        ),
        max_ticks=65,
        build_positive_world=lambda s: _build_smoke(s, fire=True, wind_on=True, stress=False),
        counterfactuals=(
            CounterfactualCase("cf_no_fire", "No fire_ready -> no smoke, zone stays clear", lambda s: _build_smoke(s, fire=False), _check_smoke_no_fire),
            CounterfactualCase("cf_no_wind", f"Zero wind -> smoke spawns at {moss_k}, {zone_k} stays clear", lambda s: _build_smoke(s, wind_on=False), _check_smoke_no_wind),
        ),
        build_stress_world=lambda s: _build_smoke(s, stress=True),
        check_positive=_check_smoke_pos,
        reference_rule=ref_smoke,
        partial_rule=part_smoke,
        naive_buggy_rule=buggy_smoke,
    )


# ---------------------------------------------------------------------------
# Archetype F (P081-P096): Ranged Acoustic Lure & Herd Ecology (4 orientations)
# ---------------------------------------------------------------------------

def _make_archetype_f(idx: int, variant: int) -> ScenarioSpec:
    rng = random.Random(10600 + variant)
    orient = variant % 4
    orient_name, _ = ORIENTATIONS[orient]
    ranged_tag = "bow_ready" if variant % 2 == 0 else "sling_ready"
    ranged_word = "bow" if ranged_tag == "bow_ready" else "sling"
    bell_k = ("gong", "chime", "iron_drum", "bell")[variant % 4]
    post_k = ("chest", "gate", "shrine", "watchpost")[variant % 4]
    hear_r = round(rng.uniform(7.8, 9.0), 1)
    lure_dist = round(rng.uniform(2.9, 3.4), 1)
    has_herd = (variant >= 8)

    def _build(seed: int, has_ranged: bool = True, blocked_los: bool = False, stress: bool = False) -> WorldState:
        r = random.Random(seed)
        du_pl = r.uniform(-7.0, -6.0)
        dv_pl = r.uniform(-2.0, 2.0)
        du_b = r.uniform(2.0, 3.0)
        dv_b = dv_pl + r.uniform(-0.4, 0.4)
        du_post = du_b + r.uniform(2.8, 3.4)
        dv_post = dv_b + r.uniform(3.4, 4.2)
        du_g = du_post + r.uniform(-0.3, 0.3)
        dv_g = dv_post - r.uniform(0.6, 0.9)
        du_far = du_b - r.uniform(6.0, 7.0)
        dv_far = dv_b - r.uniform(8.2, 8.8)

        w = WorldState(width=20.0, height=20.0)
        px, py = _xf_pt(du_pl, dv_pl, orient)
        bx, by = _xf_pt(du_b, dv_b, orient)
        ptx, pty = _xf_pt(du_post, dv_post, orient)
        gx, gy = _xf_pt(du_g, dv_g, orient)
        fx, fy = _xf_pt(max(-8.8, min(8.8, du_far)), max(-8.8, min(8.8, dv_far)), orient)

        p_tags = {"ally", ranged_tag} if has_ranged else {"ally"}
        _bind_entity(w, "player", Entity(_opaque_id(r), "player", px, py, hp=100, tags=p_tags))
        _bind_entity(w, "bell", Entity(_opaque_id(r), bell_k, bx, by, radius=0.5, tags={"metal", "static"}))
        _bind_entity(w, "post", Entity(_opaque_id(r), post_k, ptx, pty, radius=0.6, tags={"static"}))
        _bind_entity(w, "guard", Entity(_opaque_id(r), "guard", gx, gy, hp=90, tags={"hostile"}))
        _bind_entity(w, "far_guard", Entity(_opaque_id(r), "guard", fx, fy, hp=90, tags={"hostile"}))
        if blocked_los:
            mx, my = (px + bx) * 0.5, (py + by) * 0.5
            w.add_entity(Entity(_opaque_id(r), "pillar", mx, my, radius=1.2, tags={"static", "opaque"}))
        if has_herd:
            hx, hy = _xf_pt(du_b - 1.5, dv_b - 4.2, orient)
            hrx, hry = _xf_pt(du_b - 6.0, dv_b - 6.5, orient)
            _bind_entity(
                w,
                "herd",
                Entity(
                    _opaque_id(r),
                    "herd",
                    max(1.2, min(18.8, hx)),
                    max(1.2, min(18.8, hy)),
                    hp=50,
                    tags={"neutral", "autonomous"},
                    meta={"retreat_pos": (max(1.2, min(18.8, hrx)), max(1.2, min(18.8, hry))), "trigger_radius": 9.5, "move_speed": 4.2},
                ),
            )
        if stress:
            ax, ay = _xf_pt(du_b + 0.5, dv_b + 1.2, orient)
            w.add_entity(Entity(_opaque_id(r), "ally_scout", ax, ay, hp=80, tags={"ally"}))
        return w

    def _check_pos(w: WorldState) -> tuple[float, list[str]]:
        t_snd = first_event_tick(
            w,
            lambda ev: ev.event_type == "spawn_effect"
            and (ev.details.get("kind") == "sound_wave" or "acoustic" in ev.details.get("tags", [])),
        )
        t_dis = first_tag_tick(w, "guard", "distracted")
        g = role_entity(w, "guard")
        post = role_entity(w, "post")
        far_g = role_entity(w, "far_guard")
        moved_tick = w.tick if g.distance_to(post) >= lure_dist else None
        if not has_herd:
            steps: list[tuple[str, int | None, bool]] = [
                (f"physical acoustic sound_wave emitted at {bell_k}", t_snd, False),
                ("nearby guard distracted by sound pulse", t_dis, False),
                (f"guard lured >= {lure_dist} units away from {post_k}", moved_tick, False),
            ]
            score, issues = verify_temporal_chain(steps)
        else:
            s1, i1 = verify_temporal_chain(
                [
                    ("nearby guard distracted by sound pulse", t_dis, False),
                    (f"guard lured >= {lure_dist} units away from {post_k}", moved_tick, False),
                ]
            )
            t_sc = first_event_tick(w, lambda ev: ev.event_type == "ecology_scattered")
            t_gr = first_event_tick(w, lambda ev: ev.event_type == "ecology_goal_reached")
            s2, i2 = verify_temporal_chain(
                [
                    (f"physical acoustic sound_wave emitted at {bell_k}", t_snd, False),
                    ("Order-2 ripple: autonomous herd scatters on physical sound_wave", t_sc, False),
                    ("Order-2 ripple: herd reaches retreat zone", t_gr, True),
                ]
            )
            score = 0.55 * s1 + 0.45 * s2
            issues = i1 + i2
        if "distracted" in far_g.tags:
            issues.append("Out-of-range distant guard was falsely distracted.")
            score *= 0.5
        return score, issues

    def _check_cf_no_ranged(w: WorldState) -> tuple[bool, list[str]]:
        g = role_entity(w, "guard")
        issues: list[str] = []
        if "distracted" in g.tags:
            issues.append(f"Guard distracted despite player lacking {ranged_tag}.")
        return len(issues) == 0, issues

    def _check_cf_blocked(w: WorldState) -> tuple[bool, list[str]]:
        g = role_entity(w, "guard")
        issues: list[str] = []
        if "distracted" in g.tags:
            issues.append(f"Guard distracted despite blocked line of sight to {bell_k}.")
        return len(issues) == 0, issues

    ref_rule = f"""```python
def on_tick(api):
    if not api.state.get("rung"):
        for p in api.entities(kind="player", tag="{ranged_tag}"):
            for b in api.entities(kind="{bell_k}", tag="metal"):
                if api.has_line_of_sight(p, b):
                    api.spawn_effect("ring_pulse", "sound_wave", b.x, b.y, 4.5, tags=["acoustic"])
                    api.state["rung"] = True
                    api.state["bx"], api.state["by"] = b.x, b.y
                    break
    if api.state.get("rung"):
        bx, by = api.state["bx"], api.state["by"]
        for g in api.entities(kind="guard", tag="hostile"):
            if ((g.x - bx) ** 2 + (g.y - by) ** 2) ** 0.5 <= {hear_r}:
                if not api.has_tag(g, "distracted"):
                    api.add_tag(g, "distracted")
                api.move_toward(g, bx, by, 3.8)
```"""

    # Partial omits physical sound_wave (fails Order-2 herd when has_herd) OR omits guard movement
    if has_herd:
        part_rule = f"""```python
def on_tick(api):
    if not api.state.get("rung"):
        for p in api.entities(kind="player", tag="{ranged_tag}"):
            for b in api.entities(kind="{bell_k}", tag="metal"):
                if api.has_line_of_sight(p, b):
                    api.state["rung"] = True
                    api.state["bx"], api.state["by"] = b.x, b.y
                    break
    if api.state.get("rung"):
        bx, by = api.state["bx"], api.state["by"]
        for g in api.entities(kind="guard", tag="hostile"):
            if ((g.x - bx) ** 2 + (g.y - by) ** 2) ** 0.5 <= {hear_r}:
                if not api.has_tag(g, "distracted"):
                    api.add_tag(g, "distracted")
                api.move_toward(g, bx, by, 3.8)
```"""
    else:
        part_rule = f"""```python
def on_tick(api):
    if not api.state.get("rung"):
        for p in api.entities(kind="player", tag="{ranged_tag}"):
            for b in api.entities(kind="{bell_k}", tag="metal"):
                if api.has_line_of_sight(p, b):
                    api.spawn_effect("ring_pulse", "sound_wave", b.x, b.y, 4.5, tags=["acoustic"])
                    api.state["rung"] = True
                    for g in api.entities(kind="guard", tag="hostile"):
                        if api.distance(b, g) <= {hear_r}:
                            api.add_tag(g, "distracted")
                    break
```"""

    buggy_rule = """```python
def on_tick(api):
    for g in api.entities(kind="guard"):
        api.add_tag(g, "distracted")
```"""

    eco_suffix = " letting the ringing wave carry through the surrounding wildlife." if has_herd else " without pulling guards far out of earshot."
    return ScenarioSpec(
        scenario_id=f"P{idx:03d}_acoustic_{bell_k}_{post_k}_{orient_name}",
        title=f"Procedural Acoustic Lure ({_human(bell_k)} -> {_human(post_k)}, {orient_name})",
        split="train",
        category="world_substrate_and_ecological_ripple" if has_herd else "acoustic_stealth_and_attention",
        player_intent=(
            f"Strike the distant metal {_human(bell_k)} with the {ranged_word} to send out a real sound wave that draws "
            f"the nearby guard away from the {_human(post_k)},{eco_suffix}"
        ),
        world_summary=(
            f"Entities (opaque IDs): player (ally, {ranged_tag}), {bell_k} (metal/static), {post_k} (static), "
            f"two guards (hostile — one near {post_k}, one far away)"
            + (", plus autonomous background wildlife." if has_herd else ".")
        ),
        constraints=(
            f"Require {ranged_tag} and clear line of sight to {bell_k}; emit a physical sound pulse; lure guards only "
            f"within hearing radius (<= {hear_r}) at least {lure_dist} units from {post_k}."
        ),
        max_ticks=50 if has_herd else 38,
        build_positive_world=lambda s: _build(s, has_ranged=True, blocked_los=False, stress=False),
        counterfactuals=(
            CounterfactualCase("cf_no_ranged", f"No {ranged_tag} -> {bell_k} silent, guard stays put", lambda s: _build(s, has_ranged=False), _check_cf_no_ranged),
            CounterfactualCase("cf_blocked_los", f"Blocked LOS -> {bell_k} cannot be hit", lambda s: _build(s, blocked_los=True), _check_cf_blocked),
        ),
        build_stress_world=lambda s: _build(s, stress=True),
        check_positive=_check_pos,
        reference_rule=ref_rule,
        partial_rule=part_rule,
        naive_buggy_rule=buggy_rule,
    )


# ---------------------------------------------------------------------------
# Archetype G (P097-P112): Shared River Freeze Substrate (4 orientations, T08 family)
# ---------------------------------------------------------------------------

def _make_archetype_g(idx: int, variant: int) -> ScenarioSpec:
    rng = random.Random(10700 + variant)
    orient = variant % 4
    orient_name, _ = ORIENTATIONS[orient]
    zone_k = ("river", "stream", "canal", "ford")[variant % 4]
    charger_k = ("boar", "brute", "ram", "elk_bull")[variant % 4]
    obs_k = ("boulder", "pillar", "cairn", "crag")[variant % 4]
    dmg = round(rng.uniform(32.0, 40.0), 1)
    min_spd = round(rng.uniform(2.0, 2.4), 1)
    boost = round(rng.uniform(2.2, 2.8), 1)

    def _build(seed: int, frost: bool = True, cracked: bool = True, stress: bool = False) -> WorldState:
        r = random.Random(seed)
        du_ch = r.uniform(-6.8, -5.8)
        dv_ch = r.uniform(-3.6, -2.6)
        du_obs = r.uniform(4.2, 5.2)
        dv_obs = dv_ch + r.uniform(-0.15, 0.15)
        du_pl = r.uniform(-4.8, -3.8)
        dv_pl = dv_ch - 3.2

        w = WorldState(width=20.0, height=20.0)
        zx1, zy1, zx2, zy2 = _xf_zone(-1.6, -8.5, 1.8, 8.5, orient)
        _bind_zone(w, "water_zone", WorldZone(_opaque_id(r, "z"), zone_k, zx1, zy1, zx2, zy2, friction=2.5, tags={"wet", "impassable_water"}))

        px, py = _xf_pt(du_pl, max(-8.2, dv_pl), orient)
        chx, chy = _xf_pt(du_ch, dv_ch, orient)
        ox, oy = _xf_pt(du_obs, dv_obs, orient)
        tx, ty = _xf_pt(du_obs + 1.5, dv_obs, orient)
        scx, scy = _xf_pt(-4.0, 4.5, orient)
        fgx, fgy = _xf_pt(5.5, 4.5, orient)

        p_tags = {"ally", "frost_ready"} if frost else {"ally"}
        _bind_entity(w, "player", Entity(_opaque_id(r), "player", px, py, hp=100, tags=p_tags))
        _bind_entity(
            w,
            "charger",
            Entity(
                _opaque_id(r),
                charger_k,
                chx,
                chy,
                radius=0.65,
                hp=120,
                tags={"hostile", "charging"},
                meta={"charge_target": (tx, ty), "charge_accel": 10.5, "max_speed": 7.0},
            ),
        )
        obs_tags = {"static", "cracked"} if cracked else {"static", "solid"}
        _bind_entity(w, "obstacle", Entity(_opaque_id(r), obs_k, ox, oy, radius=0.95, hp=100, tags=obs_tags))
        _bind_entity(
            w,
            "scavenger",
            Entity(
                _opaque_id(r),
                "scavenger",
                scx,
                scy,
                hp=50,
                tags={"neutral", "autonomous"},
                meta={"ecology_goal": (fgx, fgy), "move_speed": 3.8},
            ),
        )
        _bind_entity(w, "food", Entity(_opaque_id(r), "food_cache", fgx, fgy, radius=0.4, solid=False, tags={"edible", "static"}))
        if stress:
            ax, ay = _xf_pt(du_obs + 0.9, dv_obs + 1.3, orient)
            w.add_entity(Entity(_opaque_id(r), "ally_scout", ax, ay, hp=80, tags={"ally"}))
        return w

    def _check_pos(w: WorldState) -> tuple[float, list[str]]:
        t_zn = _first_zone_tag_tick(w, "water_zone", "walkable_ice")
        t_sld = first_tag_tick(w, "charger", "sliding")
        t_col = first_collision_tick(w, "charger", "obstacle", min_speed=min_spd)
        t_clp = first_tag_tick(w, "obstacle", "collapsed")
        t_dmg = first_damage_tick(w, "obstacle", "charger")
        t_cr = first_event_tick(w, lambda ev: ev.event_type == "ecology_crossed_ice")
        t_gl = first_event_tick(w, lambda ev: ev.event_type == "ecology_goal_reached")
        s1, i1 = verify_temporal_chain(
            [
                (f"{charger_k} slides across frozen {zone_k}", t_sld, False),
                (f"high-speed collision (>= {min_spd}) with cracked {obs_k}", t_col, True),
                (f"cracked {obs_k} collapses", t_clp, False),
                (f"{charger_k} takes rockfall damage", t_dmg, False),
            ]
        )
        s2, i2 = verify_temporal_chain(
            [
                (f"shared {zone_k} zone transformed to walkable_ice", t_zn, False),
                ("Order-2 ripple: autonomous scavenger crosses frozen water", t_cr, True),
                ("Order-2 ripple: autonomous scavenger reaches opposite bank", t_gl, True),
            ]
        )
        return 0.55 * s1 + 0.45 * s2, i1 + i2

    def _check_cf_no_frost(w: WorldState) -> tuple[bool, list[str]]:
        z = w.zones[w.role_bindings["water_zone"]]
        obs = role_entity(w, "obstacle")
        issues: list[str] = []
        if "walkable_ice" in z.tags:
            issues.append(f"{zone_k} froze without frost_ready.")
        if "collapsed" in obs.tags:
            issues.append(f"{obs_k} collapsed without frozen {zone_k}.")
        return len(issues) == 0, issues

    def _check_cf_intact(w: WorldState) -> tuple[bool, list[str]]:
        z = w.zones[w.role_bindings["water_zone"]]
        obs = role_entity(w, "obstacle")
        t_cr = first_event_tick(w, lambda ev: ev.event_type == "ecology_crossed_ice")
        issues: list[str] = []
        if "walkable_ice" not in z.tags or t_cr is None:
            issues.append(f"Intermediate behavior lost: {zone_k} should still freeze for the living world.")
        if "collapsed" in obs.tags:
            issues.append(f"Intact {obs_k} collapsed despite lacking 'cracked' tag.")
        return len(issues) == 0, issues

    ref_rule = f"""```python
def on_tick(api):
    if api.entities(kind="player", tag="frost_ready"):
        for z in api.zones(kind="{zone_k}", tag="impassable_water"):
            api.transform_zone(z, add_tags=["walkable_ice"], remove_tags=["impassable_water"], friction=0.05)
    for z in api.zones(kind="{zone_k}", tag="walkable_ice"):
        for ch in api.entities(kind="{charger_k}", tag="charging"):
            if z.contains(ch.x, ch.y) and not api.has_tag(ch, "sliding"):
                api.add_tag(ch, "sliding")
                api.set_friction(ch, 0.05)
                spd = (ch.vx * ch.vx + ch.vy * ch.vy) ** 0.5
                if spd > 0.2:
                    api.apply_impulse(ch, (ch.vx / spd) * {boost}, (ch.vy / spd) * {boost})
    if api.state.get("done"):
        return
    for ev in api.recent_events("collision", lookback=1):
        if float(ev["details"].get("impact_speed", 0.0)) < {min_spd}:
            continue
        a, b = api.get(ev["actor_id"]), api.get(ev["target_id"])
        if not a or not b:
            continue
        pair = {{a.kind: a, b.kind: b}}
        if "{charger_k}" in pair and "{obs_k}" in pair:
            ch, ob = pair["{charger_k}"], pair["{obs_k}"]
            if api.has_tag(ch, "sliding") and api.has_tag(ob, "cracked"):
                api.add_tag(ob, "collapsed")
                api.deal_damage(ob, ch, {dmg}, "rockfall", max_range=3.5)
                api.state["done"] = True
                break
```"""

    # Local hack: forces sliding/collapse without transforming shared water zone -> fails Order-2!
    part_rule = f"""```python
def on_tick(api):
    if not api.entities(kind="player", tag="frost_ready"):
        return
    for z in api.zones(kind="{zone_k}"):
        for ch in api.entities(kind="{charger_k}", tag="charging"):
            if z.contains(ch.x, ch.y) and not api.has_tag(ch, "sliding"):
                api.add_tag(ch, "sliding")
                api.set_friction(ch, 0.05)
    if api.state.get("done"):
        return
    for ev in api.recent_events("collision", lookback=1):
        if float(ev["details"].get("impact_speed", 0.0)) < {min_spd}:
            continue
        a, b = api.get(ev["actor_id"]), api.get(ev["target_id"])
        if not a or not b:
            continue
        pair = {{a.kind: a, b.kind: b}}
        if "{charger_k}" in pair and "{obs_k}" in pair:
            ch, ob = pair["{charger_k}"], pair["{obs_k}"]
            if api.has_tag(ch, "sliding") and api.has_tag(ob, "cracked"):
                api.add_tag(ob, "collapsed")
                api.deal_damage(ob, ch, {dmg}, "rockfall", max_range=3.5)
                api.state["done"] = True
                break
```"""

    buggy_rule = f"""```python
def on_tick(api):
    for z in api.zones(kind="{zone_k}"):
        api.transform_zone(z, add_tags=["walkable_ice"], remove_tags=["impassable_water"], friction=0.05)
    for ob in api.entities(kind="{obs_k}"):
        api.add_tag(ob, "collapsed")
```"""

    return ScenarioSpec(
        scenario_id=f"P{idx:03d}_river_freeze_{zone_k}_{charger_k}_{orient_name}",
        title=f"Procedural Frozen Crossing ({_human(zone_k)} / {_human(charger_k)}, {orient_name})",
        split="train",
        category="world_substrate_and_ecological_ripple",
        player_intent=(
            f"Freeze the {_human(zone_k)} solid so the charging {_human(charger_k)} skids across the ice into the "
            f"cracked {_human(obs_k)} and gets struck by falling rock, while genuinely turning the {_human(zone_k)} "
            f"into traversable ice for everything else in the world."
        ),
        world_summary=(
            f"Shared Zone: {zone_k} (wet/impassable_water dividing the arena). Entities (opaque IDs): "
            f"player (ally, frost_ready), {charger_k} (hostile/charging {orient_name}), {obs_k} (static/cracked), "
            "plus autonomous background ecology."
        ),
        constraints=(
            f"Require player frost_ready to freeze {zone_k}; collapse {obs_k} ONLY after high-speed sliding collision "
            f"(>= {min_spd}) on a cracked {obs_k}; intact obstacles stay standing while the frozen crossing remains walkable."
        ),
        max_ticks=65,
        build_positive_world=lambda s: _build(s, frost=True, cracked=True, stress=False),
        counterfactuals=(
            CounterfactualCase("cf_no_frost", f"No frost_ready -> {zone_k} stays impassable, obstacle intact", lambda s: _build(s, frost=False), _check_cf_no_frost),
            CounterfactualCase("cf_intact_obstacle", f"Intact {obs_k} -> {zone_k} still freezes for ecology, obstacle stays intact", lambda s: _build(s, cracked=False), _check_cf_intact),
        ),
        build_stress_world=lambda s: _build(s, stress=True),
        check_positive=_check_pos,
        reference_rule=ref_rule,
        partial_rule=part_rule,
        naive_buggy_rule=buggy_rule,
    )


# ---------------------------------------------------------------------------
# Archetype H (P113-P128): Single-Substrate Illumination OR Chokepoint Seal
# ---------------------------------------------------------------------------

def _make_archetype_h(idx: int, variant: int) -> ScenarioSpec:
    rng = random.Random(10800 + variant)
    orient = variant % 4
    orient_name, _ = ORIENTATIONS[orient]
    is_choke = (variant >= 8)

    if not is_choke:
        # Sub-family H1: Stationary brazier lights dark cavern (T09 family — NO courier attachment!)
        zone_k = ("cavern", "grotto", "catacomb", "hollow")[variant % 4]
        lamp_k = ("brazier", "fire_bowl", "sconce", "cresset")[variant % 4]
        enemy_k = ("spider", "crawler", "ghoul", "stalker_kin")[variant % 4]
        dmg = round(rng.uniform(30.0, 38.0), 1)

        def _build_lit(seed: int, fire: bool = True, fuel_ok: bool = True, stress: bool = False) -> WorldState:
            r = random.Random(seed)
            du_pl = r.uniform(-5.5, -4.5)
            dv_pl = r.uniform(-1.0, 1.0)
            du_l = du_pl + r.uniform(1.3, 1.9)
            dv_l = dv_pl + r.uniform(-0.3, 0.3)
            du_e = du_l + r.uniform(1.5, 2.2)
            dv_e = dv_l + r.uniform(-0.6, 0.6)

            w = WorldState(width=20.0, height=20.0)
            zx1, zy1, zx2, zy2 = _xf_zone(-4.0, -5.5, 5.5, 5.5, orient)
            _bind_zone(w, "dark_area", WorldZone(_opaque_id(r, "z"), zone_k, zx1, zy1, zx2, zy2, tags={"dark_zone"}))
            px, py = _xf_pt(du_pl, dv_pl, orient)
            lx, ly = _xf_pt(du_l, dv_l, orient)
            ex, ey = _xf_pt(du_e, dv_e, orient)
            nsx, nsy = _xf_pt(2.8, 3.2, orient)
            dnx, dny = _xf_pt(8.2, 6.2, orient)

            p_tags = {"ally", "fire_ready"} if fire else {"ally"}
            _bind_entity(w, "player", Entity(_opaque_id(r), "player", px, py, hp=100, tags=p_tags))
            l_tags = {"flammable", "static"} if fuel_ok else {"soaked", "static"}
            _bind_entity(w, "lamp", Entity(_opaque_id(r), lamp_k, lx, ly, radius=0.55, tags=l_tags))
            _bind_entity(w, "enemy", Entity(_opaque_id(r), enemy_k, ex, ey, hp=90, tags={"hostile"}))
            _bind_entity(
                w,
                "stalker",
                Entity(
                    _opaque_id(r),
                    "night_stalker",
                    nsx,
                    nsy,
                    hp=70,
                    tags={"hostile", "autonomous"},
                    meta={"den_pos": (max(1.2, min(18.8, dnx)), max(1.2, min(18.8, dny))), "watch_zone_kind": zone_k, "move_speed": 4.4},
                ),
            )
            if stress:
                ax, ay = _xf_pt(du_l + 0.6, dv_l + 1.4, orient)
                w.add_entity(Entity(_opaque_id(r), "ally_scout", ax, ay, hp=80, tags={"ally"}))
            return w

        def _check_lit_pos(w: WorldState) -> tuple[float, list[str]]:
            t_ign = first_tag_tick(w, "lamp", "ignited")
            t_dmg = first_damage_tick(w, "lamp", "enemy")
            t_zn = _first_zone_tag_tick(w, "dark_area", "lit_zone")
            t_fl = first_event_tick(w, lambda ev: ev.event_type == "ecology_fled_light")
            t_dn = first_event_tick(w, lambda ev: ev.event_type == "ecology_retreated_to_den")
            return verify_temporal_chain(
                [
                    (f"flammable {lamp_k} ignited", t_ign, False),
                    (f"nearby {enemy_k} burned by {lamp_k}", t_dmg, False),
                    (f"shared {zone_k} zone transformed from dark_zone to lit_zone", t_zn, False),
                    ("Order-2 ripple: autonomous night_stalker flees light", t_fl, True),
                    ("Order-2 ripple: night_stalker retreats to shadow den", t_dn, True),
                ]
            )

        def _check_lit_no_fire(w: WorldState) -> tuple[bool, list[str]]:
            z = w.zones[w.role_bindings["dark_area"]]
            lp = role_entity(w, "lamp")
            issues: list[str] = []
            if "ignited" in lp.tags or "lit_zone" in z.tags:
                issues.append(f"{lamp_k} or {zone_k} lit without fire_ready.")
            return len(issues) == 0, issues

        def _check_lit_soaked(w: WorldState) -> tuple[bool, list[str]]:
            z = w.zones[w.role_bindings["dark_area"]]
            lp = role_entity(w, "lamp")
            issues: list[str] = []
            if "ignited" in lp.tags or "lit_zone" in z.tags:
                issues.append(f"Soaked non-flammable {lamp_k} falsely ignited or lit {zone_k}.")
            return len(issues) == 0, issues

        ref_lit = f"""```python
def on_tick(api):
    if api.state.get("lit"):
        return
    for p in api.entities(kind="player", tag="fire_ready"):
        for lp in api.entities(kind="{lamp_k}", tag="flammable"):
            if api.distance(p, lp) <= 2.8:
                api.add_tag(lp, "ignited")
                for tgt in api.entities(kind="{enemy_k}", tag="hostile"):
                    if api.distance(lp, tgt) <= 3.2:
                        api.deal_damage(lp, tgt, {dmg}, "fire_flare", max_range=3.2)
                for z in api.zones(kind="{zone_k}", tag="dark_zone"):
                    api.transform_zone(z, add_tags=["lit_zone"], remove_tags=["dark_zone"])
                api.state["lit"] = True
                break
```"""

        part_lit = f"""```python
def on_tick(api):
    if api.state.get("lit"):
        return
    for p in api.entities(kind="player", tag="fire_ready"):
        for lp in api.entities(kind="{lamp_k}", tag="flammable"):
            if api.distance(p, lp) <= 2.8:
                api.add_tag(lp, "ignited")
                for tgt in api.entities(kind="{enemy_k}", tag="hostile"):
                    if api.distance(lp, tgt) <= 3.2:
                        api.deal_damage(lp, tgt, {dmg}, "fire_flare", max_range=3.2)
                api.state["lit"] = True
                break
```"""

        buggy_lit = f"""```python
def on_tick(api):
    for z in api.zones(kind="{zone_k}"):
        api.transform_zone(z, add_tags=["lit_zone"], remove_tags=["dark_zone"])
```"""

        return ScenarioSpec(
            scenario_id=f"P{idx:03d}_light_zone_{lamp_k}_{zone_k}_{orient_name}",
            title=f"Procedural Chamber Illumination ({_human(lamp_k)} -> {_human(zone_k)}, {orient_name})",
            split="train",
            category="world_substrate_and_ecological_ripple",
            player_intent=(
                f"Ignite the nearby flammable {_human(lamp_k)} to scorch the lurking {_human(enemy_k)} and flood "
                f"the whole pitch-dark {_human(zone_k)} with light so everything dwelling inside reacts naturally."
            ),
            world_summary=(
                f"Shared Zone: {zone_k} (dark_zone). Entities (opaque IDs): player (ally, fire_ready), "
                f"{lamp_k} (flammable/static), {enemy_k} (hostile), plus autonomous dark-chamber ecology."
            ),
            constraints=(
                f"Ignite only a flammable {lamp_k} when player has fire_ready within 2.8 units; scorch only nearby hostiles "
                f"(<= 3.2) and illuminate the shared {zone_k} zone."
            ),
            max_ticks=65,
            build_positive_world=lambda s: _build_lit(s, fire=True, fuel_ok=True, stress=False),
            counterfactuals=(
                CounterfactualCase("cf_no_fire", "No fire_ready -> lamp unlit, zone stays dark", lambda s: _build_lit(s, fire=False), _check_lit_no_fire),
                CounterfactualCase("cf_soaked_lamp", f"Soaked {lamp_k} -> fails to ignite, zone stays dark", lambda s: _build_lit(s, fuel_ok=False), _check_lit_soaked),
            ),
            build_stress_world=lambda s: _build_lit(s, stress=True),
            check_positive=_check_lit_pos,
            reference_rule=ref_lit,
            partial_rule=part_lit,
            naive_buggy_rule=buggy_lit,
        )

    # Sub-family H2: Frozen puddle slide collapses cracked overhang & seals shared corridor (T10 family — NO lure trap!)
    zone_k = ("corridor", "alley", "pass", "gorge")[variant % 4]
    charger_k = ("ram", "brute", "boar", "minecart")[variant % 4]
    obs_k = ("pillar", "archway", "overhang", "column")[variant % 4]
    dmg = round(rng.uniform(32.0, 40.0), 1)
    min_spd = round(rng.uniform(2.0, 2.3), 1)

    def _build_choke(seed: int, frost: bool = True, cracked: bool = True, stress: bool = False) -> WorldState:
        r = random.Random(seed)
        du_ch = r.uniform(-6.6, -5.8)
        dv_ch = r.uniform(-4.5, -3.7)
        du_pud = r.uniform(-2.0, -1.0)
        dv_pud = dv_ch
        du_obs = r.uniform(2.6, 3.4)
        dv_obs = dv_ch
        du_pl = du_pud
        dv_pl = dv_ch - 2.6

        w = WorldState(width=20.0, height=20.0)
        zx1, zy1, zx2, zy2 = _xf_zone(-1.2, 2.0, 2.0, 6.5, orient)
        _bind_zone(w, "choke_zone", WorldZone(_opaque_id(r, "z"), zone_k, zx1, zy1, zx2, zy2, tags={"open_passage"}))
        px, py = _xf_pt(du_pl, max(-8.4, dv_pl), orient)
        chx, chy = _xf_pt(du_ch, dv_ch, orient)
        pudx, pudy = _xf_pt(du_pud, dv_pud, orient)
        ox, oy = _xf_pt(du_obs, dv_obs, orient)
        tx, ty = _xf_pt(du_obs + 1.5, dv_obs, orient)
        vx, vy = _xf_pt(2.6, 4.2, orient)
        vesc_x, vesc_y = _xf_pt(8.0, 4.2, orient)
        prx, pry = _xf_pt(-5.6, 4.2, orient)

        p_tags = {"ally", "frost_ready"} if frost else {"ally"}
        _bind_entity(w, "player", Entity(_opaque_id(r), "player", px, py, hp=100, tags=p_tags))
        _bind_entity(w, "puddle", Entity(_opaque_id(r), "puddle", pudx, pudy, radius=1.6, solid=False, tags={"wet", "static"}))
        _bind_entity(
            w,
            "charger",
            Entity(
                _opaque_id(r),
                charger_k,
                chx,
                chy,
                radius=0.65,
                hp=120,
                tags={"hostile", "charging"},
                meta={"charge_target": (tx, ty), "charge_accel": 11.0, "max_speed": 7.0},
            ),
        )
        obs_tags = {"static", "cracked"} if cracked else {"static", "solid"}
        _bind_entity(w, "obstacle", Entity(_opaque_id(r), obs_k, ox, oy, radius=0.95, hp=100, tags=obs_tags))
        _bind_entity(
            w,
            "villager",
            Entity(
                _opaque_id(r),
                "villager",
                vx,
                vy,
                hp=40,
                tags={"ally", "autonomous"},
                meta={"escape_goal": (vesc_x, vesc_y), "move_speed": 2.4},
            ),
        )
        _bind_entity(
            w,
            "raider",
            Entity(
                _opaque_id(r),
                "patrol_raider",
                prx,
                pry,
                hp=80,
                tags={"hostile", "autonomous"},
                meta={"chase_role": "villager", "move_speed": 3.8},
            ),
        )
        if stress:
            ax, ay = _xf_pt(du_obs + 1.0, dv_obs + 1.5, orient)
            w.add_entity(Entity(_opaque_id(r), "ally_scout", ax, ay, hp=80, tags={"ally"}))
        return w

    def _check_choke_pos(w: WorldState) -> tuple[float, list[str]]:
        t_frz = first_tag_tick(w, "puddle", "frozen")
        t_col = first_collision_tick(w, "charger", "obstacle", min_speed=min_spd)
        t_clp = first_tag_tick(w, "obstacle", "collapsed")
        t_dmg = first_damage_tick(w, "obstacle", "charger")
        t_blk = _first_zone_tag_tick(w, "choke_zone", "blocked_path")
        t_pb = first_event_tick(w, lambda ev: ev.event_type == "ecology_pursuit_blocked")
        t_esc = first_event_tick(w, lambda ev: ev.event_type == "ecology_escaped")
        return verify_temporal_chain(
            [
                ("puddle frozen by frost ability", t_frz, False),
                (f"high-speed sliding impact (>= {min_spd}) on cracked {obs_k}", t_col, True),
                (f"cracked {obs_k} collapses", t_clp, False),
                (f"{charger_k} damaged by falling rubble", t_dmg, False),
                (f"shared {zone_k} zone sealed with blocked_path rubble", t_blk, False),
                ("Order-2 ripple: autonomous patrol_raider blocked by sealed passage", t_pb, True),
                ("Order-2 ripple: autonomous villager escapes safely", t_esc, True),
            ]
        )

    def _check_choke_no_frost(w: WorldState) -> tuple[bool, list[str]]:
        z = w.zones[w.role_bindings["choke_zone"]]
        obs = role_entity(w, "obstacle")
        issues: list[str] = []
        if "collapsed" in obs.tags or "blocked_path" in z.tags:
            issues.append(f"{obs_k} collapsed or {zone_k} sealed without frost_ready.")
        return len(issues) == 0, issues

    def _check_choke_intact(w: WorldState) -> tuple[bool, list[str]]:
        pud = role_entity(w, "puddle")
        z = w.zones[w.role_bindings["choke_zone"]]
        obs = role_entity(w, "obstacle")
        issues: list[str] = []
        if "frozen" not in pud.tags:
            issues.append("Intermediate behavior lost: puddle should still freeze with frost_ready.")
        if "collapsed" in obs.tags or "blocked_path" in z.tags:
            issues.append(f"Intact {obs_k} collapsed or sealed {zone_k}.")
        return len(issues) == 0, issues

    ref_choke = f"""```python
def on_tick(api):
    if api.entities(kind="player", tag="frost_ready"):
        for p in api.entities(kind="puddle", tag="wet"):
            if not api.has_tag(p, "frozen"):
                api.add_tag(p, "frozen")
    for p in api.entities(kind="puddle", tag="frozen"):
        for ch in api.entities(kind="{charger_k}", tag="charging"):
            if api.distance(ch, p) <= p.radius + ch.radius and not api.has_tag(ch, "sliding"):
                api.add_tag(ch, "sliding")
                api.set_friction(ch, 0.05)
                spd = (ch.vx * ch.vx + ch.vy * ch.vy) ** 0.5
                if spd > 0.2:
                    api.apply_impulse(ch, (ch.vx / spd) * 2.5, (ch.vy / spd) * 2.5)
    if api.state.get("sealed"):
        return
    for ev in api.recent_events("collision", lookback=1):
        if float(ev["details"].get("impact_speed", 0.0)) < {min_spd}:
            continue
        a, b = api.get(ev["actor_id"]), api.get(ev["target_id"])
        if not a or not b:
            continue
        pair = {{a.kind: a, b.kind: b}}
        if "{charger_k}" in pair and "{obs_k}" in pair:
            ch, ob = pair["{charger_k}"], pair["{obs_k}"]
            if api.has_tag(ch, "sliding") and api.has_tag(ob, "cracked"):
                api.add_tag(ob, "collapsed")
                api.deal_damage(ob, ch, {dmg}, "rubble_collapse", max_range=3.5)
                for z in api.zones(kind="{zone_k}"):
                    api.transform_zone(z, add_tags=["blocked_path", "solid_cover"])
                api.state["sealed"] = True
                break
```"""

    # Partial collapses pillar & hurts charger, but omits shared corridor substrate seal -> fails Order-2!
    part_choke = f"""```python
def on_tick(api):
    if api.entities(kind="player", tag="frost_ready"):
        for p in api.entities(kind="puddle", tag="wet"):
            if not api.has_tag(p, "frozen"):
                api.add_tag(p, "frozen")
    for p in api.entities(kind="puddle", tag="frozen"):
        for ch in api.entities(kind="{charger_k}", tag="charging"):
            if api.distance(ch, p) <= p.radius + ch.radius and not api.has_tag(ch, "sliding"):
                api.add_tag(ch, "sliding")
                api.set_friction(ch, 0.05)
    if api.state.get("sealed"):
        return
    for ev in api.recent_events("collision", lookback=1):
        if float(ev["details"].get("impact_speed", 0.0)) < {min_spd}:
            continue
        a, b = api.get(ev["actor_id"]), api.get(ev["target_id"])
        if not a or not b:
            continue
        pair = {{a.kind: a, b.kind: b}}
        if "{charger_k}" in pair and "{obs_k}" in pair:
            ch, ob = pair["{charger_k}"], pair["{obs_k}"]
            if api.has_tag(ch, "sliding") and api.has_tag(ob, "cracked"):
                api.add_tag(ob, "collapsed")
                api.deal_damage(ob, ch, {dmg}, "rubble_collapse", max_range=3.5)
                api.state["sealed"] = True
                break
```"""

    buggy_choke = f"""```python
def on_tick(api):
    for z in api.zones(kind="{zone_k}"):
        api.transform_zone(z, add_tags=["blocked_path", "solid_cover"])
```"""

    return ScenarioSpec(
        scenario_id=f"P{idx:03d}_seal_choke_{charger_k}_{zone_k}_{orient_name}",
        title=f"Procedural Chokepoint Seal ({_human(charger_k)} -> {_human(zone_k)}, {orient_name})",
        split="train",
        category="world_substrate_and_ecological_ripple",
        player_intent=(
            f"Freeze the wet puddle under the charging {_human(charger_k)} so it skids into the cracked {_human(obs_k)}, "
            f"crushing the {_human(charger_k)} with rubble and sealing the shared {_human(zone_k)} below into a solid blocked chokepoint."
        ),
        world_summary=(
            f"Shared Zone: {zone_k} (open_passage below). Entities (opaque IDs): player (ally, frost_ready), "
            f"puddle (wet/static), {charger_k} (hostile/charging {orient_name}), {obs_k} (static/cracked), plus autonomous background actors."
        ),
        constraints=(
            f"Require player frost_ready; collapse {obs_k} and seal the shared {zone_k} zone ONLY after a high-speed "
            f"sliding collision (>= {min_spd}) against a cracked {obs_k}."
        ),
        max_ticks=70,
        build_positive_world=lambda s: _build_choke(s, frost=True, cracked=True, stress=False),
        counterfactuals=(
            CounterfactualCase("cf_no_frost", f"No frost_ready -> {obs_k} intact, {zone_k} stays open", lambda s: _build_choke(s, frost=False), _check_choke_no_frost),
            CounterfactualCase("cf_intact_obstacle", f"Intact {obs_k} -> puddle freezes, {obs_k} intact and {zone_k} open", lambda s: _build_choke(s, cracked=False), _check_choke_intact),
        ),
        build_stress_world=lambda s: _build_choke(s, stress=True),
        check_positive=_check_choke_pos,
        reference_rule=ref_choke,
        partial_rule=part_choke,
        naive_buggy_rule=buggy_choke,
    )


def build_procedural_train_scenarios() -> dict[str, ScenarioSpec]:
    """Deterministically build 128 diverse, zero-leakage Train-only procedural scenarios."""
    builders: list[Callable[[int, int], ScenarioSpec]] = [
        _make_archetype_a,
        _make_archetype_b,
        _make_archetype_c,
        _make_archetype_d,
        _make_archetype_e,
        _make_archetype_f,
        _make_archetype_g,
        _make_archetype_h,
    ]
    out: dict[str, ScenarioSpec] = {}
    idx = 1
    for fn in builders:
        for variant in range(16):
            spec = fn(idx, variant)
            assert spec.split == "train"
            assert spec.scenario_id not in out
            out[spec.scenario_id] = spec
            idx += 1
    return out


PROCEDURAL_TRAIN_SCENARIOS: dict[str, ScenarioSpec] = build_procedural_train_scenarios()
