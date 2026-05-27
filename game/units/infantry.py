"""
Infantry - Basic melee unit
"""

from ursina import Vec3, color
from game.units.unit import Unit
from game.constants import (
    INFANTRY_HP,
    INFANTRY_SPEED,
    INFANTRY_DAMAGE,
    INFANTRY_ATTACK_COOLDOWN,
    UNIT_ATTACK_RANGE,
    UNIT_VISION_RANGE,
)


class Infantry(Unit):
    """
    Infantry - basic melee unit.
    Cheap, versatile, medium stats.
    """

    def __init__(self, faction_id: str, position: Vec3):
        super().__init__(
            faction_id=faction_id,
            unit_type="infantry",
            position=position,
            max_hp=INFANTRY_HP,
            speed=INFANTRY_SPEED,
            attack_damage=INFANTRY_DAMAGE,
            attack_range=UNIT_ATTACK_RANGE,
            attack_cooldown=INFANTRY_ATTACK_COOLDOWN,
            vision_range=UNIT_VISION_RANGE,
            model="cube",
            unit_color=color.lime,
            scale=Vec3(0.8, 1.6, 0.8),
        )
