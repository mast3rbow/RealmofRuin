"""
Hero - Player-controlled hero unit
"""

from ursina import Entity, Vec3, color, time
from typing import Optional
from loguru import logger
from game.constants import (
    HERO_MAX_HP,
    HERO_SPEED,
    HERO_PRIMARY_ATTACK_DAMAGE,
    HERO_RESPAWN_TIME,
    HERO_AURA_RADIUS,
)
from game.hero.fitout import Fitout, FITOUT_ASSAULT
from game.hero.ability import Ability


class Hero(Entity):
    """
    Hero entity - player-controlled unit with abilities and aura.
    Can toggle between AI control (RTS mode) and player control (FPS mode).
    """

    def __init__(
        self,
        faction_id: str,
        hero_name: str,
        position: Vec3,
        fitout: Fitout = FITOUT_ASSAULT,
    ):
        """
        Initialize hero.

        Args:
            faction_id: Owning faction
            hero_name: Hero display name
            position: Spawn position
            fitout: Hero loadout configuration
        """
        self.faction_id = faction_id
        self.hero_name = hero_name
        self.fitout = fitout

        # Apply fitout bonuses
        self.max_hp = int(HERO_MAX_HP * fitout.hp_bonus)
        self.current_hp = self.max_hp
        self.speed = HERO_SPEED * fitout.speed_bonus
        self.damage_multiplier = fitout.damage_bonus

        # Control state
        self.is_player_controlled: bool = False
        self.is_alive: bool = True

        # Respawn state
        self.respawn_timer: float = 0.0
        self.kill_count_against_me: int = 0

        # Abilities (TODO: Load from fitout)
        self.ability_q: Optional[Ability] = None
        self.ability_e: Optional[Ability] = None
        self.ability_r: Optional[Ability] = None

        # Aura
        self.aura_radius: float = HERO_AURA_RADIUS
        self.aura_tick_accumulator: float = 0.0

        super().__init__(
            model="cube",
            color=color.cyan,
            scale=(1, 2, 1),
            position=position,
            collider="box",
        )

        logger.info(f"Hero spawned: {hero_name} at {position} for {faction_id}")

    def set_player_controlled(self, enabled: bool) -> None:
        """Toggle player control vs AI control."""
        self.is_player_controlled = enabled
        logger.info(f"Hero {self.hero_name} player_controlled={enabled}")

    def take_damage(self, amount: int, source=None) -> None:
        """Receive damage."""
        if not self.is_alive:
            return

        self.current_hp -= amount
        logger.debug(
            f"Hero {self.hero_name} took {amount} damage, HP: {self.current_hp}/{self.max_hp}"
        )

        if self.current_hp <= 0:
            self.on_death(killer=source)

    def on_death(self, killer=None) -> None:
        """Called when hero dies."""
        if not self.is_alive:
            return

        self.is_alive = False
        self.kill_count_against_me += 1

        logger.info(f"Hero {self.hero_name} died (death #{self.kill_count_against_me})")

        # Record kill for win condition
        from game.game_state import get_game_state

        game_state = get_game_state()

        killer_faction = (
            killer.faction_id if killer and hasattr(killer, "faction_id") else "unknown"
        )
        game_state.record_hero_kill(killer_faction, self.faction_id)

        # Start respawn timer
        self.respawn_timer = HERO_RESPAWN_TIME
        self.visible = False
        self.collider = None

        # Return camera to RTS if player-controlled
        if self.is_player_controlled:
            # TODO: camera_controller.exit_fps_mode()
            pass

    def update(self, dt: float = 0.016) -> None:
        """Update hero per frame."""
        if not self.is_alive:
            self._update_respawn(dt)
            return

        # Apply aura periodically
        self.aura_tick_accumulator += dt
        if self.aura_tick_accumulator >= 1.0:
            self.apply_aura()
            self.aura_tick_accumulator = 0.0

    def _update_respawn(self, dt: float) -> None:
        """Update respawn timer."""
        self.respawn_timer -= dt

        if self.respawn_timer <= 0:
            self.respawn()

    def respawn(self) -> None:
        """Respawn hero at Command Hall."""
        # TODO: Get Command Hall position from faction
        respawn_position = Vec3(0, 1, 0)  # Placeholder

        self.position = respawn_position
        self.current_hp = self.max_hp
        self.is_alive = True
        self.visible = True
        self.collider = "box"

        logger.info(f"Hero {self.hero_name} respawned at {respawn_position}")

    def use_ability(self, slot: str) -> bool:
        """
        Use an ability.

        Args:
            slot: 'q' | 'e' | 'r'

        Returns:
            True if ability was used
        """
        ability_map = {"q": self.ability_q, "e": self.ability_e, "r": self.ability_r}

        ability = ability_map.get(slot)
        if not ability:
            logger.warning(f"No ability in slot {slot}")
            return False

        return ability.use(caster=self)

    def apply_aura(self) -> None:
        """Apply aura effect to nearby allied units."""
        # TODO: Find allied units within aura_radius
        # TODO: Apply fitout.aura_bonus to them
        pass

    def get_hp_percent(self) -> float:
        """Get current HP as percentage (0.0 to 1.0)."""
        return self.current_hp / self.max_hp if self.max_hp > 0 else 0.0
