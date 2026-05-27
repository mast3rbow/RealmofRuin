"""
Unit Manager - Spawning and despawning units
"""

from typing import List, Dict
from ursina import Vec3
from loguru import logger


class UnitManager:
    """
    Manages unit spawning, despawning, and registry for a faction.
    """

    def __init__(self, faction_id: str):
        """
        Initialize unit manager for a faction.

        Args:
            faction_id: Faction this manager serves
        """
        self.faction_id = faction_id
        self.units: List = []  # List[Unit]
        self.unit_counts: Dict[str, int] = {"infantry": 0, "archer": 0, "heavy": 0}

        logger.info(f"UnitManager initialized for {faction_id}")

    def spawn_unit(self, unit_type: str, position: Vec3, faction):
        """
        Spawn a new unit.

        Args:
            unit_type: 'infantry' | 'archer' | 'heavy'
            position: Spawn position
            faction: Faction object

        Returns:
            Unit instance or None if failed
        """
        from game.units.infantry import Infantry
        from game.units.archer import Archer
        from game.units.heavy import Heavy

        unit_classes = {"infantry": Infantry, "archer": Archer, "heavy": Heavy}

        unit_class = unit_classes.get(unit_type)
        if not unit_class:
            logger.error(f"Unknown unit type: {unit_type}")
            return None

        # Create unit
        unit = unit_class(faction_id=self.faction_id, position=position)

        self.units.append(unit)
        self.unit_counts[unit_type] += 1
        faction.add_unit(unit)

        logger.info(f"Spawned {unit_type} at {position} for {self.faction_id}")

        return unit

    def despawn_unit(self, unit, faction) -> None:
        """Remove a unit from the game."""
        if unit in self.units:
            self.units.remove(unit)
            if unit.unit_type in self.unit_counts:
                self.unit_counts[unit.unit_type] -= 1
            faction.remove_unit(unit)
            logger.debug(f"Despawned {unit.unit_type} for {self.faction_id}")

    def get_unit_count(self, unit_type: str = None) -> int:
        """Get unit count for a specific type or total."""
        if unit_type:
            return self.unit_counts.get(unit_type, 0)
        return len(self.units)
