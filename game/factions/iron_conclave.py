"""
Iron Conclave - Dwarf Faction
Strengths: Heavy armor, strong buildings, superior defense towers
Weaknesses: Slower units, expensive tech
"""

from game.factions.faction import Faction
from loguru import logger


class IronConclave(Faction):
    """
    Dwarf faction - defensive specialists.

    Unique traits:
    - Buildings have +25% HP
    - Defence towers have +50% range
    - Units have +20% armor but -10% speed
    - Hero ultimate: "Forge Blessing" - temporarily boosts all allied unit armor
    """

    def __init__(self, faction_id: str, player_controlled: bool = False):
        super().__init__(
            faction_id=faction_id,
            faction_name="Iron Conclave",
            player_controlled=player_controlled,
        )

        # Faction-specific bonuses
        self.building_hp_bonus: float = 1.25
        self.tower_range_bonus: float = 1.5
        self.unit_armor_bonus: float = 1.2
        self.unit_speed_penalty: float = 0.9

        logger.info("Iron Conclave faction initialized")

    def apply_building_bonus(self, base_hp: int) -> int:
        """Apply faction bonus to building HP."""
        return int(base_hp * self.building_hp_bonus)

    def apply_unit_bonuses(self, base_speed: float) -> float:
        """Apply faction speed penalty to units."""
        return base_speed * self.unit_speed_penalty
