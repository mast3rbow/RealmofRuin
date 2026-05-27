"""
Resource Node - Collectable resource nodes placed on map
"""

from ursina import Entity, Vec3, color
from loguru import logger


class ResourceNode(Entity):
    """
    Collectable resource node on the map.
    Can be harvested by worker units (future implementation).
    """

    def __init__(
        self, position: Vec3, resource_type: str = "primary", amount: int = 1000
    ):
        """
        Initialize resource node.

        Args:
            position: World position
            resource_type: 'primary' | 'secondary'
            amount: Total harvestable resources
        """
        self.resource_type = resource_type
        self.max_amount = amount
        self.current_amount = amount
        self.is_depleted = False

        # Visual appearance
        node_color = color.gold if resource_type == "primary" else color.azure

        super().__init__(
            model="cube",
            color=node_color,
            scale=(2, 2, 2),
            position=position,
            collider="box",
        )

        logger.debug(f"ResourceNode created at {position}: {resource_type} x{amount}")

    def harvest(self, amount: int) -> int:
        """
        Harvest resources from this node.

        Args:
            amount: Amount to harvest

        Returns:
            Actual amount harvested (may be less if depleting)
        """
        if self.is_depleted:
            return 0

        harvested = min(amount, self.current_amount)
        self.current_amount -= harvested

        if self.current_amount <= 0:
            self.on_depleted()
        else:
            # Update visual scale to show depletion
            scale_factor = self.current_amount / self.max_amount
            self.scale = Vec3(2, 2, 2) * scale_factor

        return harvested

    def on_depleted(self) -> None:
        """Called when resource is fully depleted."""
        self.is_depleted = True
        self.visible = False
        self.collider = None
        logger.debug(f"ResourceNode depleted at {self.position}")

    def get_remaining_percent(self) -> float:
        """Get remaining resources as percentage (0.0 to 1.0)."""
        return self.current_amount / self.max_amount if self.max_amount > 0 else 0.0
