"""
Sylvan Court (Elf) Resource Buildings - Farms and Weaving Hut
"""

from ursina import Entity, Vec3, color, time
from loguru import logger
from game.buildings.building import Building
from game.units.worker import Worker
from game.constants import (
    RESOURCE_BUILDING_HP,
    FARM_COST,
    BUILD_TIME_BASE,
    FARM_WORKERS_COUNT,
    FARM_GATHER_TIME,
    FARM_FOOD_PER_TRIP,
    WEAVING_HUT_COST,
    WEAVING_TECH_PER_TICK,
    RESOURCE_TICK_INTERVAL,
)
from game.game_state import get_game_state
from game.building_models import create_elf_farm_model, create_weaving_hut_model
from game.textures import get_texture
import random
import math


class ElfFarmer(Worker):
    """Elf worker that farms food and flax."""

    def __init__(self, faction_id: str, farm_building: Entity, command_hall: Entity):
        # Find farm plot position (offset from building)
        angle = random.uniform(0, 360)
        offset_x = math.cos(math.radians(angle)) * 6
        offset_z = math.sin(math.radians(angle)) * 6
        self.farm_plot_position = Vec3(
            farm_building.position.x + offset_x,
            0.3,
            farm_building.position.z + offset_z,
        )

        super().__init__(
            faction_id=faction_id,
            position=Vec3(farm_building.position.x, 0.3, farm_building.position.z),
            resource_building=farm_building,
            command_hall=command_hall,
            worker_color=color.lime,  # Elf green
        )

    def _update_behavior(self, dt: float) -> None:
        """Farming behavior: idle → farm plot → gather → return to building → go to hall → deposit → back to building."""
        if self.state == "idle":
            self.state = "moving_to_resource"
            self.target_position = self.farm_plot_position

        elif self.state == "moving_to_resource":
            if self.move_to(self.target_position, dt):
                self.state = "gathering"
                self.gathering_timer = FARM_GATHER_TIME

        elif self.state == "gathering":
            self.gathering_timer -= dt
            if self.gathering_timer <= 0:
                self.carrying_resources = True
                self.state = "returning_to_building"
                self.target_position = Vec3(
                    self.resource_building.position.x,
                    0.3,
                    self.resource_building.position.z,
                )

        elif self.state == "returning_to_building":
            if self.move_to(self.target_position, dt):
                if self.carrying_resources:
                    # Just returned from farm, now go to command hall
                    self.state = "moving_to_hall"
                    self.target_position = Vec3(
                        self.command_hall.position.x, 0.3, self.command_hall.position.z
                    )
                else:
                    # Just returned from command hall, start new cycle
                    self.state = "idle"

        elif self.state == "moving_to_hall":
            if self.move_to(self.target_position, dt):
                if self.carrying_resources:
                    game_state = get_game_state()
                    game_state.add_resources(
                        self.faction_id, primary=FARM_FOOD_PER_TRIP
                    )
                    logger.debug(
                        f"Elf farmer deposited {FARM_FOOD_PER_TRIP} food at command hall"
                    )
                    self.carrying_resources = False

                # Return to farm building
                self.state = "returning_to_building"
                self.target_position = Vec3(
                    self.resource_building.position.x,
                    0.3,
                    self.resource_building.position.z,
                )


class ElfFarm(Building):
    """
    Elf Farm - spawns farmers that gather food and flax.
    """

    def __init__(self, faction_id: str, position: Vec3, command_hall: Entity = None):
        super().__init__(
            faction_id=faction_id,
            building_name="elf_farm",
            position=position,
            max_hp=RESOURCE_BUILDING_HP,
            cost=FARM_COST,
            build_time=BUILD_TIME_BASE,
            produces_unit_type=None,
            model="cube",
            building_texture=get_texture("elf_farm"),  # Wood barn with green crops
            scale=Vec3(6, 3, 6),
        )

        self.workers = []
        self.command_hall = command_hall

    def on_construction_complete(self) -> None:
        """Spawn farmers when construction completes."""
        super().on_construction_complete()

        for i in range(FARM_WORKERS_COUNT):
            farmer = ElfFarmer(self.faction_id, self, self.command_hall)
            self.workers.append(farmer)

        logger.info(f"Elf farm spawned {FARM_WORKERS_COUNT} farmers")

    def update(self, dt: float = 0.016) -> None:
        """Update building and workers."""
        super().update(dt)

        for worker in self.workers:
            worker.update(dt)


class WeavingHut(Building):
    """
    Weaving Hut - passive tech building for elves.
    """

    def __init__(self, faction_id: str, position: Vec3):
        super().__init__(
            faction_id=faction_id,
            building_name="weaving_hut",
            position=position,
            max_hp=RESOURCE_BUILDING_HP,
            cost=WEAVING_HUT_COST,
            build_time=BUILD_TIME_BASE * 2,
            produces_unit_type=None,
            model="cube",
            building_texture=get_texture("weaving_hut"),  # Wood with purple cloth
            scale=Vec3(4, 4, 4),
        )

        self.last_tick_time = time.time()
        self.tech_points = 0.0

    def update(self, dt: float = 0.016) -> None:
        """Generate tech points over time."""
        super().update(dt)

        if not self.is_constructed:
            return

        current_time = time.time()
        if current_time - self.last_tick_time >= RESOURCE_TICK_INTERVAL:
            self.tech_points += WEAVING_TECH_PER_TICK
            self.last_tick_time = current_time
            logger.debug(f"Weaving Hut tech: {self.tech_points:.2f}")
