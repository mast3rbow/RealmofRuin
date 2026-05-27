"""
RTS HUD - Overhead strategy view UI
"""

from ursina import Text, Button, Entity, color, Vec3, Panel
from loguru import logger


class RTSHUD:
    """
    RTS mode HUD elements:
    - Resource display (top bar)
    - Build menu (right side panel) with faction-specific buildings
    - Minimap placeholder (bottom-left)
    - Hero status (bottom-center)
    - Control prompt
    """

    def __init__(self, player_faction_type: str = "iron_conclave"):
        """
        Initialize RTS HUD elements.

        Args:
            player_faction_type: Type of faction for building menu
                - "iron_conclave" (Dwarves): Mine, Rune Carving Hall
                - "sylvan_court" (Elves): Farm, Weaving Hut
                - "ashen_horde" (Undead): Demonic Rune Altar, Skeleton Master
                - "ember_dominion" (Demons): Hellgate, Demonic Amplifier
        """
        self.player_faction_type = player_faction_type

        # Top bar - resources
        self.resource_text = Text(
            text="Primary: 300 | Secondary: 100",
            position=(-0.85, 0.45),
            scale=1.5,
            color=color.white,
            origin=(0, 0),
        )

        # Match timer
        self.timer_text = Text(
            text="00:00", position=(0, 0.45), scale=1.5, color=color.white
        )

        # Bottom center - hero status
        self.hero_status_text = Text(
            text="Hero: 300/300 HP", position=(0, -0.4), scale=1.2, color=color.cyan
        )

        # Control prompt
        self.control_prompt = Text(
            text="F: Hero | WASD: Pan | Q/E: Rotate | Scroll: Zoom | Shift+Scroll: Pitch | Right Mouse: Free Look | Middle Mouse: Pan",
            position=(0, 0.45),
            scale=0.9,
            color=color.yellow,
        )

        # Minimap placeholder
        self.minimap_placeholder = Entity(
            model="quad",
            color=color.rgba(50, 50, 50, 200),
            scale=(0.2, 0.2),
            position=(-0.75, -0.35, 0),
        )

        self.minimap_label = Text(
            text="MINIMAP", position=(-0.75, -0.23), scale=0.8, color=color.white
        )

        # Right side build panel - more visible
        self.build_panel_bg = Entity(
            model="quad",
            color=color.rgba(20, 20, 20, 220),
            scale=(0.25, 0.9),
            position=(0.75, 0, 0),
        )

        self.build_panel_title = Text(
            text="BUILD MENU",
            position=(0.75, 0.42),
            scale=1.2,
            color=color.orange,
            origin=(0, 0),
        )

        # Build buttons with better styling - faction-specific
        self.build_buttons = []
        buildings = self._get_faction_buildings()

        for i, (
            building_name,
            building_type,
            btn_color,
            cost_primary,
            cost_secondary,
        ) in enumerate(buildings):
            y_pos = 0.3 - i * 0.17

            # Button background
            btn_bg = Entity(
                model="quad",
                color=color.rgba(50, 50, 50, 200),
                scale=(0.22, 0.14),
                position=(0.75, y_pos, 0),
            )

            # Button text
            btn_text = Text(
                text=building_name,
                position=(0.75, y_pos + 0.02),
                scale=0.8,
                color=btn_color,
                origin=(0, 0),
            )

            # Cost text
            cost_str = (
                f"P:{cost_primary}"
                if cost_secondary == 0
                else f"P:{cost_primary} S:{cost_secondary}"
            )
            cost_text = Text(
                text=cost_str,
                position=(0.75, y_pos - 0.035),
                scale=0.6,
                color=color.light_gray,
                origin=(0, 0),
            )

            self.build_buttons.append((btn_bg, btn_text, cost_text, building_type))

        # Instructions
        self.instructions = Text(
            text="Click building then place\non terrain",
            position=(0.75, -0.35),
            scale=0.7,
            color=color.light_gray,
            origin=(0, 0),
        )

        # Collect all elements
        self.elements = [
            self.resource_text,
            self.timer_text,
            self.hero_status_text,
            self.control_prompt,
            self.minimap_placeholder,
            self.minimap_label,
            self.build_panel_bg,
            self.build_panel_title,
            self.instructions,
        ]

        # Add all button elements (only first 3 items, not building_type)
        for btn_set in self.build_buttons:
            self.elements.extend(btn_set[:3])  # btn_bg, btn_text, cost_text

        logger.debug("RTSHUD initialized")

    def _get_faction_buildings(self):
        """
        Get faction-specific building list.
        Returns: List of (display_name, building_type, color, cost_primary, cost_secondary)
        """
        base_buildings = [
            ("Barracks", "barracks", color.brown, 150, 50),
            ("Defence Tower", "defence_tower", color.gray, 125, 75),
        ]

        if self.player_faction_type == "iron_conclave":
            # Dwarves
            faction_buildings = [
                ("Dwarf Mine", "dwarf_mine", color.orange, 100, 0),
                ("Rune Carving", "rune_carving_hall", color.azure, 0, 150),
            ]
        elif self.player_faction_type == "sylvan_court":
            # Elves
            faction_buildings = [
                ("Elf Farm", "elf_farm", color.lime, 80, 0),
                ("Weaving Hut", "weaving_hut", color.cyan, 0, 120),
            ]
        elif self.player_faction_type == "ashen_horde":
            # Undead
            faction_buildings = [
                ("Rune Altar", "demonic_rune_altar", color.red, 120, 0),
                ("Skeleton Master", "skeleton_master", color.violet, 0, 180),
            ]
        elif self.player_faction_type == "ember_dominion":
            # Demons
            faction_buildings = [
                ("Hellgate", "hellgate", color.orange, 150, 0),
                ("Demon Amplifier", "demonic_amplifier", color.magenta, 0, 200),
            ]
        else:
            # Fallback
            faction_buildings = [
                ("Resource Bldg", "resource_building", color.yellow, 100, 0),
            ]

        # Combine base + faction buildings (max 4 for UI space)
        return base_buildings + faction_buildings

    def show(self) -> None:
        """Show RTS HUD elements."""
        for element in self.elements:
            element.enabled = True

    def hide(self) -> None:
        """Hide RTS HUD elements."""
        for element in self.elements:
            element.enabled = False

    def update(self, game_state) -> None:
        """Update HUD with current game state."""
        # Update resources (check for player_blue or player)
        if hasattr(game_state, "resources"):
            faction_id = (
                "player_blue" if "player_blue" in game_state.resources else "player"
            )
            if faction_id in game_state.resources:
                resources = game_state.resources[faction_id]
                self.resource_text.text = f"Primary: {resources['primary']} | Secondary: {resources['secondary']}"

        # Update timer
        if hasattr(game_state, "match_time"):
            minutes = int(game_state.match_time // 60)
            seconds = int(game_state.match_time % 60)
            self.timer_text.text = f"{minutes:02d}:{seconds:02d}"

        # TODO: Update hero status
        # TODO: Update minimap
