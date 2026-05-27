"""
Squad - Group of 4-8 units with shared objective
"""

from typing import List
from ursina import Vec3
from loguru import logger
from game.constants import SQUAD_SIZE_MIN, SQUAD_SIZE_MAX


class Squad:
    """
    Squad - tactical unit group.
    Manages formation, shared objectives, and coordinated actions.
    """

    def __init__(self, squad_id: str, faction_id: str):
        """
        Initialize squad.

        Args:
            squad_id: Unique squad identifier
            faction_id: Owning faction
        """
        self.squad_id = squad_id
        self.faction_id = faction_id
        self.units: List = []  # List[Unit]
        self.formation_type: str = "line"  # 'line' | 'wedge' | 'circle'

        # Objectives
        self.objective: str = "idle"  # 'attack' | 'defend' | 'patrol' | 'idle'
        self.target_position: Vec3 = Vec3(0, 0, 0)

        # Leader (first unit in squad)
        self.leader = None

        logger.info(f"Squad {squad_id} created for {faction_id}")

    def add_unit(self, unit) -> bool:
        """
        Add a unit to this squad.

        Args:
            unit: Unit entity

        Returns:
            True if added successfully
        """
        if len(self.units) >= SQUAD_SIZE_MAX:
            logger.warning(f"Squad {self.squad_id} is full")
            return False

        self.units.append(unit)
        unit.squad_ref = self

        if not self.leader:
            self.leader = unit

        logger.debug(
            f"Unit {unit.unit_type} added to squad {self.squad_id} ({len(self.units)}/{SQUAD_SIZE_MAX})"
        )

        return True

    def remove_unit(self, unit) -> None:
        """Remove a unit from this squad."""
        if unit in self.units:
            self.units.remove(unit)
            unit.squad_ref = None

            # Reassign leader if removed
            if self.leader == unit:
                self.leader = self.units[0] if len(self.units) > 0 else None

            logger.debug(
                f"Unit removed from squad {self.squad_id} ({len(self.units)} remaining)"
            )

    def is_full(self) -> bool:
        """Check if squad is at max capacity."""
        return len(self.units) >= SQUAD_SIZE_MAX

    def is_below_minimum(self) -> bool:
        """Check if squad should be disbanded."""
        return len(self.units) < SQUAD_SIZE_MIN

    def set_objective(self, objective: str, target_position: Vec3) -> None:
        """
        Set squad objective.

        Args:
            objective: 'attack' | 'defend' | 'patrol' | 'idle'
            target_position: Target world position
        """
        self.objective = objective
        self.target_position = target_position
        logger.info(
            f"Squad {self.squad_id} objective: {objective} at {target_position}"
        )

    def update(self, dt: float) -> None:
        """Update squad per frame."""
        if not self.units or not self.leader:
            return

        # Update formation positions
        self._update_formation()

    def _update_formation(self) -> None:
        """Calculate and assign formation positions to units."""
        if len(self.units) <= 1:
            return

        # TODO: Calculate formation positions based on formation_type
        # TODO: Assign waypoints to units
        pass

    def get_center_position(self) -> Vec3:
        """Get the average position of all units in squad."""
        if not self.units:
            return Vec3(0, 0, 0)

        total = Vec3(0, 0, 0)
        for unit in self.units:
            total += unit.position

        return total / len(self.units)
