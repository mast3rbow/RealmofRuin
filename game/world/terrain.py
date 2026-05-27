"""
Terrain - Map terrain generation and NavMesh baking
"""

from ursina import Entity, Vec3, color
from loguru import logger
from game.world.nav_mesh import NavMesh
from game.textures import get_texture


class Terrain:
    """
    Game terrain with NavMesh for pathfinding.
    Currently generates a simple flat plane - future: heightmap, textures, props.
    """

    def __init__(self, size: int = 100):
        self.size: int = size

        # Create terrain entity with grass texture
        try:
            grass_texture = get_texture("grass")
            terrain_texture = grass_texture
            terrain_color = color.white
        except Exception as e:
            logger.warning(f"Failed to load grass texture: {e}, using fallback")
            terrain_texture = "white_cube"
            terrain_color = color.rgb(34, 139, 34)

        self.entity = Entity(
            model="plane",
            scale=(size, 1, size),
            texture=terrain_texture,
            color=terrain_color,
            position=Vec3(0, 0, 0),
            rotation=(0, 0, 0),
            collider="box",
        )

        # Initialize NavMesh
        self.nav_mesh = NavMesh(width=size, height=size)

        logger.info(f"Terrain created: {size}x{size} units")

    def get_nav_mesh(self) -> NavMesh:
        """Get the navigation mesh for pathfinding."""
        return self.nav_mesh

    def mark_area_blocked(self, position: Vec3, radius: float) -> None:
        """Mark an area as blocked (e.g., when building is placed)."""
        # Convert world position to grid coordinates
        grid_x = int(position.x + self.size / 2)
        grid_z = int(position.z + self.size / 2)

        # Mark cells in radius as blocked
        grid_radius = int(radius)
        for dx in range(-grid_radius, grid_radius + 1):
            for dz in range(-grid_radius, grid_radius + 1):
                if dx * dx + dz * dz <= grid_radius * grid_radius:
                    self.nav_mesh.mark_blocked(grid_x + dx, grid_z + dz)

    def mark_area_passable(self, position: Vec3, radius: float) -> None:
        """Mark an area as passable (e.g., when building is destroyed)."""
        grid_x = int(position.x + self.size / 2)
        grid_z = int(position.z + self.size / 2)

        grid_radius = int(radius)
        for dx in range(-grid_radius, grid_radius + 1):
            for dz in range(-grid_radius, grid_radius + 1):
                if dx * dx + dz * dz <= grid_radius * grid_radius:
                    self.nav_mesh.mark_passable(grid_x + dx, grid_z + dz)
