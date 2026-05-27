"""
Archer - Ranged unit
"""

from ursina import Vec3, color
from game.units.unit import Unit
from game.constants import (
    ARCHER_HP,
    ARCHER_SPEED,
    ARCHER_DAMAGE,
    ARCHER_ATTACK_RANGE,
    ARCHER_ATTACK_COOLDOWN,
    UNIT_VISION_RANGE,
)


class Archer(Unit):
    """
    Archer - ranged unit.
    Lower HP, longer attack range, kites melee units.
    """

    def __init__(self, faction_id: str, position: Vec3):
        super().__init__(
            faction_id=faction_id,
            unit_type="archer",
            position=position,
            max_hp=ARCHER_HP,
            speed=ARCHER_SPEED,
            attack_damage=ARCHER_DAMAGE,
            attack_range=ARCHER_ATTACK_RANGE,
            attack_cooldown=ARCHER_ATTACK_COOLDOWN,
            vision_range=UNIT_VISION_RANGE,
            model="cube",
            unit_color=color.green,
            scale=Vec3(0.7, 1.5, 0.7),
        )

        # Archer-specific behavior
        self.prefers_ranged_combat: bool = True
        self.kite_distance: float = 5.0  # Stay this far from melee enemies
