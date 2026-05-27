"""
Ember Dominion - Demon Faction
Strengths: Fire damage, AoE abilities, fear effects
Weaknesses: Expensive units, long cooldowns
"""

from game.factions.faction import Faction
from loguru import logger


class EmberDominion(Faction):
    """
    Demon faction - fire and fear specialists.

    Unique traits:
    - All attacks deal fire DoT (damage over time)
    - Units cause fear in nearby enemies (reduced combat effectiveness)
    - Buildings have fire aura that damages nearby enemies
    - Units cost +20% resources
    - Hero ultimate: "Hellfire" - massive AoE fire storm
    """

    def __init__(self, faction_id: str, player_controlled: bool = False):
        super().__init__(
            faction_id=faction_id,
            faction_name="Ember Dominion",
            player_controlled=player_controlled,
        )

        # Faction-specific bonuses
        self.fire_dot_damage: int = 5  # Per second
        self.fire_dot_duration: float = 3.0  # Seconds
        self.fear_radius: float = 5.0
        self.fear_debuff: float = 0.8  # Enemy damage reduced to 80%
        self.unit_cost_penalty: float = 1.2
        self.building_fire_aura_radius: float = 8.0
        self.building_fire_aura_damage: int = 3  # Per second

        logger.info("Ember Dominion faction initialized")

    def apply_unit_cost(self, base_cost: Dict[str, int]) -> Dict[str, int]:
        """Apply faction cost penalty to units."""
        return {
            "primary": int(base_cost["primary"] * self.unit_cost_penalty),
            "secondary": int(base_cost["secondary"] * self.unit_cost_penalty),
        }
