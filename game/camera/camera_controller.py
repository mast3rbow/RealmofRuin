"""
Camera Controller - Manages switching between RTS and FPS cameras
"""

from ursina import held_keys, Entity
from loguru import logger
from game.camera.rts_camera import RTSCamera
from game.camera.fps_camera import FPSCamera
from game.game_state import get_game_state


class CameraController:
    """
    Manages camera modes and switching between RTS and FPS views.
    This is the critical system for the core gameplay mechanic.
    """

    def __init__(self, hero: Entity):
        self.rts_camera = RTSCamera()
        self.fps_camera = FPSCamera(hero)
        self.current_mode: str = "rts"  # 'rts' | 'fps'
        self.hero_ref: Entity = hero

        # F key toggle state tracking
        self.f_key_was_pressed: bool = False

        # Start in RTS mode
        self.rts_camera.activate()

        logger.info("CameraController initialized - press F to toggle camera modes")

    def enter_fps_mode(self) -> None:
        """
        Switch to first-person mode.
        Critical sequence:
        1. Disable RTS camera
        2. Enable FPS camera, attach to hero
        3. Capture mouse
        4. Notify game state
        5. TODO: Set hero to player-controlled mode
        6. TODO: Notify HUDManager to swap HUDs
        """
        if self.current_mode == "fps":
            return

        logger.info("Entering FPS mode")

        # Disable RTS camera
        self.rts_camera.deactivate()

        # Enable FPS camera
        self.fps_camera.activate()

        # Update state
        self.current_mode = "fps"
        game_state = get_game_state()
        game_state.current_view = "fps"

        # TODO: self.hero_ref.set_player_controlled(True)
        # TODO: hud_manager.switch_to_fps_hud()

        logger.info("FPS mode active - press F to return to RTS view")

    def exit_fps_mode(self) -> None:
        """
        Return to RTS mode.
        Critical sequence:
        1. Release mouse
        2. Disable FPS camera
        3. Restore RTS camera to last saved position
        4. Notify game state
        5. TODO: Set hero back to AI-controlled mode
        6. TODO: Notify HUDManager to swap HUDs
        """
        if self.current_mode == "rts":
            return

        logger.info("Exiting FPS mode")

        # Disable FPS camera
        self.fps_camera.deactivate()

        # Enable RTS camera
        self.rts_camera.activate()

        # Update state
        self.current_mode = "rts"
        game_state = get_game_state()
        game_state.current_view = "rts"

        # TODO: self.hero_ref.set_player_controlled(False)
        # TODO: hud_manager.switch_to_rts_hud()

        logger.info("RTS mode active - press F to control hero")

    def update(self, dt: float = 0.016) -> None:
        """
        Update per frame.
        Check for F key press to toggle modes.
        Delegate to active camera's update().

        Args:
            dt: Delta time since last frame
        """
        # F key toggle (with debounce)
        f_key_pressed = held_keys["f"]

        if f_key_pressed and not self.f_key_was_pressed:
            # F key just pressed
            if self.current_mode == "rts":
                self.enter_fps_mode()
            else:
                self.exit_fps_mode()

        self.f_key_was_pressed = f_key_pressed

        # Update active camera
        if self.current_mode == "rts":
            self.rts_camera.update(dt)
        else:
            self.fps_camera.update(dt)

    def handle_input(self, key: str) -> None:
        """Handle input events (for scroll wheel, etc)."""
        # Only pass scroll to RTS camera when in RTS mode
        if self.current_mode == "rts":
            if key == "scroll up":
                self.rts_camera.handle_scroll(1)
            elif key == "scroll down":
                self.rts_camera.handle_scroll(-1)
