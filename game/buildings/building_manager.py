"""
Building Manager - Handles placement validation and build queue
"""

from typing import List, Optional
from ursina import Vec3
from loguru import logger
from game.constants import TERRITORY_RADIUS
from game.buildings.building import Building
from game.game_state import get_game_state


class BuildingManager:
    """
    Manages building placement, validation, and construction for a faction.
    """

    def __init__(self, faction_id: str):
        """
        Initialize building manager for a faction.

        Args:
            faction_id: Faction this manager serves
        """
        self.faction_id = faction_id
        self.buildings: List[Building] = []
        self.build_queue: List[dict] = []

        logger.info(f"BuildingManager initialized for {faction_id}")

    def can_place(
        self, building_type: str, position: Vec3, faction
    ) -> tuple[bool, Optional[str]]:
        """
        Check if a building can be placed at the given position.

        Args:
            building_type: Type of building to place
            position: World position
            faction: Faction object for tech checks

        Returns:
            (can_place: bool, reason: str or None)
        """
        # Check 1: Tech requirements
        if not faction.can_build(building_type):
            return False, f"Technology not unlocked: {building_type}"

        # Check 2: Resource availability
        game_state = get_game_state()
        cost = self._get_building_cost(building_type)
        resources = game_state.get_resources(self.faction_id)

        if (
            resources["primary"] < cost["primary"]
            or resources["secondary"] < cost["secondary"]
        ):
            return False, "Insufficient resources"

        # Check 3: Within territory radius (unless first building)
        if len(self.buildings) > 0:
            within_territory = False
            for building in self.buildings:
                if building.is_constructed:
                    distance = (position - building.position).length()
                    if distance <= TERRITORY_RADIUS:
                        within_territory = True
                        break

            if not within_territory:
                return False, "Outside territory"

        # Check 4: Not overlapping existing buildings
        for building in self.buildings:
            distance = (position - building.position).length()
            if distance < 6.0:  # Minimum spacing
                return False, "Too close to existing building"

        # TODO: Check 5: NavMesh walkability

        return True, None

    def place_building(
        self, building_type: str, position: Vec3, faction
    ) -> Optional[Building]:
        """
        Place a building at the given position.

        Args:
            building_type: Type of building
            position: World position
            faction: Faction object

        Returns:
            Building instance or None if placement failed
        """
        can_place, reason = self.can_place(building_type, position, faction)

        if not can_place:
            logger.warning(f"Cannot place {building_type} at {position}: {reason}")
            return None

        # Deduct resources
        game_state = get_game_state()
        cost = self._get_building_cost(building_type)

        if not game_state.spend_resources(
            self.faction_id, primary=cost["primary"], secondary=cost["secondary"]
        ):
            logger.warning(f"Failed to spend resources for {building_type}")
            return None

        # Create building instance
        building = self._create_building(building_type, position)

        if building:
            self.buildings.append(building)
            faction.add_building(building)
            logger.info(f"Building placed: {building_type} at {position}")

            # TODO: Mark NavMesh cells as blocked

        return building

    def on_building_destroyed(self, building: Building) -> None:
        """Called when a building is destroyed."""
        if building in self.buildings:
            self.buildings.remove(building)
            logger.info(f"{building.building_name} removed from {self.faction_id}")

            # TODO: Mark NavMesh cells as passable
            # TODO: Notify faction

    def _get_building_cost(self, building_type: str) -> dict:
        """Get the resource cost for a building type."""
        from game.constants import (
            COMMAND_HALL_COST,
            BARRACKS_COST,
            RESOURCE_BUILDING_COST,
            DEFENCE_TOWER_COST,
            MINE_COST,
            RUNE_CARVING_COST,
            FARM_COST,
            WEAVING_HUT_COST,
            DEMONIC_RUNE_ALTAR_COST,
            SKELETON_MASTER_COST,
            HELLGATE_COST,
            DEMONIC_AMPLIFIER_COST,
        )

        costs = {
            "command_hall": COMMAND_HALL_COST,
            "barracks": BARRACKS_COST,
            "resource_building": RESOURCE_BUILDING_COST,
            "defence_tower": DEFENCE_TOWER_COST,
            # Iron Conclave (Dwarves)
            "dwarf_mine": MINE_COST,
            "rune_carving_hall": RUNE_CARVING_COST,
            # Sylvan Court (Elves)
            "elf_farm": FARM_COST,
            "weaving_hut": WEAVING_HUT_COST,
            # Ashen Horde (Undead)
            "demonic_rune_altar": DEMONIC_RUNE_ALTAR_COST,
            "skeleton_master": SKELETON_MASTER_COST,
            # Ember Dominion (Demons)
            "hellgate": HELLGATE_COST,
            "demonic_amplifier": DEMONIC_AMPLIFIER_COST,
        }

        return costs.get(building_type, {"primary": 0, "secondary": 0})

    def _create_building(
        self, building_type: str, position: Vec3
    ) -> Optional[Building]:
        """Create a building instance of the specified type."""
        from game.buildings.command_hall import CommandHall
        from game.buildings.barracks import Barracks
        from game.buildings.resource_building import ResourceBuilding
        from game.buildings.defence_tower import DefenceTower
        from game.buildings.iron_conclave_buildings import DwarfMine, RuneCarvingHall
        from game.buildings.sylvan_court_buildings import ElfFarm, WeavingHut
        from game.buildings.ashen_horde_buildings import (
            DemonicRuneAltar,
            SkeletonMaster,
        )
        from game.buildings.ember_dominion_buildings import Hellgate, DemonicAmplifier

        building_classes = {
            "command_hall": CommandHall,
            "barracks": Barracks,
            "resource_building": ResourceBuilding,
            "defence_tower": DefenceTower,
            # Iron Conclave (Dwarves)
            "dwarf_mine": DwarfMine,
            "rune_carving_hall": RuneCarvingHall,
            # Sylvan Court (Elves)
            "elf_farm": ElfFarm,
            "weaving_hut": WeavingHut,
            # Ashen Horde (Undead)
            "demonic_rune_altar": DemonicRuneAltar,
            "skeleton_master": SkeletonMaster,
            # Ember Dominion (Demons)
            "hellgate": Hellgate,
            "demonic_amplifier": DemonicAmplifier,
        }

        building_class = building_classes.get(building_type)
        if building_class:
            return building_class(faction_id=self.faction_id, position=position)

        logger.error(f"Unknown building type: {building_type}")
        return None
