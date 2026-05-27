"""
NavMesh - Pathfinding grid wrapper
C++ swap interface — do not change method signatures
"""

from typing import List, Tuple
from pathfinding.core.grid import Grid
from pathfinding.finder.a_star import AStarFinder
from loguru import logger


class NavMesh:
    """
    Navigation mesh for pathfinding.

    CRITICAL: This is a C++ extension interface.
    Method signatures must not change.
    The C++ extension (extensions/src/pathfinding_ext.cpp) mirrors this interface.
    """

    def __init__(self, width: int, height: int):
        """
        Initialize navigation grid.

        Args:
            width: Grid width in cells
            height: Grid height in cells
        """
        self.width = width
        self.height = height

        # Create pathfinding grid (all cells passable by default)
        self.grid = Grid(width=width, height=height)

        # A* pathfinder
        self.finder = AStarFinder()

        logger.debug(f"NavMesh initialized: {width}x{height}")

    def find_path(
        self, start: Tuple[int, int], end: Tuple[int, int]
    ) -> List[Tuple[int, int]]:
        """
        Find path from start to end using A*.

        Args:
            start: (x, z) grid coordinates
            end: (x, z) grid coordinates

        Returns:
            List of (x, z) waypoints, empty if no path found
        """
        # Clamp coordinates to grid bounds
        start_x = max(0, min(self.width - 1, start[0]))
        start_z = max(0, min(self.height - 1, start[1]))
        end_x = max(0, min(self.width - 1, end[0]))
        end_z = max(0, min(self.height - 1, end[1]))

        # Reset grid for new pathfinding query
        self.grid.cleanup()

        # Get start and end nodes
        start_node = self.grid.node(start_x, start_z)
        end_node = self.grid.node(end_x, end_z)

        # Find path
        path, runs = self.finder.find_path(start_node, end_node, self.grid)

        # Convert to list of tuples
        waypoints = [(node.x, node.y) for node in path]

        return waypoints

    def mark_blocked(self, x: int, z: int) -> None:
        """
        Mark a grid cell as blocked (impassable).
        Called when a building is placed.

        Args:
            x: Grid x coordinate
            z: Grid z coordinate
        """
        if 0 <= x < self.width and 0 <= z < self.height:
            self.grid.node(x, z).walkable = False

    def mark_passable(self, x: int, z: int) -> None:
        """
        Mark a grid cell as passable.
        Called when a building is destroyed.

        Args:
            x: Grid x coordinate
            z: Grid z coordinate
        """
        if 0 <= x < self.width and 0 <= z < self.height:
            self.grid.node(x, z).walkable = True

    def is_walkable(self, x: int, z: int) -> bool:
        """Check if a grid cell is walkable."""
        if 0 <= x < self.width and 0 <= z < self.height:
            return self.grid.node(x, z).walkable
        return False


# ============================================================
# C++ EXTENSION SWAP
# ============================================================
# Try to import the C++ accelerated version
# If not available, fall back to Python implementation above
# ============================================================

try:
    from extensions import pathfinding_ext as NavMesh  # type: ignore

    logger.info("Using C++ pathfinding extension")
except ImportError:
    logger.info(
        "Using Python pathfinding (install C++ extension for better performance)"
    )
    # Use the Python class defined above
