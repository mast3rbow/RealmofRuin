"""
Threat Map - Influence map for strategic analysis
C++ swap interface — do not change method signatures
"""

from typing import List, Dict
from ursina import Vec3
import math
from loguru import logger
from game.constants import (
    THREAT_MAP_GRID_SIZE,
    THREAT_INFLUENCE_RADIUS,
    THREAT_BUILDING_WEIGHT,
    THREAT_HERO_WEIGHT,
)


class ThreatMap:
    """
    NxN grid influence map over the battlefield.
    Each cell stores influence values per faction.

    CRITICAL: This is a C++ extension interface.
    Method signatures must not change.
    The C++ extension (extensions/src/threat_map_ext.cpp) mirrors this interface.
    """

    def __init__(self, grid_size: int, map_size: float):
        """
        Initialize threat map.

        Args:
            grid_size: NxN grid dimensions
            map_size: World map size
        """
        self.grid_size = grid_size
        self.map_size = map_size
        self.cell_size = map_size / grid_size

        # Grid stores influence per faction per cell
        # grid[x][z][faction_id] = influence_value
        self.grid: List[List[Dict[str, float]]] = [
            [{} for _ in range(grid_size)] for _ in range(grid_size)
        ]

        logger.debug(
            f"ThreatMap initialized: {grid_size}x{grid_size}, cell_size={self.cell_size:.2f}"
        )

    def update(self, units: List, buildings: List) -> None:
        """
        Recalculate influence for all entities.

        Args:
            units: List of all Unit entities
            buildings: List of all Building entities
        """
        # Clear grid
        for x in range(self.grid_size):
            for z in range(self.grid_size):
                self.grid[x][z] = {}

        # Add unit influence
        for unit in units:
            self._add_influence(unit.position, unit.faction_id, weight=1.0)

        # Add building influence (weighted more)
        for building in buildings:
            if building.is_constructed:
                self._add_influence(
                    building.position,
                    building.faction_id,
                    weight=THREAT_BUILDING_WEIGHT,
                )

        # TODO: Add hero influence (weighted most)

    def _add_influence(
        self, world_pos: Vec3, faction_id: str, weight: float = 1.0
    ) -> None:
        """
        Add influence from an entity using Gaussian falloff.

        Args:
            world_pos: Entity world position
            faction_id: Faction identifier
            weight: Influence weight multiplier
        """
        # Convert world position to grid coordinates
        grid_x = int((world_pos.x + self.map_size / 2) / self.cell_size)
        grid_z = int((world_pos.z + self.map_size / 2) / self.cell_size)

        # Clamp to grid bounds
        grid_x = max(0, min(self.grid_size - 1, grid_x))
        grid_z = max(0, min(self.grid_size - 1, grid_z))

        # Calculate influence radius in grid cells
        radius_cells = int(THREAT_INFLUENCE_RADIUS / self.cell_size)

        # Apply Gaussian falloff to nearby cells
        for dx in range(-radius_cells, radius_cells + 1):
            for dz in range(-radius_cells, radius_cells + 1):
                target_x = grid_x + dx
                target_z = grid_z + dz

                if 0 <= target_x < self.grid_size and 0 <= target_z < self.grid_size:
                    # Calculate distance
                    distance = math.sqrt(dx * dx + dz * dz) * self.cell_size

                    # Gaussian falloff
                    influence = weight * math.exp(
                        -(distance * distance)
                        / (2 * THREAT_INFLUENCE_RADIUS * THREAT_INFLUENCE_RADIUS)
                    )

                    # Add to grid
                    if faction_id not in self.grid[target_x][target_z]:
                        self.grid[target_x][target_z][faction_id] = 0.0

                    self.grid[target_x][target_z][faction_id] += influence

    def get_pressure_at(self, world_pos: Vec3, faction_id: str) -> float:
        """
        Get pressure at a world position for a faction.

        Args:
            world_pos: World position to query
            faction_id: Faction to get pressure for

        Returns:
            Pressure value: -1.0 (strong enemy) to 1.0 (strong friendly)
        """
        # Convert to grid coordinates
        grid_x = int((world_pos.x + self.map_size / 2) / self.cell_size)
        grid_z = int((world_pos.z + self.map_size / 2) / self.cell_size)

        # Clamp
        grid_x = max(0, min(self.grid_size - 1, grid_x))
        grid_z = max(0, min(self.grid_size - 1, grid_z))

        cell = self.grid[grid_x][grid_z]

        # Calculate net pressure
        friendly_influence = cell.get(faction_id, 0.0)
        enemy_influence = sum(inf for fid, inf in cell.items() if fid != faction_id)

        # Normalize to -1 to 1 range
        total = friendly_influence + enemy_influence
        if total > 0:
            return (friendly_influence - enemy_influence) / total

        return 0.0

    def get_weakest_enemy_zone(self, faction_id: str) -> Vec3:
        """
        Find the world position with lowest enemy pressure.
        Good target for attack.

        Args:
            faction_id: Faction searching for weak zone

        Returns:
            World position of weakest enemy zone
        """
        min_pressure = float("inf")
        best_cell = (0, 0)

        for x in range(self.grid_size):
            for z in range(self.grid_size):
                cell = self.grid[x][z]

                # Calculate enemy pressure
                enemy_influence = sum(
                    inf for fid, inf in cell.items() if fid != faction_id
                )

                if enemy_influence > 0 and enemy_influence < min_pressure:
                    min_pressure = enemy_influence
                    best_cell = (x, z)

        # Convert grid to world position
        world_x = (best_cell[0] * self.cell_size) - (self.map_size / 2)
        world_z = (best_cell[1] * self.cell_size) - (self.map_size / 2)

        return Vec3(world_x, 0, world_z)

    def get_most_threatened_friendly_zone(self, faction_id: str) -> Vec3:
        """
        Find friendly area under most enemy pressure.
        Good position to defend.

        Args:
            faction_id: Faction searching for threatened zone

        Returns:
            World position of most threatened zone
        """
        max_threat = 0.0
        best_cell = (0, 0)

        for x in range(self.grid_size):
            for z in range(self.grid_size):
                cell = self.grid[x][z]

                friendly_influence = cell.get(faction_id, 0.0)
                enemy_influence = sum(
                    inf for fid, inf in cell.items() if fid != faction_id
                )

                # High friendly + high enemy = contested zone
                if friendly_influence > 0:
                    threat = enemy_influence
                    if threat > max_threat:
                        max_threat = threat
                        best_cell = (x, z)

        # Convert to world position
        world_x = (best_cell[0] * self.cell_size) - (self.map_size / 2)
        world_z = (best_cell[1] * self.cell_size) - (self.map_size / 2)

        return Vec3(world_x, 0, world_z)


# ============================================================
# C++ EXTENSION SWAP
# ============================================================
try:
    from extensions import threat_map_ext as ThreatMap  # type: ignore

    logger.info("Using C++ threat map extension")
except ImportError:
    logger.info(
        "Using Python threat map (install C++ extension for better performance)"
    )
