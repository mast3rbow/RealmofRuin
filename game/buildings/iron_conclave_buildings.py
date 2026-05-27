"""
Iron Conclave (Dwarf) Resource Buildings - Mine and Rune Carving
"""

from ursina import Entity, Vec3, color, time
from loguru import logger
from game.buildings.building import Building
from game.units.worker import Worker
from game.constants import (
    RESOURCE_BUILDING_HP,
    MINE_COST,
    BUILD_TIME_BASE,
    MINE_WORKERS_COUNT,
    MINE_GATHER_TIME,
    MINE_GOLD_PER_TRIP,
    RUNE_CARVING_COST,
    RUNE_CARVING_TECH_PER_TICK,
    RESOURCE_TICK_INTERVAL,
)
from game.game_state import get_game_state
from game.building_models import create_dwarf_mine_model, create_rune_carving_hall_model
from game.textures import get_texture
import random


class DwarfMiner(Worker):
    """Dwarf worker that mines gold."""

    def __init__(self, faction_id: str, mine_building: Entity, command_hall: Entity):
        # Find mine resource node (offset from building)
        angle = random.uniform(0, 360)
        import math

        offset_x = math.cos(math.radians(angle)) * 8
        offset_z = math.sin(math.radians(angle)) * 8
        self.mine_node_position = Vec3(
            mine_building.position.x + offset_x,
            0.3,
            mine_building.position.z + offset_z,
        )

        super().__init__(
            faction_id=faction_id,
            position=Vec3(mine_building.position.x, 0.3, mine_building.position.z),
            resource_building=mine_building,
            command_hall=command_hall,
            worker_color=color.orange,  # Dwarf orange/brown
        )

    def _update_behavior(self, dt: float) -> None:
        """Mining behavior: idle → mine node → gather → return to building → go to hall → deposit → back to building."""
        if self.state == "idle":
            # Start going to mine node
            self.state = "moving_to_resource"
            self.target_position = self.mine_node_position

        elif self.state == "moving_to_resource":
            if self.move_to(self.target_position, dt):
                # Reached mine node, start gathering
                self.state = "gathering"
                self.gathering_timer = MINE_GATHER_TIME

        elif self.state == "gathering":
            self.gathering_timer -= dt
            if self.gathering_timer <= 0:
                # Finished gathering, return to building first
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
                    # Just returned from resource node, now go to command hall
                    self.state = "moving_to_hall"
                    self.target_position = Vec3(
                        self.command_hall.position.x, 0.3, self.command_hall.position.z
                    )
                else:
                    # Just returned from command hall, start new cycle
                    self.state = "idle"

        elif self.state == "moving_to_hall":
            if self.move_to(self.target_position, dt):
                # Reached command hall, deposit resources
                if self.carrying_resources:
                    game_state = get_game_state()
                    game_state.add_resources(
                        self.faction_id, primary=MINE_GOLD_PER_TRIP
                    )
                    logger.debug(
                        f"Dwarf miner deposited {MINE_GOLD_PER_TRIP} gold at command hall"
                    )
                    self.carrying_resources = False

                # Return to resource building
                self.state = "returning_to_building"
                self.target_position = Vec3(
                    self.resource_building.position.x,
                    0.3,
                    self.resource_building.position.z,
                )


class DwarfMine(Building):
    """
    Dwarf Mine - spawns miners that gather gold.
    """

    def __init__(self, faction_id: str, position: Vec3, command_hall: Entity = None):
        super().__init__(
            faction_id=faction_id,
            building_name="dwarf_mine",
            position=position,
            max_hp=RESOURCE_BUILDING_HP,
            cost=MINE_COST,
            build_time=BUILD_TIME_BASE,
            produces_unit_type=None,
            model="cube",
            building_texture=get_texture("dwarf_mine"),  # Dark stone with orange lanterns
            scale=Vec3(5, 4, 5),
        )

        self.workers = []
        self.command_hall = command_hall

    def on_construction_complete(self) -> None:
        """Spawn miners when construction completes."""
        super().on_construction_complete()

        # Spawn dwarf miners
        for i in range(MINE_WORKERS_COUNT):
            miner = DwarfMiner(self.faction_id, self, self.command_hall)
            self.workers.append(miner)

        logger.info(f"Dwarf mine spawned {MINE_WORKERS_COUNT} miners")

    def update(self, dt: float = 0.016) -> None:
        """Update building and workers."""
        super().update(dt)

        # Workers update themselves
        for worker in self.workers:
            worker.update(dt)


class RuneCarvingHall(Building):
    """
    Rune Carving Hall - passive tech building for dwarves.
    """

    def __init__(self, faction_id: str, position: Vec3):
        super().__init__(
            faction_id=faction_id,
            building_name="rune_carving_hall",
            position=position,
            max_hp=RESOURCE_BUILDING_HP,
            cost=RUNE_CARVING_COST,
            build_time=BUILD_TIME_BASE * 2,
            produces_unit_type=None,
            model="cube",
            building_texture=get_texture("rune_hall"),  # Gray stone with cyan runes
            scale=Vec3(4, 5, 4),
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
            self.tech_points += RUNE_CARVING_TECH_PER_TICK
            self.last_tick_time = current_time
            logger.debug(f"Rune Carving Hall tech: {self.tech_points:.2f}")
