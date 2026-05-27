"""
Ultimate - Base class for ultimate abilities
"""

from game.hero.ability import Ability
from game.constants import ABILITY_R_COOLDOWN


class Ultimate(Ability):
    """
    Base class for ultimate abilities.
    Ultimates have long cooldowns and powerful effects.
    """

    def __init__(self, ability_name: str, description: str):
        super().__init__(
            ability_name=ability_name,
            cooldown=ABILITY_R_COOLDOWN,
            description=description,
        )

    def execute(self, caster, target=None, position=None) -> bool:
        """Override in subclasses."""
        raise NotImplementedError("Subclasses must implement execute()")


# Example ultimate subclass
class UltimateAssault(Ultimate):
    """Assault ultimate - temporary massive damage boost."""

    def __init__(self):
        super().__init__(
            ability_name="Berserker Rage", description="Gain 2x damage for 10 seconds"
        )

        self.duration: float = 10.0
        self.damage_multiplier: float = 2.0

    def execute(self, caster, target=None, position=None) -> bool:
        """Activate berserker rage."""
        # TODO: Apply temporary damage buff
        # TODO: Start duration timer
        # TODO: Visual effect
        return True
