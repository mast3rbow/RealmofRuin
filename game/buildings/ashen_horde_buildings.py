"""
Ashen Horde (Undead) Resource Buildings - Demonic Rune Altar and Skeleton Master
"""

from ursina import Entity, Vec3, color, time
from loguru import logger
from game.buildings.building import Building
from game.units.worker import Worker
from game.constants import (
    RESOURCE_BUILDING_HP,
    DEMONIC_RUNE_ALTAR_COST,
    BUILD_TIME_BASE,
    DEMONIC_RUNE_WORKERS_COUNT,
    SACRIFICE_RESOURCE_BURST,
    SKELETON_MASTER_COST,
    SKELETON_MASTER_TECH_PER_TICK,
    RESOURCE_TICK_INTERVAL,
)
from game.game_state import get_game_state
from game.building_models import (
    create_demonic_altar_model,
    create_skeleton_master_model,
)
from game.textures import get_texture


class UndeadSacrificialWorker(Worker):
    """Undead worker that sacrifices itself for resources."""

    def __init__(self, faction_id: str, altar_building: Entity, command_hall: Entity):
        super().__init__(
            faction_id=faction_id,
            position=Vec3(altar_building.position.x, 0.3, altar_building.position.z),
            resource_building=altar_building,
            command_hall=command_hall,
            worker_color=color.dark_gray,  # Undead gray
        )

        self.sacrifice_timer = 8.0  # Time before sacrifice

    def _update_behavior(self, dt: float) -> None:
        """
        Sacrifice behavior: wait at altar → sacrifice self → respawn after 30s.
        This creates burst resource generation.
        """
        if self.state == "idle":
            # Wait at altar before sacrifice
            self.sacrifice_timer -= dt

            if self.sacrifice_timer <= 0:
                # Sacrifice self for resources
                game_state = get_game_state()
                game_state.add_resources(
                    self.faction_id, primary=SACRIFICE_RESOURCE_BURST
                )
                logger.info(
                    f"Undead worker sacrificed for {SACRIFICE_RESOURCE_BURST} resources!"
                )

                # Kill self (will respawn after WORKER_RESPAWN_TIME)
                self.on_death()


class DemonicRuneAltar(Building):
    """
    Demonic Rune Altar - undead workers sacrifice themselves for burst resources.
    """

    def __init__(self, faction_id: str, position: Vec3, command_hall: Entity = None):
        super().__init__(
            faction_id=faction_id,
            building_name="demonic_rune_altar",
            position=position,
            max_hp=RESOURCE_BUILDING_HP,
            cost=DEMONIC_RUNE_ALTAR_COST,
            build_time=BUILD_TIME_BASE,
            produces_unit_type=None,
            model="cube",
            building_texture=get_texture("demonic_altar"),  # Dark stone with blood
            scale=Vec3(4, 5, 4),
        )

        self.workers = []
        self.command_hall = command_hall

    def on_construction_complete(self) -> None:
        """Spawn sacrificial workers when construction completes."""
        super().on_construction_complete()

        for i in range(DEMONIC_RUNE_WORKERS_COUNT):
            worker = UndeadSacrificialWorker(self.faction_id, self, self.command_hall)
            self.workers.append(worker)

        logger.info(
            f"Demonic Rune Altar spawned {DEMONIC_RUNE_WORKERS_COUNT} sacrificial workers"
        )

    def update(self, dt: float = 0.016) -> None:
        """Update building and workers."""
        super().update(dt)

        for worker in self.workers:
            worker.update(dt)


class SkeletonMaster(Building):
    """
    Skeleton Master - passive tech building for undead (necromancers improving spells).
    """

    def __init__(self, faction_id: str, position: Vec3):
        super().__init__(
            faction_id=faction_id,
            building_name="skeleton_master",
            position=position,
            max_hp=RESOURCE_BUILDING_HP,
            cost=SKELETON_MASTER_COST,
            build_time=BUILD_TIME_BASE * 2,
            produces_unit_type=None,
            model="cube",
            building_texture=get_texture("skeleton_master"),  # Dark stone with purple glow
            scale=Vec3(4, 6, 4),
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
            self.tech_points += SKELETON_MASTER_TECH_PER_TICK
            self.last_tick_time = current_time
            logger.debug(f"Skeleton Master tech: {self.tech_points:.2f}")
