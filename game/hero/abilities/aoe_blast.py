"""
AoE Blast - Area of effect combat ability
"""

from ursina import Vec3
from game.hero.ability import Ability
from game.constants import ABILITY_E_COOLDOWN
from loguru import logger


class AoEBlast(Ability):
    """
    AoE Blast - deals damage in an area around the hero.
    """

    def __init__(self):
        super().__init__(
            ability_name="AoE Blast",
            cooldown=ABILITY_E_COOLDOWN,
            description="Damage all enemies in radius",
        )

        self.blast_radius: float = 8.0
        self.blast_damage: int = 100

    def execute(self, caster, target=None, position=None) -> bool:
        """Execute AoE blast."""
        # TODO: Find all enemy units/buildings within radius
        # TODO: Deal damage to each
        # TODO: Play explosion effect

        logger.info(f"{caster.hero_name} used AoE Blast (radius={self.blast_radius})")

        return True
