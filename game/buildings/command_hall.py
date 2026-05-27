"""
Command Hall - Faction HQ building
Loss condition: game ends when destroyed
"""

from ursina import Vec3, color
from game.buildings.building import Building
from game.constants import COMMAND_HALL_HP, COMMAND_HALL_COST, BUILD_TIME_BASE
from game.textures import get_texture


class CommandHall(Building):
    """
    Command Hall - the faction's headquarters.
    If destroyed, the faction loses the game.
    """

    def __init__(self, faction_id: str, position: Vec3):
        super().__init__(
            faction_id=faction_id,
            building_name="command_hall",
            position=position,
            max_hp=COMMAND_HALL_HP,
            cost=COMMAND_HALL_COST,
            build_time=BUILD_TIME_BASE * 2,  # Takes longer to build
            produces_unit_type=None,
            model="cube",
            building_texture=get_texture("command_hall"),  # Gray stone fortress
            scale=Vec3(6, 6, 6),
        )

        # Command Hall starts pre-built
        self.is_constructed = True
        self.construction_progress = 1.0
        self.alpha = 1.0
