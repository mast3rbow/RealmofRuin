"""
FPS Camera - First-person view attached to Hero
"""

from ursina import camera, Vec3, mouse, held_keys, Entity
from loguru import logger
from game.constants import FPS_MOUSE_SENSITIVITY, FPS_CAMERA_HEIGHT, HERO_SPEED
import math


class FPSCamera:
    """First-person camera attached to Hero entity."""

    def __init__(self, hero: Entity):
        self.hero: Entity = hero
        self.enabled: bool = False
        self.rotation_x: float = 0
        self.rotation_y: float = 0

        logger.debug("FPSCamera initialized")

    def activate(self) -> None:
        """Activate this camera and lock mouse."""
        self.enabled = True
        mouse.locked = True
        mouse.visible = False

        # Reset rotation
        self.rotation_x = 0
        self.rotation_y = 0

        self._apply_to_ursina_camera()
        logger.debug("FPS camera activated")

    def deactivate(self) -> None:
        """Deactivate and release mouse."""
        self.enabled = False
        mouse.locked = False
        mouse.visible = True
        logger.debug("FPS camera deactivated")

    def update(self, dt: float = 0.016) -> None:
        """
        Update camera per frame.

        Args:
            dt: Delta time since last frame
        """
        if not self.enabled or not self.hero:
            return

        # Mouse look
        self.rotation_y += mouse.velocity[0] * FPS_MOUSE_SENSITIVITY
        self.rotation_x -= mouse.velocity[1] * FPS_MOUSE_SENSITIVITY

        # Clamp vertical rotation
        self.rotation_x = max(-89, min(89, self.rotation_x))

        # WASD hero movement in FPS mode
        move_direction = Vec3(0, 0, 0)

        if held_keys["w"]:
            move_direction.z += 1  # Forward
        if held_keys["s"]:
            move_direction.z -= 1  # Backward
        if held_keys["a"]:
            move_direction.x -= 1  # Left strafe
        if held_keys["d"]:
            move_direction.x += 1  # Right strafe

        # Move hero in the direction the camera is facing
        if move_direction.length() > 0:
            move_direction = move_direction.normalized()

            # Sprint with Shift key
            speed_multiplier = 2.0 if held_keys["shift"] else 1.0
            movement_speed = HERO_SPEED * speed_multiplier

            # Convert camera rotation to radians for movement direction
            rotation_radians = math.radians(self.rotation_y)

            # Calculate forward and right vectors based on camera rotation
            forward_x = math.sin(rotation_radians)
            forward_z = math.cos(rotation_radians)
            right_x = math.cos(rotation_radians)
            right_z = -math.sin(rotation_radians)

            # Apply movement in world space
            move_x = (
                (forward_x * move_direction.z + right_x * move_direction.x)
                * movement_speed
                * dt
            )
            move_z = (
                (forward_z * move_direction.z + right_z * move_direction.x)
                * movement_speed
                * dt
            )

            self.hero.position += Vec3(move_x, 0, move_z)

        # Apply to Ursina camera
        self._apply_to_ursina_camera()

    def _apply_to_ursina_camera(self) -> None:
        """Apply this camera's state to Ursina's camera entity."""
        # Position at hero's eye level
        camera.position = self.hero.position + Vec3(0, FPS_CAMERA_HEIGHT, 0)

        # Apply rotation
        camera.rotation_x = self.rotation_x
        camera.rotation_y = self.rotation_y
        camera.rotation_z = 0
