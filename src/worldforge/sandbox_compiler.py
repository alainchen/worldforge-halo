"""AST-safe deterministic rule compiler and physics-bounded World API.

Every LLM-generated emergent mechanic rule is statically verified via Python's
`ast` module, compiled into an isolated namespace with zero I/O or imports, and
executed exclusively through `SafeWorldAPI` which enforces physical conservation,
proximity, damage caps, spawn budgets, and per-tick CPU budgets.
"""

from __future__ import annotations

import ast
import math
import re
from dataclasses import dataclass
from typing import Any, Callable

from worldforge.world import Entity, WorldState, WorldZone

# Allowed built-ins inside compiled emergent rules
SAFE_BUILTINS: dict[str, Any] = {
    "abs": abs,
    "all": all,
    "any": any,
    "bool": bool,
    "dict": dict,
    "enumerate": enumerate,
    "float": float,
    "int": int,
    "len": len,
    "list": list,
    "max": max,
    "min": min,
    "range": range,
    "round": round,
    "set": set,
    "sorted": sorted,
    "str": str,
    "sum": sum,
    "tuple": tuple,
    "zip": zip,
}

SAFE_MATH: dict[str, Any] = {
    "sqrt": math.sqrt,
    "hypot": math.hypot,
    "sin": math.sin,
    "cos": math.cos,
    "atan2": math.atan2,
    "pi": math.pi,
}

FORBIDDEN_NODES = (
    ast.Import,
    ast.ImportFrom,
    ast.Global,
    ast.Nonlocal,
    ast.Delete,
    ast.With,
    ast.AsyncWith,
    ast.AsyncFunctionDef,
    ast.AsyncFor,
    ast.Await,
    ast.Try,
    ast.Raise,
    ast.ClassDef,
    ast.Yield,
    ast.YieldFrom,
)

FORBIDDEN_CALL_NAMES = {
    "open",
    "exec",
    "eval",
    "compile",
    "__import__",
    "getattr",
    "setattr",
    "delattr",
    "vars",
    "dir",
    "globals",
    "locals",
    "input",
    "print",
    "breakpoint",
    "type",
    "object",
    "super",
    "memoryview",
    "bytearray",
}

ALLOWED_RULE_TAGS = {
    "lit",
    "burning",
    "wet",
    "frozen",
    "conductive",
    "sliding",
    "stunned",
    "blinded",
    "distracted",
    "lured",
    "triggered",
    "collapsed",
    "ignited",
    "destroyed",
    "fleeing",
    "smoke",
    "opaque",
    "wind_driven",
    "acoustic",
    "alerted",
    "flanked",
    "tied",
    "walkable_ice",
    "impassable_water",
    "solid_cover",
    "blocked_path",
    "dark_zone",
    "lit_zone",
    "smoke_zone",
    "hazard_zone",
    "conductive_zone",
}


class RuleExecutionError(RuntimeError):
    """Raised when a compiled rule violates runtime physics or budget limits."""


@dataclass(frozen=True)
class ZoneView:
    """Immutable read-only snapshot of a shared terrain/affordance zone."""

    id: str
    kind: str
    x_min: float
    y_min: float
    x_max: float
    y_max: float
    friction: float
    tags: frozenset[str]

    def contains(self, x: float, y: float, pad: float = 0.0) -> bool:
        return (self.x_min - pad) <= x <= (self.x_max + pad) and (self.y_min - pad) <= y <= (self.y_max + pad)


@dataclass(frozen=True)
class EntityView:
    """Immutable read-only snapshot of an entity exposed to compiled rules."""

    id: str
    kind: str
    x: float
    y: float
    vx: float
    vy: float
    radius: float
    hp: float
    max_hp: float
    friction: float
    alive: bool
    tags: frozenset[str]
    meta: dict[str, Any]

    @property
    def speed(self) -> float:
        return math.hypot(self.vx, self.vy)


class SafeWorldAPI:
    """Bounded actuator & query interface enforcing physical & balance invariants."""

    MAX_OPS_PER_TICK = 120
    MAX_SPAWNS_PER_EPISODE = 12
    MAX_SINGLE_DAMAGE = 45.0
    MAX_DAMAGE_PER_TICK = 120.0
    MAX_EPISODE_DAMAGE_PER_TARGET = 90.0
    MAX_SPEED_CMD = 6.5
    MAX_IMPULSE = 8.0
    MAX_ATTACH_RANGE = 3.0
    MAX_EFFECT_RADIUS = 5.0

    def __init__(self, world: WorldState) -> None:
        self._world = world
        self._ops_this_tick = 0
        self._damage_this_tick = 0.0
        self._damage_per_target: dict[str, float] = {}

    def reset_tick_budget(self) -> None:
        self._ops_this_tick = 0
        self._damage_this_tick = 0.0

    def _charge_op(self, cost: int = 1) -> None:
        self._ops_this_tick += cost
        if self._ops_this_tick > self.MAX_OPS_PER_TICK:
            self._world.invariant_violations.append(
                f"tick={self._world.tick}: per-tick operation budget exceeded ({self._ops_this_tick}>{self.MAX_OPS_PER_TICK})"
            )
            raise RuleExecutionError("Per-tick operation budget exceeded (60fps safety guard).")

    def _view(self, ent: Entity) -> EntityView:
        return EntityView(
            id=ent.id,
            kind=ent.kind,
            x=ent.x,
            y=ent.y,
            vx=ent.vx,
            vy=ent.vy,
            radius=ent.radius,
            hp=ent.hp,
            max_hp=ent.max_hp,
            friction=ent.friction,
            alive=ent.alive,
            tags=frozenset(ent.tags),
            meta=dict(ent.meta),
        )

    def _eid(self, ref: str | EntityView) -> str:
        """Accept either a string entity_id or an EntityView object ergonomically."""
        if isinstance(ref, EntityView):
            return ref.id
        if isinstance(ref, str):
            return ref
        raise RuleExecutionError(f"Expected entity_id (str) or EntityView, got {type(ref).__name__}.")

    # ---- Read-only queries ----

    @property
    def tick(self) -> int:
        return self._world.tick

    @property
    def dt(self) -> float:
        return self._world.dt

    @property
    def wind(self) -> tuple[float, float]:
        return self._world.wind

    @property
    def state(self) -> dict[str, Any]:
        return self._world.rule_state

    def get(self, entity_id: str | EntityView) -> EntityView | None:
        self._charge_op()
        ent = self._world.entities.get(self._eid(entity_id))
        return self._view(ent) if ent is not None else None

    def entities(
        self,
        kind: str | None = None,
        tag: str | None = None,
        alive_only: bool = True,
    ) -> list[EntityView]:
        self._charge_op()
        out: list[EntityView] = []
        for ent in self._world.entities.values():
            if alive_only and not ent.alive:
                continue
            if kind is not None and ent.kind != kind:
                continue
            if tag is not None and tag not in ent.tags:
                continue
            out.append(self._view(ent))
        return out

    def distance(self, a_id: str | EntityView, b_id: str | EntityView) -> float:
        self._charge_op()
        a = self._world.entities.get(self._eid(a_id))
        b = self._world.entities.get(self._eid(b_id))
        if a is None or b is None:
            return float("inf")
        return a.distance_to(b)

    def has_tag(self, entity_id: str | EntityView, tag: str) -> bool:
        self._charge_op()
        ent = self._world.entities.get(self._eid(entity_id))
        return ent is not None and tag in ent.tags

    def has_line_of_sight(self, a_id: str | EntityView, b_id: str | EntityView) -> bool:
        self._charge_op(2)
        return self._world.has_line_of_sight(self._eid(a_id), self._eid(b_id))

    def _zid(self, ref: str | ZoneView) -> str:
        if isinstance(ref, ZoneView):
            return ref.id
        if isinstance(ref, str):
            return ref
        raise RuleExecutionError(f"Expected zone_id (str) or ZoneView, got {type(ref).__name__}.")

    def _zone_view(self, z: WorldZone) -> ZoneView:
        return ZoneView(
            id=z.id,
            kind=z.kind,
            x_min=z.x_min,
            y_min=z.y_min,
            x_max=z.x_max,
            y_max=z.y_max,
            friction=z.friction,
            tags=frozenset(z.tags),
        )

    def zones(self, kind: str | None = None, tag: str | None = None) -> list[ZoneView]:
        """Query shared terrain/affordance zones (e.g., rivers, dark zones)."""
        self._charge_op()
        out: list[ZoneView] = []
        for z in self._world.zones.values():
            if kind is not None and z.kind != kind:
                continue
            if tag is not None and tag not in z.tags:
                continue
            out.append(self._zone_view(z))
        return out

    def transform_zone(
        self,
        zone_id: str | ZoneView,
        add_tags: list[str] | None = None,
        remove_tags: list[str] | None = None,
        friction: float | None = None,
    ) -> bool:
        """Mutate a shared world terrain/affordance zone so ALL autonomous agents perceive the change."""
        self._charge_op(2)
        zid = self._zid(zone_id)
        z = self._world.zones.get(zid)
        if z is None:
            return False
        added: list[str] = []
        for t in add_tags or []:
            if t not in ALLOWED_RULE_TAGS:
                self._world.invariant_violations.append(
                    f"tick={self._world.tick}: disallowed zone tag '{t}' on '{zid}'"
                )
                return False
            if t not in z.tags:
                z.tags.add(t)
                added.append(t)
        removed: list[str] = []
        for t in remove_tags or []:
            if t in z.tags:
                z.tags.discard(t)
                removed.append(t)
        if friction is not None:
            if not math.isfinite(friction):
                return False
            z.friction = max(0.02, min(5.0, float(friction)))
        if added or removed or friction is not None:
            self._world.log_event(
                "zone_transformed",
                zid,
                details={"added": added, "removed": removed, "friction": round(z.friction, 3)},
            )
        return True

    def recent_events(self, event_type: str | None = None, lookback: int = 2) -> list[dict[str, Any]]:
        self._charge_op()
        min_tick = max(0, self._world.tick - lookback)
        return [
            ev.to_dict()
            for ev in self._world.events
            if ev.tick >= min_tick and (event_type is None or ev.event_type == event_type)
        ]

    # ---- Physics-bounded actuators ----

    def attach(self, child_id: str | EntityView, parent_id: str | EntityView) -> bool:
        """Physically attach a small/portable object to a nearby carrier."""
        self._charge_op(2)
        cid = self._eid(child_id)
        pid = self._eid(parent_id)
        child = self._world.entities.get(cid)
        parent = self._world.entities.get(pid)
        if child is None or parent is None or not child.alive or not parent.alive:
            return False
        if "static" in child.tags:
            self._world.invariant_violations.append(
                f"tick={self._world.tick}: cannot attach static entity '{cid}'"
            )
            return False
        if child.distance_to(parent) > self.MAX_ATTACH_RANGE:
            return False
        self._world.attachments[cid] = pid
        child.tags.add("tied")
        self._world.log_event("attached", cid, pid)
        return True

    def add_tag(self, entity_id: str | EntityView, tag: str) -> bool:
        self._charge_op()
        eid = self._eid(entity_id)
        if tag not in ALLOWED_RULE_TAGS:
            self._world.invariant_violations.append(
                f"tick={self._world.tick}: disallowed tag '{tag}' on '{eid}'"
            )
            return False
        ent = self._world.entities.get(eid)
        if ent is None or not ent.alive:
            return False
        if tag not in ent.tags:
            ent.tags.add(tag)
            self._world.log_event("tag_added", eid, details={"tag": tag})
        return True

    def remove_tag(self, entity_id: str | EntityView, tag: str) -> bool:
        self._charge_op()
        ent = self._world.entities.get(self._eid(entity_id))
        if ent is None:
            return False
        ent.tags.discard(tag)
        return True

    def set_friction(self, entity_id: str | EntityView, friction: float) -> bool:
        self._charge_op()
        eid = self._eid(entity_id)
        ent = self._world.entities.get(eid)
        if ent is None or not ent.alive:
            return False
        if not math.isfinite(friction):
            self._world.invariant_violations.append(
                f"tick={self._world.tick}: non-finite friction on '{eid}'"
            )
            return False
        ent.friction = max(0.02, min(5.0, float(friction)))
        return True

    def apply_impulse(self, entity_id: str | EntityView, dvx: float, dvy: float) -> bool:
        self._charge_op(2)
        eid = self._eid(entity_id)
        ent = self._world.entities.get(eid)
        if ent is None or not ent.alive or "static" in ent.tags:
            return False
        if not (math.isfinite(dvx) and math.isfinite(dvy)):
            self._world.invariant_violations.append(
                f"tick={self._world.tick}: non-finite impulse on '{eid}'"
            )
            return False
        mag = math.hypot(dvx, dvy)
        if mag > self.MAX_IMPULSE:
            scale = self.MAX_IMPULSE / mag
            dvx *= scale
            dvy *= scale
        ent.vx += dvx
        ent.vy += dvy
        return True

    def move_toward(self, entity_id: str | EntityView, target_x: float, target_y: float, speed: float = 3.0) -> bool:
        self._charge_op(2)
        ent = self._world.entities.get(self._eid(entity_id))
        if ent is None or not ent.alive or "static" in ent.tags or "stunned" in ent.tags:
            return False
        if not (math.isfinite(target_x) and math.isfinite(target_y) and math.isfinite(speed)):
            return False
        clamped_speed = max(0.0, min(self.MAX_SPEED_CMD, float(speed)))
        dx = target_x - ent.x
        dy = target_y - ent.y
        dist = math.hypot(dx, dy)
        if dist < 1e-6:
            return True
        ent.vx = (dx / dist) * clamped_speed
        ent.vy = (dy / dist) * clamped_speed
        return True

    def deal_damage(
        self,
        source_id: str | EntityView,
        target_id: str | EntityView,
        amount: float,
        reason: str = "emergent_effect",
        max_range: float = 5.0,
    ) -> bool:
        """Deal physically-grounded, balance-capped damage from a nearby source."""
        self._charge_op(2)
        sid = self._eid(source_id)
        tid = self._eid(target_id)
        src = self._world.entities.get(sid)
        tgt = self._world.entities.get(tid)
        if src is None or tgt is None or not tgt.alive:
            return False
        if not math.isfinite(amount) or amount <= 0.0:
            return False
        if amount > self.MAX_SINGLE_DAMAGE:
            self._world.invariant_violations.append(
                f"tick={self._world.tick}: damage {amount:.1f} exceeds single-event balance cap ({self.MAX_SINGLE_DAMAGE})"
            )
            return False
        clamped_range = min(float(max_range), self.MAX_EFFECT_RADIUS)
        if src.distance_to(tgt) > clamped_range + src.radius + tgt.radius:
            self._world.invariant_violations.append(
                f"tick={self._world.tick}: remote damage violation from '{sid}' to '{tid}' (dist={src.distance_to(tgt):.2f} > {clamped_range:.2f})"
            )
            return False
        if self._damage_this_tick + amount > self.MAX_DAMAGE_PER_TICK:
            self._world.invariant_violations.append(
                f"tick={self._world.tick}: per-tick damage budget exceeded ({self._damage_this_tick + amount:.1f}>{self.MAX_DAMAGE_PER_TICK})"
            )
            return False
        prior_target_dmg = self._damage_per_target.get(tid, 0.0)
        if prior_target_dmg + amount > self.MAX_EPISODE_DAMAGE_PER_TARGET:
            self._world.invariant_violations.append(
                f"tick={self._world.tick}: cumulative episode damage on '{tid}' ({prior_target_dmg + amount:.1f}) exceeds anti-DoT cap ({self.MAX_EPISODE_DAMAGE_PER_TARGET})"
            )
            return False

        self._damage_this_tick += amount
        self._damage_per_target[tid] = prior_target_dmg + amount
        self._world.total_rule_damage += amount
        tgt.hp = max(0.0, tgt.hp - amount)
        if "ally" in tgt.tags or tgt.kind == "player":
            self._world.friendly_damage_events.append(
                {"tick": self._world.tick, "source": sid, "target": tid, "amount": amount, "reason": reason}
            )
        self._world.log_event(
            "damage",
            sid,
            tid,
            {"amount": round(amount, 2), "reason": reason},
        )
        return True

    def spawn_effect(
        self,
        effect_id: str,
        kind: str,
        x: float,
        y: float,
        radius: float = 2.0,
        tags: list[str] | None = None,
        vx: float = 0.0,
        vy: float = 0.0,
    ) -> bool:
        """Spawn a bounded physical effect (puddle, smoke_cloud, rubble, sound_wave)."""
        self._charge_op(3)
        if effect_id in self._world.entities:
            return False
        if self._world.spawned_count >= self.MAX_SPAWNS_PER_EPISODE:
            self._world.invariant_violations.append(
                f"tick={self._world.tick}: entity spawn spam limit exceeded ({self.MAX_SPAWNS_PER_EPISODE})"
            )
            return False
        if not (math.isfinite(x) and math.isfinite(y) and math.isfinite(radius)):
            return False
        if radius <= 0.0 or radius > self.MAX_EFFECT_RADIUS:
            self._world.invariant_violations.append(
                f"tick={self._world.tick}: effect radius {radius} outside (0, {self.MAX_EFFECT_RADIUS}]"
            )
            return False
        clean_tags: set[str] = set()
        for t in tags or []:
            if t not in ALLOWED_RULE_TAGS:
                self._world.invariant_violations.append(
                    f"tick={self._world.tick}: disallowed spawn tag '{t}'"
                )
                return False
            clean_tags.add(t)

        self._world.spawned_count += 1
        ent = Entity(
            id=effect_id,
            kind=kind,
            x=max(0.0, min(self._world.width, float(x))),
            y=max(0.0, min(self._world.height, float(y))),
            vx=float(vx),
            vy=float(vy),
            radius=float(radius),
            mass=0.5,
            hp=10.0,
            max_hp=10.0,
            friction=0.5,
            solid=False,
            tags=clean_tags,
        )
        self._world.add_entity(ent)
        self._world.log_event(
            "spawn_effect",
            effect_id,
            details={"kind": kind, "radius": radius, "tags": sorted(clean_tags)},
        )
        return True

    def emit_event(
        self,
        event_type: str,
        actor_id: str | EntityView,
        target_id: str | EntityView | None = None,
        details: dict[str, Any] | None = None,
    ) -> None:
        self._charge_op()
        self._world.log_event(
            event_type,
            self._eid(actor_id),
            self._eid(target_id) if target_id is not None else None,
            details,
        )


@dataclass
class CompileResult:
    ok: bool
    fn: Callable[[SafeWorldAPI], None] | None = None
    errors: list[str] | None = None
    source: str = ""


def extract_code_block(text: str) -> str:
    """Extract Python source code from fenced or truncated markdown completions."""
    match = re.search(r"```(?:python|py)?\s*\n(.*?)```", text, flags=re.DOTALL | re.IGNORECASE)
    if match:
        return match.group(1).strip()
    # Handle truncated response that opened a fence without closing it
    open_match = re.search(r"```(?:python|py)?\s*\n(.*)", text, flags=re.DOTALL | re.IGNORECASE)
    if open_match:
        return open_match.group(1).strip()
    return text.strip()


class SafeRuleCompiler:
    """Static AST security checker + isolated compiler for emergent game rules."""

    MAX_SOURCE_CHARS = 8000
    MAX_AST_NODES = 600

    def compile(self, raw_source: str) -> CompileResult:
        source = extract_code_block(raw_source)
        errors: list[str] = []

        if not source:
            return CompileResult(ok=False, errors=["Empty rule source code."], source=source)
        if len(source) > self.MAX_SOURCE_CHARS:
            return CompileResult(
                ok=False,
                errors=[f"Rule source too long ({len(source)} > {self.MAX_SOURCE_CHARS} chars)."],
                source=source,
            )

        try:
            tree = ast.parse(source, mode="exec")
        except SyntaxError as exc:
            return CompileResult(
                ok=False,
                errors=[f"SyntaxError at line {exc.lineno}: {exc.msg}"],
                source=source,
            )

        nodes = list(ast.walk(tree))
        if len(nodes) > self.MAX_AST_NODES:
            errors.append(f"Rule complexity too high ({len(nodes)} > {self.MAX_AST_NODES} AST nodes).")

        has_on_tick = False
        for node in nodes:
            if isinstance(node, FORBIDDEN_NODES):
                errors.append(
                    f"Forbidden construct '{type(node).__name__}' at line {getattr(node, 'lineno', '?')}."
                )
            elif isinstance(node, ast.FunctionDef) and node.name == "on_tick":
                has_on_tick = True
                if len(node.args.args) != 1:
                    errors.append("`on_tick` must accept exactly one argument: `def on_tick(api):`.")
            elif isinstance(node, ast.Attribute):
                if node.attr.startswith("_"):
                    errors.append(
                        f"Private/dunder attribute access '.{node.attr}' is forbidden (line {node.lineno})."
                    )
            elif isinstance(node, ast.Name):
                if node.id.startswith("__"):
                    errors.append(
                        f"Dunder identifier '{node.id}' is forbidden (line {node.lineno})."
                    )
            elif isinstance(node, ast.Call):
                if isinstance(node.func, ast.Name) and node.func.id in FORBIDDEN_CALL_NAMES:
                    errors.append(
                        f"Forbidden call '{node.func.id}()' at line {node.lineno}."
                    )
            elif isinstance(node, ast.While):
                errors.append(
                    f"`while` loops are forbidden for 60fps termination safety (line {node.lineno}); use bounded `for` loops."
                )

        if not has_on_tick:
            errors.append("Rule must define `def on_tick(api):`.")

        if errors:
            return CompileResult(ok=False, errors=errors, source=source)

        namespace: dict[str, Any] = {
            "__builtins__": SAFE_BUILTINS,
            "math": type("SafeMath", (), SAFE_MATH)(),
        }
        try:
            compiled = compile(tree, filename="<emergent_rule>", mode="exec")
            exec(compiled, namespace, namespace)  # noqa: S102 (AST-whitelisted sandbox)
        except Exception as exc:  # noqa: BLE001
            return CompileResult(
                ok=False,
                errors=[f"Compilation runtime error: {type(exc).__name__}: {exc}"],
                source=source,
            )

        fn = namespace.get("on_tick")
        if not callable(fn):
            return CompileResult(ok=False, errors=["`on_tick` is not callable."], source=source)
        return CompileResult(ok=True, fn=fn, errors=[], source=source)
