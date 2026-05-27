"""
Ember Dominion (Demon) Resource Buildings - Hellgates and Demonic Amplifiers
"""

from ursina import Vec3, color, time
from loguru import logger
from game.buildings.building import Building
from game.constants import (
    RESOURCE_BUILDING_HP,
    HELLGATE_COST,
    BUILD_TIME_BASE,
    HELLGATE_RESOURCE_PER_TICK,
    DEMONIC_AMPLIFIER_COST,
    DEMONIC_AMPLIFIER_TECH_PER_TICK,
    RESOURCE_TICK_INTERVAL,
)
from game.game_state import get_game_state
from game.building_models import create_hellgate_model, create_demonic_amplifier_model
from game.textures import get_texture


class Hellgate(Building):
    """
    Hellgate - passive resource generation (no workers).
    Demons don't use workers, hellgates just generate resources.
    """

    def __init__(self, faction_id: str, position: Vec3):
        super().__init__(
            faction_id=faction_id,
            building_name="hellgate",
            position=position,
            max_hp=RESOURCE_BUILDING_HP,
            cost=HELLGATE_COST,
            build_time=BUILD_TIME_BASE,
            produces_unit_type=None,
            model="cube",
            building_texture=get_texture("hellgate"),  # Fiery portal flames
            scale=Vec3(5, 6, 5),
        )

        self.last_tick_time = time.time()

    def update(self, dt: float = 0.016) -> None:
        """Generate resources passively over time."""
        super().update(dt)

        if not self.is_constructed:
            return

        current_time = time.time()
        if current_time - self.last_tick_time >= RESOURCE_TICK_INTERVAL:
            game_state = get_game_state()
            game_state.add_resources(
                self.faction_id, primary=HELLGATE_RESOURCE_PER_TICK
            )
            self.last_tick_time = current_time
            logger.debug(f"Hellgate generated {HELLGATE_RESOURCE_PER_TICK} resources")


class DemonicAmplifier(Building):
    """
    Demonic Amplifier - passive tech generation (no workers).
    """

    def __init__(self, faction_id: str, position: Vec3):
        super().__init__(
            faction_id=faction_id,
            building_name="demonic_amplifier",
            position=position,
            max_hp=RESOURCE_BUILDING_HP,
            cost=DEMONIC_AMPLIFIER_COST,
            build_time=BUILD_TIME_BASE * 2,
            produces_unit_type=None,
            model="cube",
            building_texture=get_texture("demonic_amplifier"),  # Red crystal with energy veins
            scale=Vec3(4, 7, 4),
        )

        self.last_tick_time = time.time()
        self.tech_points = 0.0

    def update(self, dt: float = 0.016) -> None:
        """Generate tech points passively over time."""
        super().update(dt)

        if not self.is_constructed:
            return

        current_time = time.time()
        if current_time - self.last_tick_time >= RESOURCE_TICK_INTERVAL:
            self.tech_points += DEMONIC_AMPLIFIER_TECH_PER_TICK
            self.last_tick_time = current_time
            logger.debug(f"Demonic Amplifier tech: {self.tech_points:.2f}")
