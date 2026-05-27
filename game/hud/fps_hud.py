"""
FPS HUD - First-person view UI
"""

from ursina import Text, Entity, color, Vec3
from loguru import logger


class FPSHUD:
    """
    FPS mode HUD elements:
    - Crosshair (center)
    - Health bar (bottom-left)
    - Ability cooldown display (bottom-center)
    - Return prompt (top-center)
    """

    def __init__(self):
        """Initialize FPS HUD elements."""
        # Crosshair
        self.crosshair = Text(
            text="+", position=(0, 0), scale=3, color=color.white, origin=(0, 0)
        )

        # Health bar background
        self.health_bg = Entity(
            model="quad",
            color=color.rgba(0, 0, 0, 150),
            scale=(0.3, 0.05),
            position=(-0.7, -0.4, 0),
        )

        # Health bar fill
        self.health_fill = Entity(
            model="quad", color=color.red, scale=(0.3, 0.04), position=(-0.7, -0.4, 0)
        )

        # Health text
        self.health_text = Text(
            text="300/300 HP", position=(-0.7, -0.35), scale=1.0, color=color.white
        )

        # Ability cooldown displays
        abilities = ["Q", "E", "R"]
        self.ability_texts = []
        for i, key in enumerate(abilities):
            ability_text = Text(
                text=f"{key}: Ready",
                position=(-0.15 + i * 0.15, -0.4),
                scale=1.0,
                color=color.green,
            )
            self.ability_texts.append(ability_text)

        # Return prompt
        self.return_prompt = Text(
            text="WASD: Move | Shift: Sprint | F: Return to RTS",
            position=(0, 0.45),
            scale=1.0,
            color=color.yellow,
        )

        # Kill feed area placeholder
        self.kill_feed_text = Text(
            text="", position=(0.65, 0.35), scale=0.8, color=color.white, origin=(0, 0)
        )

        self.elements = [
            self.crosshair,
            self.health_bg,
            self.health_fill,
            self.health_text,
            self.return_prompt,
            self.kill_feed_text,
        ] + self.ability_texts

        logger.debug("FPSHUD initialized")

    def show(self) -> None:
        """Show FPS HUD elements."""
        for element in self.elements:
            element.enabled = True

    def hide(self) -> None:
        """Hide FPS HUD elements."""
        for element in self.elements:
            element.enabled = False

    def update(self, game_state) -> None:
        """Update HUD with current game state."""
        # TODO: Update health bar from hero
        # TODO: Update ability cooldowns
        pass
