"""
Base Unit Class
"""

from ursina import Entity, Vec3, color, time
from typing import Optional
from loguru import logger
from game.constants import UNIT_TICK_RATE


class Unit(Entity):
    """
    Base class for all combat units.
    Units are autonomous AI-controlled entities.
    """

    def __init__(
        self,
        faction_id: str,
        unit_type: str,
        position: Vec3,
        max_hp: int,
        speed: float,
        attack_damage: int,
        attack_range: float,
        attack_cooldown: float,
        vision_range: float,
        model: str = "cube",
        unit_color=color.white,
        scale: Vec3 = Vec3(1, 1, 1),
    ):
        """
        Initialize unit.

        Args:
            faction_id: Owning faction
            unit_type: Unit type name
            position: Spawn position
            max_hp: Maximum hit points
            speed: Movement speed
            attack_damage: Base attack damage
            attack_range: Attack range
            attack_cooldown: Time between attacks
            vision_range: Vision range for enemy detection
        """
        self.faction_id = faction_id
        self.unit_type = unit_type
        self.max_hp = max_hp
        self.current_hp = max_hp
        self.speed = speed
        self.attack_damage = attack_damage
        self.attack_range = attack_range
        self.attack_cooldown = attack_cooldown
        self.vision_range = vision_range

        # AI state
        self.squad_ref: Optional["Squad"] = None
        self.ai_controller = None  # BehaviourTree instance
        self.is_player_faction: bool = False

        # Combat state
        self.last_attack_time: float = 0.0
        self.current_target = None
        self.waypoint: Optional[Vec3] = None

        # AI tick accumulator
        self.ai_tick_accumulator: float = 0.0

        super().__init__(
            model=model,
            color=unit_color,
            scale=scale,
            position=position,
            collider="box",
        )

        logger.debug(f"Unit spawned: {unit_type} at {position} for {faction_id}")

    def take_damage(self, amount: int, source=None) -> None:
        """
        Receive damage.

        Args:
            amount: Damage amount
            source: Damage source entity (optional)
        """
        self.current_hp -= amount
        logger.debug(
            f"{self.unit_type} took {amount} damage, HP: {self.current_hp}/{self.max_hp}"
        )

        if self.current_hp <= 0:
            self.on_death(killer=source)

    def attack(self, target: "Unit") -> None:
        """
        Attack a target unit.

        Args:
            target: Target unit
        """
        current_time = time.time()
        if current_time - self.last_attack_time < self.attack_cooldown:
            return  # Still on cooldown

        distance = (self.position - target.position).length()
        if distance > self.attack_range:
            return  # Out of range

        # Deal damage
        if hasattr(target, "take_damage"):
            target.take_damage(self.attack_damage, source=self)
            logger.debug(
                f"{self.unit_type} attacked {target.unit_type if hasattr(target, 'unit_type') else target}"
            )

        self.last_attack_time = current_time
        self.current_target = target

        # TODO: Play attack animation

    def move_to(self, position: Vec3) -> None:
        """
        Set movement destination.

        Args:
            position: Target position
        """
        self.waypoint = position

        # Simple movement (no pathfinding yet)
        direction = (position - self.position).normalized()
        self.position += direction * self.speed * UNIT_TICK_RATE

        # TODO: Use NavMesh pathfinding

    def on_death(self, killer=None) -> None:
        """Called when unit dies."""
        logger.info(f"{self.unit_type} died at {self.position}")

        # TODO: Notify squad
        # TODO: Notify faction
        # TODO: Play death animation
        # TODO: Faction-specific death effects (Ashen Horde explosion)

        self.disable()

    def update_ai(self, dt: float) -> None:
        """Update AI behavior."""
        self.ai_tick_accumulator += dt

        if self.ai_tick_accumulator >= UNIT_TICK_RATE:
            self.ai_tick_accumulator = 0.0

            if self.ai_controller:
                # TODO: Run behavior tree
                pass

    def get_hp_percent(self) -> float:
        """Get current HP as percentage (0.0 to 1.0)."""
        return self.current_hp / self.max_hp if self.max_hp > 0 else 0.0
