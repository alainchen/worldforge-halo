"""Deterministic headless 2D/2.5D physics & Smart-Object game world for WorldForge-RL.

Designed for sub-millisecond rollouts in Halo async multi-turn GRPO loops while
producing clean JSON frame replays for web-based (Lovable / Three.js) visualization.
"""

from __future__ import annotations

import copy
import math
from dataclasses import dataclass, field
from typing import Any


@dataclass
class Entity:
    """A physical actor or Smart Object in the simulation world."""

    id: str
    kind: str
    x: float
    y: float
    vx: float = 0.0
    vy: float = 0.0
    radius: float = 0.5
    mass: float = 1.0
    hp: float = 100.0
    max_hp: float | None = None
    friction: float = 1.8
    solid: bool = True
    tags: set[str] = field(default_factory=set)
    meta: dict[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.max_hp is None:
            self.max_hp = self.hp

    @property
    def alive(self) -> bool:
        return self.hp > 0.0 and "destroyed" not in self.tags

    def distance_to(self, other: "Entity") -> float:
        return math.hypot(self.x - other.x, self.y - other.y)

    def speed(self) -> float:
        return math.hypot(self.vx, self.vy)

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "kind": self.kind,
            "x": round(self.x, 3),
            "y": round(self.y, 3),
            "vx": round(self.vx, 3),
            "vy": round(self.vy, 3),
            "radius": self.radius,
            "hp": round(self.hp, 2),
            "max_hp": self.max_hp,
            "friction": round(self.friction, 3),
            "alive": self.alive,
            "tags": sorted(self.tags),
        }


@dataclass
class WorldEvent:
    """Structured causal event logged during simulation."""

    tick: int
    event_type: str
    actor_id: str
    target_id: str | None = None
    details: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {
            "tick": self.tick,
            "event_type": self.event_type,
            "actor_id": self.actor_id,
            "target_id": self.target_id,
            "details": self.details,
        }


@dataclass
class WorldZone:
    """A shared terrain/affordance zone (e.g., river, bridge, darkness) read by ALL autonomous agents."""

    id: str
    kind: str  # e.g. "river", "dark_zone", "choke_corridor"
    x_min: float
    y_min: float
    x_max: float
    y_max: float
    friction: float = 1.8
    tags: set[str] = field(default_factory=set)

    def contains(self, x: float, y: float, pad: float = 0.0) -> bool:
        return (self.x_min - pad) <= x <= (self.x_max + pad) and (self.y_min - pad) <= y <= (self.y_max + pad)

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "kind": self.kind,
            "x_min": round(self.x_min, 3),
            "y_min": round(self.y_min, 3),
            "x_max": round(self.x_max, 3),
            "y_max": round(self.y_max, 3),
            "friction": round(self.friction, 3),
            "tags": sorted(self.tags),
        }


@dataclass
class WorldState:
    """Deterministic simulation arena with base physics, shared terrain zones, and autonomous ecology."""

    width: float = 20.0
    height: float = 20.0
    dt: float = 0.1
    wind: tuple[float, float] = (0.0, 0.0)
    tick: int = 0
    entities: dict[str, Entity] = field(default_factory=dict)
    zones: dict[str, WorldZone] = field(default_factory=dict)
    events: list[WorldEvent] = field(default_factory=list)
    rule_state: dict[str, Any] = field(default_factory=dict)
    attachments: dict[str, str] = field(default_factory=dict)  # child_id -> parent_id
    role_bindings: dict[str, str] = field(default_factory=dict)  # hidden logical role -> opaque entity/zone id
    record_frames: bool = False
    frames: list[dict[str, Any]] = field(default_factory=list)

    # Telemetry tracked by SafeWorldAPI / Verifier
    spawned_count: int = 0
    total_rule_damage: float = 0.0
    friendly_damage_events: list[dict[str, Any]] = field(default_factory=list)
    invariant_violations: list[str] = field(default_factory=list)

    def add_entity(self, entity: Entity) -> None:
        self.entities[entity.id] = entity

    def add_zone(self, zone: WorldZone) -> None:
        self.zones[zone.id] = zone

    def is_blocked_by_impassable_zone(self, x: float, y: float) -> bool:
        for z in self.zones.values():
            if "impassable_water" in z.tags and z.contains(x, y):
                return True
        return False

    def zone_friction_at(self, x: float, y: float, default_friction: float) -> tuple[float, bool]:
        """Return (effective_friction, on_walkable_ice) from shared world terrain zones."""
        eff = default_friction
        on_ice = False
        for z in self.zones.values():
            if z.contains(x, y):
                if "walkable_ice" in z.tags or "frozen" in z.tags:
                    eff = min(eff, z.friction)
                    on_ice = True
        return eff, on_ice

    def log_event(
        self,
        event_type: str,
        actor_id: str,
        target_id: str | None = None,
        details: dict[str, Any] | None = None,
    ) -> None:
        self.events.append(
            WorldEvent(
                tick=self.tick,
                event_type=event_type,
                actor_id=actor_id,
                target_id=target_id,
                details=details or {},
            )
        )

    def snapshot(self) -> dict[str, Any]:
        return {
            "tick": self.tick,
            "width": self.width,
            "height": self.height,
            "entities": [e.to_dict() for e in self.entities.values()],
            "zones": [z.to_dict() for z in self.zones.values()],
            "events": [ev.to_dict() for ev in self.events if ev.tick == self.tick],
        }

    def clone(self) -> "WorldState":
        return copy.deepcopy(self)

    def has_line_of_sight(self, a_id: str, b_id: str) -> bool:
        """Check whether opaque solid obstacles or smoke clouds block segment A->B."""
        a = self.entities.get(a_id)
        b = self.entities.get(b_id)
        if a is None or b is None:
            return False
        dx = b.x - a.x
        dy = b.y - a.y
        seg_len_sq = dx * dx + dy * dy
        if seg_len_sq < 1e-9:
            return True

        for ent in self.entities.values():
            if ent.id in (a_id, b_id) or not ent.alive:
                continue
            if "opaque" not in ent.tags and "smoke" not in ent.tags and ent.kind != "pillar":
                continue
            t = max(0.0, min(1.0, ((ent.x - a.x) * dx + (ent.y - a.y) * dy) / seg_len_sq))
            proj_x = a.x + t * dx
            proj_y = a.y + t * dy
            if math.hypot(ent.x - proj_x, ent.y - proj_y) <= ent.radius:
                return False
        return True

    def step_base_physics(self) -> None:
        """Advance base world physics and simple NPC baseline instincts (1 tick).

        Note: Unscripted emergent interactions (e.g., tying torches, sliding on frozen
        puddles into pillars, coin-bait traps, conductive water chains, wind-advected
        smoke ambushes, acoustic bell lures) are intentionally NOT hardcoded here.
        Those must be compiled and verified by the runtime rule synthesizer.
        """
        self.tick += 1

        # 1. Baseline NPC instincts (simple pre-authored behaviors)
        for ent in list(self.entities.values()):
            if not ent.alive or "stunned" in ent.tags:
                continue

            # Fleeing goblin runs toward designated retreat/camp point if panicked
            if ent.kind == "goblin" and "fleeing" in ent.tags:
                retreat = ent.meta.get("retreat_target")
                if retreat is not None:
                    rx, ry = retreat
                    dx, dy = rx - ent.x, ry - ent.y
                    dist = math.hypot(dx, dy)
                    if dist > 0.3:
                        speed = float(ent.meta.get("move_speed", 3.5))
                        ent.vx = (dx / dist) * speed
                        ent.vy = (dy / dist) * speed

            # Charging brute accelerates along its charge direction
            if ent.kind == "brute" and "charging" in ent.tags:
                target = ent.meta.get("charge_target")
                if target is not None:
                    tx, ty = target
                    dx, dy = tx - ent.x, ty - ent.y
                    dist = math.hypot(dx, dy)
                    if dist > 0.2:
                        accel = float(ent.meta.get("charge_accel", 10.0))
                        # If sliding on ice (low friction), brute cannot steer well!
                        if "sliding" not in ent.tags:
                            ent.vx += (dx / dist) * accel * self.dt
                            ent.vy += (dy / dist) * accel * self.dt
                            spd = ent.speed()
                            max_spd = float(ent.meta.get("max_speed", 7.5))
                            if spd > max_spd:
                                ent.vx = (ent.vx / spd) * max_spd
                                ent.vy = (ent.vy / spd) * max_spd

            # Autonomous ecological scavenger: seeks food_cache across the world,
            # blocked by impassable_water zones until the shared world substrate changes!
            if ent.kind == "scavenger" and "autonomous" in ent.tags:
                goal = ent.meta.get("ecology_goal")
                if goal is not None:
                    gx, gy = goal
                    dx, dy = gx - ent.x, gy - ent.y
                    dist = math.hypot(dx, dy)
                    if dist > 0.4:
                        step_speed = float(ent.meta.get("move_speed", 3.2))
                        probe_x = ent.x + (dx / dist) * 0.65
                        probe_y = ent.y + (dy / dist) * 0.65
                        if not self.is_blocked_by_impassable_zone(probe_x, probe_y):
                            ent.vx = (dx / dist) * step_speed
                            ent.vy = (dy / dist) * step_speed
                            if "crossed_ice" not in ent.tags:
                                _, on_ice = self.zone_friction_at(ent.x, ent.y, ent.friction)
                                if on_ice:
                                    ent.tags.add("crossed_ice")
                                    self.log_event("ecology_crossed_ice", ent.id)
                        else:
                            # Stranded at the riverbank
                            ent.vx *= 0.2
                            ent.vy *= 0.2
                    elif "reached_goal" not in ent.tags:
                        ent.tags.add("reached_goal")
                        ent.vx = 0.0
                        ent.vy = 0.0
                        self.log_event("ecology_goal_reached", ent.id)

            # Wind advection for drifting gas/smoke clouds
            if ent.kind == "smoke_cloud" and "wind_driven" in ent.tags:
                ent.vx = self.wind[0]
                ent.vy = self.wind[1]

        # 2. Integrate positions + friction damping + impassable water barriers + boundary clamping
        for ent in list(self.entities.values()):
            if not ent.alive:
                continue
            if ent.id in self.attachments:
                continue

            eff_friction, on_ice = self.zone_friction_at(ent.x, ent.y, ent.friction)
            if on_ice and ent.kind == "brute" and "charging" in ent.tags and "sliding" not in ent.tags:
                ent.tags.add("sliding")
                self.log_event("tag_added", ent.id, details={"tag": "sliding"})

            next_x = ent.x + ent.vx * self.dt
            next_y = ent.y + ent.vy * self.dt
            # Non-flying grounded actors respect impassable_water zones (except charging brutes crossing shallow ford if configured)
            if (
                ent.kind == "scavenger"
                and self.is_blocked_by_impassable_zone(next_x, next_y)
                and not self.is_blocked_by_impassable_zone(ent.x, ent.y)
            ):
                ent.vx = 0.0
                ent.vy = 0.0
            else:
                ent.x = next_x
                ent.y = next_y

            # Exponential-like linear drag using shared terrain friction
            damp = max(0.0, 1.0 - eff_friction * self.dt)
            if "charging" not in ent.tags and ent.kind != "smoke_cloud":
                ent.vx *= damp
                ent.vy *= damp
            elif "sliding" in ent.tags:
                # Very low drag when sliding on ice
                ent.vx *= max(0.0, 1.0 - min(eff_friction, 0.15) * self.dt)
                ent.vy *= max(0.0, 1.0 - min(eff_friction, 0.15) * self.dt)

            # Check NaN/Inf invariant
            if not (
                math.isfinite(ent.x)
                and math.isfinite(ent.y)
                and math.isfinite(ent.vx)
                and math.isfinite(ent.vy)
                and math.isfinite(ent.hp)
            ):
                self.invariant_violations.append(
                    f"tick={self.tick}: non-finite state detected on entity '{ent.id}'"
                )
                return

            # Keep inside arena walls
            margin = ent.radius
            if ent.x < margin:
                ent.x = margin
                ent.vx = abs(ent.vx) * 0.2
            elif ent.x > self.width - margin:
                ent.x = self.width - margin
                ent.vx = -abs(ent.vx) * 0.2
            if ent.y < margin:
                ent.y = margin
                ent.vy = abs(ent.vy) * 0.2
            elif ent.y > self.height - margin:
                ent.y = self.height - margin
                ent.vy = -abs(ent.vy) * 0.2

        # 3. Propagate attachments (e.g., torch tied to fleeing goblin)
        for child_id, parent_id in list(self.attachments.items()):
            child = self.entities.get(child_id)
            parent = self.entities.get(parent_id)
            if child is None or parent is None or not parent.alive:
                self.attachments.pop(child_id, None)
                continue
            child.x = parent.x
            child.y = parent.y
            child.vx = parent.vx
            child.vy = parent.vy

        # 4. Pairwise solid collision detection (logs impact events)
        ent_list = [e for e in self.entities.values() if e.alive and e.solid]
        for i in range(len(ent_list)):
            a = ent_list[i]
            for j in range(i + 1, len(ent_list)):
                b = ent_list[j]
                if self.attachments.get(a.id) == b.id or self.attachments.get(b.id) == a.id:
                    continue
                dist = a.distance_to(b)
                min_dist = a.radius + b.radius
                if dist < min_dist and dist > 1e-9:
                    rel_speed = math.hypot(a.vx - b.vx, a.vy - b.vy)
                    if rel_speed > 1.5:
                        self.log_event(
                            "collision",
                            a.id,
                            b.id,
                            {"impact_speed": round(rel_speed, 3)},
                        )
                    # Separate non-static entities softly
                    nx = (b.x - a.x) / dist
                    ny = (b.y - a.y) / dist
                    overlap = min_dist - dist
                    a_static = "static" in a.tags
                    b_static = "static" in b.tags
                    if not a_static and not b_static:
                        a.x -= nx * overlap * 0.5
                        a.y -= ny * overlap * 0.5
                        b.x += nx * overlap * 0.5
                        b.y += ny * overlap * 0.5
                    elif not a_static and b_static:
                        a.x -= nx * overlap
                        a.y -= ny * overlap
                        a.vx *= -0.15
                        a.vy *= -0.15
                    elif a_static and not b_static:
                        b.x += nx * overlap
                        b.y += ny * overlap
                        b.vx *= -0.15
                        b.vy *= -0.15

        if self.record_frames:
            self.frames.append(self.snapshot())
