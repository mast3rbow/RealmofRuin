"""
Ashen Horde - Undead Faction
Strengths: Cheap units, death explosions, life drain
Weaknesses: Weak individual units, requires mass
"""

from game.factions.faction import Faction
from loguru import logger


class AshenHorde(Faction):
    """
    Undead faction - swarm tactics and attrition.

    Unique traits:
    - Units cost -30% resources
    - Units explode on death, dealing AoE damage
    - Hero has life drain attacks
    - Units have -15% HP
    - Hero ultimate: "Reanimation" - resurrect fallen units in area
    """

    def __init__(self, faction_id: str, player_controlled: bool = False):
        super().__init__(
            faction_id=faction_id,
            faction_name="Ashen Horde",
            player_controlled=player_controlled,
        )

        # Faction-specific bonuses
        self.unit_cost_reduction: float = 0.7
        self.unit_hp_penalty: float = 0.85
        self.death_explosion_damage: int = 20
        self.death_explosion_radius: float = 3.0

        logger.info("Ashen Horde faction initialized")

    def apply_unit_cost(self, base_cost: Dict[str, int]) -> Dict[str, int]:
        """Apply faction cost reduction to units."""
        return {
            "primary": int(base_cost["primary"] * self.unit_cost_reduction),
            "secondary": int(base_cost["secondary"] * self.unit_cost_reduction),
        }

    def apply_unit_hp_penalty(self, base_hp: int) -> int:
        """Apply faction HP penalty to units."""
        return int(base_hp * self.unit_hp_penalty)
