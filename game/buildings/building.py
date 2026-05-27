"""
Base Building Class
"""

from ursina import Entity, Vec3, color, time
from typing import Dict, Optional
from loguru import logger
from game.constants import BUILD_TIME_BASE


class Building(Entity):
    """
    Base class for all buildings.
    Buildings can be in construction phase or completed.
    """

    def __init__(
        self,
        faction_id: str,
        building_name: str,
        position: Vec3,
        max_hp: int,
        cost: Dict[str, int],
        build_time: float = BUILD_TIME_BASE,
        produces_unit_type: Optional[str] = None,
        model: str = "cube",
        building_color=color.gray,
        building_texture=None,
        scale: Vec3 = Vec3(3, 3, 3),
    ):
        """
        Initialize building.

        Args:
            faction_id: Owning faction
            building_name: Building type name
            position: World position
            max_hp: Maximum hit points
            cost: Resource cost dict
            build_time: Construction time in seconds
            produces_unit_type: Unit type this building trains (None for non-military)
            model: Ursina model name
            building_color: Visual color (used if no texture)
            building_texture: Ursina Texture object (overrides color)
            scale: Building scale
        """
        self.faction_id = faction_id
        self.building_name = building_name
        self.max_hp = max_hp
        self.current_hp = max_hp
        self.cost = cost
        self.build_time = build_time
        self.produces_unit_type = produces_unit_type

        # Construction state
        self.is_constructed = False
        self.construction_start_time = time.time()
        self.construction_progress = 0.0

        super().__init__(
            model=model,
            color=building_color if not building_texture else color.white,
            texture=building_texture,
            scale=scale,
            position=position,
            collider="box",
        )

        logger.debug(f"Building placed: {building_name} at {position} for {faction_id}")

    def update(self, dt: float = 0.016) -> None:
        """Update building per frame."""
        if not self.is_constructed:
            self._update_construction()

    def _update_construction(self) -> None:
        """Update construction progress."""
        elapsed = time.time() - self.construction_start_time
        self.construction_progress = min(1.0, elapsed / self.build_time)

        # Visual feedback: scale up during construction
        self.alpha = 0.5 + (self.construction_progress * 0.5)

        if self.construction_progress >= 1.0:
            self.on_construction_complete()

    def on_construction_complete(self) -> None:
        """Called when construction finishes."""
        self.is_constructed = True
        self.alpha = 1.0
        logger.info(f"{self.building_name} construction complete for {self.faction_id}")

    def take_damage(self, amount: int, source=None) -> None:
        """
        Receive damage.

        Args:
            amount: Damage amount
            source: Damage source entity (optional)
        """
        if not self.is_constructed:
            return  # Can't damage buildings under construction

        self.current_hp -= amount
        logger.debug(
            f"{self.building_name} took {amount} damage, HP: {self.current_hp}/{self.max_hp}"
        )

        if self.current_hp <= 0:
            self.on_destroyed(source)

    def on_destroyed(self, destroyer=None) -> None:
        """Called when building is destroyed."""
        logger.info(f"{self.building_name} destroyed at {self.position}")

        # Check if Command Hall
        if self.building_name == "command_hall":
            from game.game_state import get_game_state

            game_state = get_game_state()
            destroyer_faction = (
                destroyer.faction_id
                if destroyer and hasattr(destroyer, "faction_id")
                else "unknown"
            )
            game_state.on_command_hall_destroyed(self.faction_id, destroyer_faction)

        # TODO: Mark NavMesh cells as passable
        # TODO: Play destruction animation
        # TODO: Notify faction

        # Remove entity
        self.disable()

    def get_construction_progress(self) -> float:
        """Get construction progress (0.0 to 1.0)."""
        return self.construction_progress

    def get_hp_percent(self) -> float:
        """Get current HP as percentage (0.0 to 1.0)."""
        return self.current_hp / self.max_hp if self.max_hp > 0 else 0.0
