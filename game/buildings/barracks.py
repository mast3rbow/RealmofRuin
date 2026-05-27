"""
Barracks - Military building that produces infantry units
"""

from ursina import Vec3, color
from game.buildings.building import Building
from game.constants import BARRACKS_HP, BARRACKS_COST, BUILD_TIME_BASE
from game.textures import get_texture


class Barracks(Building):
    """
    Barracks - trains infantry, archer, and heavy units.
    """

    def __init__(self, faction_id: str, position: Vec3):
        super().__init__(
            faction_id=faction_id,
            building_name="barracks",
            position=position,
            max_hp=BARRACKS_HP,
            cost=BARRACKS_COST,
            build_time=BUILD_TIME_BASE,
            produces_unit_type="infantry",  # Can be changed to archer/heavy
            model="cube",
            building_texture=get_texture("barracks"),  # Military stone with red
            scale=Vec3(5, 4, 5),
        )

        self.training_queue: list = []
        self.current_training_progress: float = 0.0

    def train_unit(self, unit_type: str) -> bool:
        """
        Add a unit to the training queue.

        Args:
            unit_type: 'infantry' | 'archer' | 'heavy'

        Returns:
            True if added to queue
        """
        if not self.is_constructed:
            return False

        self.training_queue.append(unit_type)
        return True

    def update_training(self, dt: float) -> None:
        """Update unit training progress."""
        if not self.is_constructed or len(self.training_queue) == 0:
            return

        # TODO: Implement training timer and unit spawning
        pass
