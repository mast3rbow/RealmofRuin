"""
RTS Camera - Overhead strategic view
"""

from ursina import camera, Vec3, mouse, held_keys
from loguru import logger
from game.constants import (
    MAP_SIZE,
    RTS_CAMERA_HEIGHT,
    RTS_CAMERA_MIN_HEIGHT,
    RTS_CAMERA_MAX_HEIGHT,
    RTS_CAMERA_SPEED,
    RTS_EDGE_SCROLL_MARGIN,
    RTS_CAMERA_ROTATION_SPEED,
    RTS_CAMERA_MOUSE_ROTATION_SPEED,
    RTS_CAMERA_ROTATION_DEADZONE,
    RTS_CAMERA_ZOOM_SPEED,
    RTS_CAMERA_MIN_PITCH,
    RTS_CAMERA_MAX_PITCH,
)


class RTSCamera:
    """Overhead RTS camera with pan, zoom, and edge-scroll."""

    def __init__(self):
        self.position: Vec3 = Vec3(
            0, RTS_CAMERA_HEIGHT, -15
        )  # Start farther back for bigger map
        self.look_at_position: Vec3 = Vec3(0, 0, 0)
        self.height: float = RTS_CAMERA_HEIGHT
        self.enabled: bool = True
        self.scroll_accumulator: float = 0.0  # Track scroll input for rotation
        self.pitch: float = -60.0  # Camera tilt angle (negative = looking down)
        self.yaw: float = 0.0  # Camera horizontal rotation (0 = looking north)

        # Saved state for restoring after FPS mode - create copies!
        self.saved_position: Vec3 = Vec3(
            self.position.x, self.position.y, self.position.z
        )
        self.saved_height: float = self.height
        self.saved_pitch: float = self.pitch
        self.saved_yaw: float = self.yaw

        logger.debug(f"RTSCamera initialized at position {self.position}")

    def activate(self) -> None:
        """Activate this camera and restore saved position."""
        self.enabled = True
        self.position = Vec3(
            self.saved_position.x, self.saved_position.y, self.saved_position.z
        )
        self.height = self.saved_height
        self.pitch = self.saved_pitch
        self.yaw = self.saved_yaw
        self._update_look_at()
        self._apply_to_ursina_camera()
        logger.debug(
            f"RTS camera activated at position {self.position}, pitch {self.pitch}°, yaw {self.yaw}°"
        )

    def deactivate(self) -> None:
        """Deactivate and save current position."""
        self.saved_position = Vec3(self.position.x, self.position.y, self.position.z)
        self.saved_height = self.height
        self.saved_pitch = self.pitch
        self.saved_yaw = self.yaw
        self.enabled = False
        logger.debug("RTS camera deactivated")

    def handle_scroll(self, scroll_amount: float) -> None:
        """Handle mouse wheel scroll for camera rotation."""
        if not self.enabled:
            return

        self.scroll_accumulator += scroll_amount

    def update(self, dt: float = 0.016) -> None:
        """
        Update camera per frame.

        Args:
            dt: Delta time since last frame
        """
        if not self.enabled:
            return

        # WASD / Arrow key panning - check each key individually
        move_forward = 0.0
        move_right = 0.0

        # Only allow WASD if not rotating with right mouse
        if not mouse.right:
            if "w" in held_keys and held_keys["w"]:
                move_forward += 1  # Move forward relative to camera
            if "s" in held_keys and held_keys["s"]:
                move_forward -= 1  # Move backward relative to camera
            if "a" in held_keys and held_keys["a"]:
                move_right -= 1  # Move left relative to camera
            if "d" in held_keys and held_keys["d"]:
                move_right += 1  # Move right relative to camera

            # Arrow keys as alternative
            if "up arrow" in held_keys and held_keys["up arrow"]:
                move_forward += 1
            if "down arrow" in held_keys and held_keys["down arrow"]:
                move_forward -= 1
            if "left arrow" in held_keys and held_keys["left arrow"]:
                move_right -= 1
            if "right arrow" in held_keys and held_keys["right arrow"]:
                move_right += 1

        # Q/E for yaw rotation
        if "q" in held_keys and held_keys["q"]:
            self.yaw -= 60.0 * dt  # Rotate left
            self.yaw = self.yaw % 360
        if "e" in held_keys and held_keys["e"]:
            self.yaw += 60.0 * dt  # Rotate right
            self.yaw = self.yaw % 360

        # Apply movement relative to camera yaw
        if move_forward != 0 or move_right != 0:
            import math

            yaw_radians = math.radians(self.yaw)

            # Calculate camera-relative movement
            # Forward direction is where camera is looking (horizontally)
            forward_x = math.sin(yaw_radians)
            forward_z = math.cos(yaw_radians)

            # Right direction is perpendicular to forward
            right_x = math.cos(yaw_radians)
            right_z = -math.sin(yaw_radians)

            # Combine movements
            move_x = forward_x * move_forward + right_x * move_right
            move_z = forward_z * move_forward + right_z * move_right

            # Normalize and apply
            move_vec = Vec3(move_x, 0, move_z)
            if move_vec.length() > 0:
                move_vec = move_vec.normalized()
                self.position += move_vec * RTS_CAMERA_SPEED * dt

        # Edge scrolling (disabled when right mouse is held)
        if not mouse.locked and not mouse.right:
            edge_speed = RTS_CAMERA_SPEED * dt

            if mouse.x < RTS_EDGE_SCROLL_MARGIN:
                self.position.x -= edge_speed
            elif mouse.x > (1 - RTS_EDGE_SCROLL_MARGIN):
                self.position.x += edge_speed

            if mouse.y < RTS_EDGE_SCROLL_MARGIN:
                self.position.z -= edge_speed  # Mouse at top = pan north
            elif mouse.y > (1 - RTS_EDGE_SCROLL_MARGIN):
                self.position.z += edge_speed  # Mouse at bottom = pan south

        # Middle mouse button panning
        if mouse.middle:
            # Pan based on mouse movement
            pan_speed = RTS_CAMERA_SPEED * 0.5
            self.position.x -= mouse.velocity[0] * pan_speed
            self.position.z += mouse.velocity[1] * pan_speed

        # Clamp camera position to map boundaries
        # Map is MAP_SIZE x MAP_SIZE centered at origin
        half_map = MAP_SIZE / 2.0
        margin = 5.0  # Small margin from edge for better view
        self.position.x = max(
            -half_map + margin, min(half_map - margin, self.position.x)
        )
        self.position.z = max(
            -half_map + margin, min(half_map - margin, self.position.z)
        )

        # Right mouse button free rotation
        if mouse.right:
            # Only rotate if mouse movement exceeds deadzone (prevents jitter)
            mouse_vel_x = abs(mouse.velocity[0])
            mouse_vel_y = abs(mouse.velocity[1])

            if (
                mouse_vel_x > RTS_CAMERA_ROTATION_DEADZONE
                or mouse_vel_y > RTS_CAMERA_ROTATION_DEADZONE
            ):
                # Rotate camera with mouse movement
                self.yaw += mouse.velocity[0] * RTS_CAMERA_MOUSE_ROTATION_SPEED
                self.pitch -= mouse.velocity[1] * RTS_CAMERA_MOUSE_ROTATION_SPEED

                # Clamp pitch
                self.pitch = max(
                    RTS_CAMERA_MIN_PITCH, min(RTS_CAMERA_MAX_PITCH, self.pitch)
                )

                # Normalize yaw to 0-360 range
                self.yaw = self.yaw % 360

        # Mouse wheel zoom/rotation
        if self.scroll_accumulator != 0:
            # If Shift is held, rotate pitch; otherwise zoom
            if "shift" in held_keys and held_keys.get("shift"):
                # Rotate camera pitch
                self.pitch += self.scroll_accumulator * RTS_CAMERA_ROTATION_SPEED
                self.pitch = max(
                    RTS_CAMERA_MIN_PITCH, min(RTS_CAMERA_MAX_PITCH, self.pitch)
                )
            else:
                # Zoom in/out by changing height
                self.height -= self.scroll_accumulator * RTS_CAMERA_ZOOM_SPEED
                self.height = max(
                    RTS_CAMERA_MIN_HEIGHT, min(RTS_CAMERA_MAX_HEIGHT, self.height)
                )
                self.position.y = self.height

            self.scroll_accumulator = 0  # Reset accumulator

        # Update look-at based on pitch and yaw
        self._update_look_at()

        # Apply to Ursina camera
        self._apply_to_ursina_camera()

    def _update_look_at(self) -> None:
        """Update look-at position based on current pitch and yaw angles."""
        import math

        # Calculate look-at point based on pitch and yaw
        pitch_radians = math.radians(self.pitch)
        yaw_radians = math.radians(self.yaw)

        # Distance to look-at point
        look_distance = 20.0

        # Calculate direction vector
        # Yaw rotates around Y axis (horizontal)
        # Pitch tilts up/down
        horizontal_dist = look_distance * math.cos(pitch_radians)
        vertical_offset = look_distance * math.sin(pitch_radians)

        # Apply yaw rotation to horizontal components
        look_x = horizontal_dist * math.sin(yaw_radians)
        look_z = horizontal_dist * math.cos(yaw_radians)

        self.look_at_position = Vec3(
            self.position.x + look_x,
            self.position.y + vertical_offset,
            self.position.z + look_z,
        )

    def _apply_to_ursina_camera(self) -> None:
        """Apply this camera's state to Ursina's camera entity."""
        camera.position = self.position
        camera.look_at(self.look_at_position)
