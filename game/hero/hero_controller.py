"""
Hero Controller - FPS input handler for hero movement and abilities
"""

from ursina import held_keys, mouse, Vec3, raycast
from loguru import logger
from game.constants import (
    HERO_SPEED,
    HERO_PRIMARY_ATTACK_DAMAGE,
    HERO_CHARGED_ATTACK_DAMAGE,
    HERO_CHARGED_ATTACK_WINDUP,
    HERO_ATTACK_RANGE,
)
import time


class HeroController:
    """
    FPS input handler for hero.
    Only active when hero.is_player_controlled == True
    """

    def __init__(self, hero):
        """
        Initialize hero controller.

        Args:
            hero: Hero entity to control
        """
        self.hero = hero
        self.charged_attack_start_time: float = 0.0
        self.is_charging_attack: bool = False

        logger.info("HeroController initialized")

    def update(self) -> None:
        """Update hero control per frame."""
        if not self.hero.is_player_controlled or not self.hero.is_alive:
            return

        self._handle_movement()
        self._handle_combat()
        self._handle_abilities()
        self._handle_camera_toggle()

    def _handle_movement(self) -> None:
        """Handle WASD movement."""
        # Get camera forward/right vectors for movement relative to look direction
        # This would be calculated from FPS camera rotation
        # For now, use simple world-space movement

        move_direction = Vec3(0, 0, 0)

        if held_keys["w"]:
            move_direction.z += 1
        if held_keys["s"]:
            move_direction.z -= 1
        if held_keys["a"]:
            move_direction.x -= 1
        if held_keys["d"]:
            move_direction.x += 1

        if move_direction.length() > 0:
            move_direction = move_direction.normalized()
            self.hero.position += move_direction * HERO_SPEED * 0.016  # Approximate dt

    def _handle_combat(self) -> None:
        """Handle LMB/RMB attacks."""
        # LMB: Primary attack
        if mouse.left:
            if not self.is_charging_attack:
                self.primary_attack()

        # RMB: Charged attack
        if mouse.right:
            if not self.is_charging_attack:
                self.is_charging_attack = True
                self.charged_attack_start_time = time.time()
        elif self.is_charging_attack:
            # Released RMB - execute charged attack
            charge_duration = time.time() - self.charged_attack_start_time
            if charge_duration >= HERO_CHARGED_ATTACK_WINDUP:
                self.charged_attack()
            self.is_charging_attack = False

    def _handle_abilities(self) -> None:
        """Handle Q/E/R ability keys."""
        if held_keys["q"]:
            self.hero.use_ability("q")
        if held_keys["e"]:
            self.hero.use_ability("e")
        if held_keys["r"]:
            self.hero.use_ability("r")

    def _handle_camera_toggle(self) -> None:
        """Handle F key to exit FPS mode."""
        # Camera toggle is handled by CameraController
        pass

    def primary_attack(self) -> None:
        """Execute primary attack (raycast from camera)."""
        # Raycast from camera center
        hit_info = raycast(
            origin=self.hero.position + Vec3(0, 1.8, 0),  # Eye level
            direction=Vec3(0, 0, 1),  # TODO: Use camera forward vector
            distance=HERO_ATTACK_RANGE,
            ignore=[self.hero],
        )

        if hit_info.hit:
            target = hit_info.entity

            # Check if target is damageable
            if hasattr(target, "take_damage") and hasattr(target, "faction_id"):
                if target.faction_id != self.hero.faction_id:
                    damage = int(
                        HERO_PRIMARY_ATTACK_DAMAGE * self.hero.damage_multiplier
                    )
                    target.take_damage(damage, source=self.hero)
                    logger.debug(
                        f"Hero primary attack hit {target} for {damage} damage"
                    )

        # TODO: Play attack animation

    def charged_attack(self) -> None:
        """Execute charged attack (higher damage)."""
        # Similar to primary attack but more damage
        hit_info = raycast(
            origin=self.hero.position + Vec3(0, 1.8, 0),
            direction=Vec3(0, 0, 1),  # TODO: Use camera forward vector
            distance=HERO_ATTACK_RANGE,
            ignore=[self.hero],
        )

        if hit_info.hit:
            target = hit_info.entity

            if hasattr(target, "take_damage") and hasattr(target, "faction_id"):
                if target.faction_id != self.hero.faction_id:
                    damage = int(
                        HERO_CHARGED_ATTACK_DAMAGE * self.hero.damage_multiplier
                    )
                    target.take_damage(damage, source=self.hero)
                    logger.info(f"Hero CHARGED attack hit {target} for {damage} damage")

        # TODO: Play charged attack animation/effect
