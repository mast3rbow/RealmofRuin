"""
Resource Building - Generates resources over time
"""

from ursina import Vec3, color, time
from game.buildings.building import Building
from game.constants import (
    RESOURCE_BUILDING_HP,
    RESOURCE_BUILDING_COST,
    BUILD_TIME_BASE,
    RESOURCE_TICK_INTERVAL,
)
from game.game_state import get_game_state
from loguru import logger


class ResourceBuilding(Building):
    """
    Resource building - generates primary resources over time.
    """

    def __init__(self, faction_id: str, position: Vec3):
        super().__init__(
            faction_id=faction_id,
            building_name="resource_building",
            position=position,
            max_hp=RESOURCE_BUILDING_HP,
            cost=RESOURCE_BUILDING_COST,
            build_time=BUILD_TIME_BASE,
            produces_unit_type=None,
            model="cube",
            building_color=color.gold,
            scale=Vec3(3, 2, 3),
        )

        self.income_per_tick: int = 10  # Primary resources per tick
        self.last_tick_time: float = time.time()

    def update(self, dt: float = 0.016) -> None:
        """Update building and generate resources."""
        super().update(dt)

        if not self.is_constructed:
            return

        # Check if it's time for resource tick
        current_time = time.time()
        if current_time - self.last_tick_time >= RESOURCE_TICK_INTERVAL:
            self._generate_resources()
            self.last_tick_time = current_time

    def _generate_resources(self) -> None:
        """Generate resources for the faction."""
        game_state = get_game_state()
        game_state.add_resources(self.faction_id, primary=self.income_per_tick)
        logger.debug(
            f"ResourceBuilding generated {self.income_per_tick} primary for {self.faction_id}"
        )
