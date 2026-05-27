"""
Defence Tower - Auto-attacks nearby enemies
"""

from ursina import Vec3, color, time
from game.buildings.building import Building
from game.constants import (
    DEFENCE_TOWER_HP,
    DEFENCE_TOWER_COST,
    BUILD_TIME_BASE,
    DEFENCE_TOWER_RANGE,
    DEFENCE_TOWER_DAMAGE,
)
from game.textures import get_texture
from loguru import logger


class DefenceTower(Building):
    """
    Defence Tower - automatically attacks nearby enemy units.
    """

    def __init__(self, faction_id: str, position: Vec3):
        super().__init__(
            faction_id=faction_id,
            building_name="defence_tower",
            position=position,
            max_hp=DEFENCE_TOWER_HP,
            cost=DEFENCE_TOWER_COST,
            build_time=BUILD_TIME_BASE,
            produces_unit_type=None,
            model="cube",
            building_texture=get_texture("tower"),  # Metal watchtower with panels
            scale=Vec3(3, 6, 3),
        )

        self.attack_range: float = DEFENCE_TOWER_RANGE
        self.attack_damage: int = DEFENCE_TOWER_DAMAGE
        self.attack_cooldown: float = 1.5
        self.last_attack_time: float = 0.0

    def update(self, dt: float = 0.016) -> None:
        """Update building and attack enemies."""
        super().update(dt)

        if not self.is_constructed:
            return

        # Check for enemies in range
        current_time = time.time()
        if current_time - self.last_attack_time >= self.attack_cooldown:
            target = self._find_nearest_enemy()
            if target:
                self._attack(target)
                self.last_attack_time = current_time

    def _find_nearest_enemy(self):
        """Find the nearest enemy unit or hero in range."""
        # TODO: Implement enemy detection
        # Query all units in scene, filter by faction, check distance
        return None

    def _attack(self, target) -> None:
        """Attack a target."""
        if hasattr(target, "take_damage"):
            target.take_damage(self.attack_damage, source=self)
            logger.debug(
                f"DefenceTower attacked {target} for {self.attack_damage} damage"
            )

            # TODO: Play attack animation/projectile
