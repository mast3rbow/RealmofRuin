"""
Fitout - Hero loadout configuration
"""

from typing import List
from pydantic import BaseModel
from loguru import logger


class Fitout(BaseModel):
    """
    Hero fitout configuration.
    Defines abilities, passive bonuses, and aura effects.
    """

    fitout_name: str
    abilities: List[str]  # Ability class names: ['Dash', 'AoEBlast', 'Ultimate']

    # Passive bonuses
    damage_bonus: float = 1.0  # Multiplier
    speed_bonus: float = 1.0  # Multiplier
    hp_bonus: float = 1.0  # Multiplier
    cooldown_reduction: float = 1.0  # Multiplier (0.8 = 20% faster cooldowns)

    # Aura effect (applied to nearby allied units)
    aura_bonus_type: str = "damage"  # 'damage' | 'speed' | 'armor'
    aura_bonus_amount: float = 1.1  # 10% bonus

    class Config:
        frozen = True  # Immutable once created

    def __str__(self) -> str:
        return f"Fitout({self.fitout_name}, abilities={self.abilities})"


# Predefined fitouts
FITOUT_ASSAULT = Fitout(
    fitout_name="Assault",
    abilities=["Dash", "AoEBlast", "UltimateAssault"],
    damage_bonus=1.2,
    speed_bonus=1.1,
    aura_bonus_type="damage",
    aura_bonus_amount=1.15,
)

FITOUT_TANK = Fitout(
    fitout_name="Tank",
    abilities=["Shield", "Taunt", "UltimateFortify"],
    hp_bonus=1.5,
    damage_bonus=0.9,
    aura_bonus_type="armor",
    aura_bonus_amount=1.2,
)

FITOUT_SUPPORT = Fitout(
    fitout_name="Support",
    abilities=["Heal", "Buff", "UltimateInspire"],
    cooldown_reduction=0.7,
    speed_bonus=1.15,
    aura_bonus_type="speed",
    aura_bonus_amount=1.2,
)
