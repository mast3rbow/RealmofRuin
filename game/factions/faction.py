"""
Base Faction Class
"""

from typing import List, Dict
from loguru import logger


class Faction:
    """
    Base faction class.
    Each faction has unique units, buildings, and hero abilities.
    """

    def __init__(
        self, faction_id: str, faction_name: str, player_controlled: bool = False
    ):
        """
        Initialize faction.

        Args:
            faction_id: Unique identifier
            faction_name: Display name
            player_controlled: True if this is the local player's faction
        """
        self.faction_id = faction_id
        self.faction_name = faction_name
        self.player_controlled = player_controlled

        # Buildings and units owned by this faction
        self.buildings: List = []  # List[Building]
        self.units: List = []  # List[Unit]
        self.hero = None  # Hero instance

        # Technology/upgrades unlocked
        self.tech_level: int = 1
        self.unlocked_units: List[str] = ["infantry"]  # Start with basic infantry
        self.unlocked_buildings: List[str] = [
            "command_hall",
            "barracks",
            "resource_building",
        ]

        logger.info(f"Faction created: {faction_name} ({faction_id})")

    def add_building(self, building) -> None:
        """Register a building to this faction."""
        self.buildings.append(building)
        logger.debug(f"{self.faction_name} built {building.building_name}")

    def remove_building(self, building) -> None:
        """Remove a building from this faction."""
        if building in self.buildings:
            self.buildings.remove(building)
            logger.debug(f"{self.faction_name} lost {building.building_name}")

    def add_unit(self, unit) -> None:
        """Register a unit to this faction."""
        self.units.append(unit)

    def remove_unit(self, unit) -> None:
        """Remove a unit from this faction."""
        if unit in self.units:
            self.units.remove(unit)

    def can_build(self, building_type: str) -> bool:
        """Check if this faction can build a specific building type."""
        return building_type in self.unlocked_buildings

    def can_train(self, unit_type: str) -> bool:
        """Check if this faction can train a specific unit type."""
        return unit_type in self.unlocked_units

    def get_command_hall_position(self):
        """Get the position of this faction's Command Hall."""
        for building in self.buildings:
            if building.building_name == "command_hall":
                return building.position
        return None

    def update(self, dt: float) -> None:
        """Update faction per frame - override in subclasses for faction-specific logic."""
        pass
