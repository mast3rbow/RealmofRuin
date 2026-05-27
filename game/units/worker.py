"""
Worker Unit - Base class for resource-gathering units
"""

from typing import Optional
from ursina import Entity, Vec3, color, time
from loguru import logger
from game.constants import WORKER_HP, WORKER_SPEED, WORKER_RESPAWN_TIME


class Worker(Entity):
    """
    Base worker unit for resource gathering.
    Faction-specific workers override gathering behavior.
    """

    def __init__(
        self,
        faction_id: str,
        position: Vec3,
        resource_building: Entity,
        command_hall: Entity,
        worker_color=color.yellow,
    ):
        """
        Initialize worker.

        Args:
            faction_id: Owning faction
            position: Spawn position
            resource_building: Building this worker is assigned to
            command_hall: Command hall to deposit resources at
            worker_color: Visual color
        """
        self.faction_id = faction_id
        self.resource_building = resource_building
        self.command_hall = command_hall
        self.max_hp = WORKER_HP
        self.current_hp = WORKER_HP
        self.speed = WORKER_SPEED
        self.is_alive = True
        self.respawn_timer = 0.0

        # Work state
        self.state = "idle"  # idle | moving_to_resource | gathering | returning_to_building | moving_to_hall
        self.gathering_timer = 0.0
        self.carrying_resources = False
        self.target_position: Optional[Vec3] = None

        super().__init__(
            model="sphere",
            color=worker_color,
            scale=0.6,
            position=position,
            collider="sphere",
        )

        logger.debug(f"Worker spawned for {faction_id} at {position}")

    def take_damage(self, amount: int, source=None) -> None:
        """Worker takes damage and can be killed."""
        if not self.is_alive:
            return

        self.current_hp -= amount
        logger.debug(
            f"Worker took {amount} damage, HP: {self.current_hp}/{self.max_hp}"
        )

        if self.current_hp <= 0:
            self.on_death()

    def on_death(self) -> None:
        """Worker dies and begins respawn timer."""
        self.is_alive = False
        self.respawn_timer = WORKER_RESPAWN_TIME
        self.enabled = False
        self.visible = False
        logger.info(f"Worker killed, respawning in {WORKER_RESPAWN_TIME}s")

    def respawn(self) -> None:
        """Respawn worker at building."""
        self.is_alive = True
        self.current_hp = self.max_hp
        self.position = Vec3(
            self.resource_building.position.x, 0.3, self.resource_building.position.z
        )
        self.enabled = True
        self.visible = True
        self.state = "idle"
        self.carrying_resources = False
        logger.info("Worker respawned")

    def update(self, dt: float = 0.016) -> None:
        """Update worker per frame."""
        if not self.is_alive:
            # Handle respawn timer
            self.respawn_timer -= dt
            if self.respawn_timer <= 0:
                self.respawn()
            return

        # Worker behavior is implemented in faction-specific subclasses
        self._update_behavior(dt)

    def _update_behavior(self, dt: float) -> None:
        """Override in subclasses for faction-specific gathering behavior."""
        pass

    def move_to(self, target: Vec3, dt: float) -> bool:
        """
        Move towards target position.

        Returns:
            True if reached target, False if still moving
        """
        direction = target - self.position
        distance = direction.length()

        if distance < 0.5:  # Reached target
            return True

        # Move towards target
        direction = direction.normalized()
        self.position += direction * self.speed * dt
        return False
