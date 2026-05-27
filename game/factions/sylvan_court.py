"""
Sylvan Court - Elf Faction
Strengths: Fast units, excellent archers, vision range bonus
Weaknesses: Low HP units, fragile buildings
"""

from game.factions.faction import Faction
from loguru import logger


class SylvanCourt(Faction):
    """
    Elf faction - mobility and ranged specialists.

    Unique traits:
    - Units have +20% speed
    - Archer units have +30% range and damage
    - All units have +50% vision range
    - Buildings have -20% HP
    - Hero ultimate: "Moonlight Veil" - grants invisibility and speed burst
    """

    def __init__(self, faction_id: str, player_controlled: bool = False):
        super().__init__(
            faction_id=faction_id,
            faction_name="Sylvan Court",
            player_controlled=player_controlled,
        )

        # Faction-specific bonuses
        self.unit_speed_bonus: float = 1.2
        self.archer_range_bonus: float = 1.3
        self.archer_damage_bonus: float = 1.3
        self.vision_range_bonus: float = 1.5
        self.building_hp_penalty: float = 0.8

        logger.info("Sylvan Court faction initialized")

    def apply_building_penalty(self, base_hp: int) -> int:
        """Apply faction penalty to building HP."""
        return int(base_hp * self.building_hp_penalty)

    def apply_unit_bonuses(self, base_speed: float) -> float:
        """Apply faction speed bonus to units."""
        return base_speed * self.unit_speed_bonus
