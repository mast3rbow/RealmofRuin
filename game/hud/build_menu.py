"""
Build Menu - Building selection panel for RTS mode
"""

from ursina import Button, Text, Entity, color, Vec3
from loguru import logger
from typing import Callable


class BuildMenu:
    """
    Building selection menu shown in RTS mode.
    Displays available buildings and their costs.
    """

    def __init__(self, on_building_selected: Callable[[str], None]):
        """
        Initialize build menu.

        Args:
            on_building_selected: Callback when building is selected
        """
        self.on_building_selected = on_building_selected
        self.is_visible: bool = False

        # Menu background
        self.menu_bg = Entity(
            model="quad",
            color=color.rgba(0, 0, 0, 200),
            scale=(0.8, 0.4),
            position=(0, -0.2, 0),
            enabled=False,
        )

        # Building buttons
        self.building_buttons = []
        buildings = [
            ("Barracks", 150, 50),
            ("Resource Building", 100, 0),
            ("Defence Tower", 125, 75),
        ]

        for i, (name, primary_cost, secondary_cost) in enumerate(buildings):
            x_offset = -0.3 + i * 0.3

            # Button (simulated with Entity + Text)
            btn_bg = Entity(
                model="quad",
                color=color.dark_gray,
                scale=(0.25, 0.08),
                position=(x_offset, -0.2, 0),
                enabled=False,
            )

            btn_text = Text(
                text=f"{name}\n{primary_cost}p {secondary_cost}s",
                position=(x_offset, -0.2),
                scale=0.8,
                color=color.white,
                enabled=False,
            )

            self.building_buttons.append((btn_bg, btn_text, name))

        logger.debug("BuildMenu initialized")

    def show(self) -> None:
        """Show build menu."""
        self.is_visible = True
        self.menu_bg.enabled = True
        for btn_bg, btn_text, _ in self.building_buttons:
            btn_bg.enabled = True
            btn_text.enabled = True

    def hide(self) -> None:
        """Hide build menu."""
        self.is_visible = False
        self.menu_bg.enabled = False
        for btn_bg, btn_text, _ in self.building_buttons:
            btn_bg.enabled = False
            btn_text.enabled = False

    def toggle(self) -> None:
        """Toggle build menu visibility."""
        if self.is_visible:
            self.hide()
        else:
            self.show()
