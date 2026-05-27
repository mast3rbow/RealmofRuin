"""
Squad Behaviours - Coordinated tactics
"""

from ursina import Vec3
from loguru import logger


class SquadBehaviour:
    """Base class for squad behaviors."""

    def __init__(self, squad):
        self.squad = squad

    def execute(self) -> None:
        """Execute behavior - override in subclasses."""
        raise NotImplementedError()


class HoldChokepoint(SquadBehaviour):
    """Position squad to defend a chokepoint."""

    def __init__(self, squad, chokepoint_position: Vec3):
        super().__init__(squad)
        self.chokepoint_position = chokepoint_position

    def execute(self) -> None:
        """Position units to hold chokepoint."""
        # TODO: Spread units across chokepoint width
        # TODO: Heavy units in front, archers behind
        logger.debug(
            f"Squad {self.squad.squad_id} holding chokepoint at {self.chokepoint_position}"
        )


class Flank(SquadBehaviour):
    """Flank around enemy position."""

    def __init__(self, squad, enemy_position: Vec3):
        super().__init__(squad)
        self.enemy_position = enemy_position

    def execute(self) -> None:
        """Move squad to flank enemy."""
        # TODO: Calculate flank path (around, not through)
        # TODO: Move squad to flank position
        logger.debug(f"Squad {self.squad.squad_id} flanking {self.enemy_position}")


class FocusFire(SquadBehaviour):
    """All units attack same target."""

    def __init__(self, squad, target):
        super().__init__(squad)
        self.target = target

    def execute(self) -> None:
        """Order all units to attack target."""
        for unit in self.squad.units:
            if hasattr(unit, "current_target"):
                unit.current_target = self.target

        logger.debug(f"Squad {self.squad.squad_id} focus firing on {self.target}")


class RetreatToBase(SquadBehaviour):
    """Retreat squad to base."""

    def __init__(self, squad):
        super().__init__(squad)

    def execute(self) -> None:
        """Order squad to retreat to Command Hall."""
        # TODO: Get Command Hall position
        # TODO: Move squad there
        logger.debug(f"Squad {self.squad.squad_id} retreating to base")
