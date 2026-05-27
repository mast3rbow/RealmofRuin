"""
Ability - Base ability class
"""

from typing import Optional
from loguru import logger
import time


class Ability:
    """
    Base class for hero abilities.
    Each ability has a cooldown, cost, and effect.
    """

    def __init__(
        self,
        ability_name: str,
        cooldown: float,
        energy_cost: int = 0,
        description: str = "",
    ):
        """
        Initialize ability.

        Args:
            ability_name: Display name
            cooldown: Cooldown time in seconds
            energy_cost: Energy/mana cost (future feature)
            description: Ability description
        """
        self.ability_name = ability_name
        self.cooldown = cooldown
        self.energy_cost = energy_cost
        self.description = description

        # State
        self.last_use_time: float = 0.0
        self.is_on_cooldown: bool = False

    def can_use(self, caster) -> bool:
        """Check if ability can be used."""
        current_time = time.time()
        time_since_use = current_time - self.last_use_time

        return time_since_use >= self.cooldown

    def use(self, caster, target=None, position=None) -> bool:
        """
        Use the ability.

        Args:
            caster: Hero using the ability
            target: Target entity (optional)
            position: Target position (optional)

        Returns:
            True if ability was used successfully
        """
        if not self.can_use(caster):
            logger.debug(f"{self.ability_name} on cooldown")
            return False

        # Execute ability effect
        success = self.execute(caster, target, position)

        if success:
            self.last_use_time = time.time()
            logger.info(f"{caster.hero_name} used {self.ability_name}")

        return success

    def execute(self, caster, target=None, position=None) -> bool:
        """
        Execute ability effect - override in subclasses.

        Returns:
            True if execution succeeded
        """
        raise NotImplementedError("Subclasses must implement execute()")

    def get_cooldown_remaining(self) -> float:
        """Get remaining cooldown time in seconds."""
        current_time = time.time()
        elapsed = current_time - self.last_use_time
        remaining = max(0, self.cooldown - elapsed)
        return remaining

    def get_cooldown_percent(self) -> float:
        """Get cooldown progress (0.0 = ready, 1.0 = just used)."""
        remaining = self.get_cooldown_remaining()
        return remaining / self.cooldown if self.cooldown > 0 else 0.0
