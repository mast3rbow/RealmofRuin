"""
Dash - Utility mobility ability
"""

from ursina import Vec3
from game.hero.ability import Ability
from game.constants import ABILITY_Q_COOLDOWN
from loguru import logger


class Dash(Ability):
    """
    Dash/Blink ability - quick forward movement.
    """

    def __init__(self):
        super().__init__(
            ability_name="Dash",
            cooldown=ABILITY_Q_COOLDOWN,
            description="Quickly dash forward",
        )

        self.dash_distance: float = 10.0

    def execute(self, caster, target=None, position=None) -> bool:
        """Execute dash."""
        # Move hero forward based on camera direction
        # For now, just move in current facing direction

        # TODO: Get camera forward vector
        forward = Vec3(0, 0, 1)  # Placeholder

        dash_target = caster.position + (forward * self.dash_distance)

        # TODO: Check NavMesh walkability
        # TODO: Animate dash

        caster.position = dash_target
        logger.info(f"{caster.hero_name} dashed to {dash_target}")

        return True
