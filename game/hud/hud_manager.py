"""
HUD Manager - Switches between RTS and FPS HUDs
"""

from loguru import logger
from game.hud.rts_hud import RTSHUD
from game.hud.fps_hud import FPSHUD


class HUDManager:
    """
    Manages HUD display and switches between RTS and FPS modes.
    """

    def __init__(self, player_faction_type: str = "iron_conclave"):
        """
        Initialize HUD manager.

        Args:
            player_faction_type: Faction type for RTS build menu
        """
        self.rts_hud = RTSHUD(player_faction_type=player_faction_type)
        self.fps_hud = FPSHUD()
        self.current_mode: str = "rts"

        # Start with RTS HUD visible
        self.rts_hud.show()
        self.fps_hud.hide()

        logger.info(f"HUDManager initialized for {player_faction_type}")

    def switch_to_fps_hud(self) -> None:
        """Switch to FPS HUD."""
        if self.current_mode == "fps":
            return

        self.rts_hud.hide()
        self.fps_hud.show()
        self.current_mode = "fps"

        logger.debug("Switched to FPS HUD")

    def switch_to_rts_hud(self) -> None:
        """Switch to RTS HUD."""
        if self.current_mode == "rts":
            return

        self.fps_hud.hide()
        self.rts_hud.show()
        self.current_mode = "rts"

        logger.debug("Switched to RTS HUD")

    def update(self, game_state) -> None:
        """Update HUD with current game state."""
        if self.current_mode == "rts":
            self.rts_hud.update(game_state)
        else:
            self.fps_hud.update(game_state)
