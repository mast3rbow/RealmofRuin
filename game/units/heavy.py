"""
Heavy - Tank unit
"""

from ursina import Vec3, color
from game.units.unit import Unit
from game.constants import (
    HEAVY_HP,
    HEAVY_SPEED,
    HEAVY_DAMAGE,
    HEAVY_ATTACK_COOLDOWN,
    UNIT_ATTACK_RANGE,
    UNIT_VISION_RANGE,
)


class Heavy(Unit):
    """
    Heavy - tank unit.
    High HP, slow, high damage, soaks damage for squad.
    """

    def __init__(self, faction_id: str, position: Vec3):
        super().__init__(
            faction_id=faction_id,
            unit_type="heavy",
            position=position,
            max_hp=HEAVY_HP,
            speed=HEAVY_SPEED,
            attack_damage=HEAVY_DAMAGE,
            attack_range=UNIT_ATTACK_RANGE,
            attack_cooldown=HEAVY_ATTACK_COOLDOWN,
            vision_range=UNIT_VISION_RANGE,
            model="cube",
            unit_color=color.dark_gray,
            scale=Vec3(1.2, 2.0, 1.2),
        )

        # Heavy-specific traits
        self.armor_bonus: float = 1.3  # Takes 30% less damage
        self.knockback_resistance: bool = True

    def take_damage(self, amount: int, source=None) -> None:
        """Heavy units have armor bonus."""
        reduced_damage = int(amount / self.armor_bonus)
        super().take_damage(reduced_damage, source)
