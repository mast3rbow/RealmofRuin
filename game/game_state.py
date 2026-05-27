"""
GameState - Global singleton for match state and win conditions
"""

from typing import Dict, Optional
from loguru import logger
from game.constants import STARTING_RESOURCES, HERO_KILLS_TO_WIN


class GameState:
    """
    Singleton pattern for global game state.
    Manages resources, win conditions, and match phase.
    """

    _instance: Optional["GameState"] = None

    def __new__(cls) -> "GameState":
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialize()
        return cls._instance

    def _initialize(self) -> None:
        """Initialize game state with default values."""
        self.match_phase: str = "lobby"  # 'lobby' | 'playing' | 'ended'
        self.winner: Optional[str] = None  # faction name or None

        # Per-faction state
        self.resources: Dict[str, Dict[str, int]] = {}
        self.hero_kill_counts: Dict[str, int] = {}

        # Camera state
        self.current_view: str = "rts"  # 'rts' | 'fps'

        # Match timer
        self.match_time: float = 0.0

        logger.info("GameState initialized")

    @classmethod
    def get_instance(cls) -> "GameState":
        """Get the singleton instance."""
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def register_faction(self, faction_id: str) -> None:
        """Register a new faction with starting resources."""
        self.resources[faction_id] = STARTING_RESOURCES.copy()
        self.hero_kill_counts[faction_id] = 0
        logger.info(f"Registered faction: {faction_id}")

    def add_resources(
        self, faction_id: str, primary: int = 0, secondary: int = 0
    ) -> None:
        """Add resources to a faction."""
        if faction_id not in self.resources:
            logger.warning(f"Faction {faction_id} not registered")
            return

        self.resources[faction_id]["primary"] += primary
        self.resources[faction_id]["secondary"] += secondary
        logger.debug(f"{faction_id} gained {primary} primary, {secondary} secondary")

    def spend_resources(
        self, faction_id: str, primary: int = 0, secondary: int = 0
    ) -> bool:
        """
        Attempt to spend resources. Returns False if insufficient.
        """
        if faction_id not in self.resources:
            logger.warning(f"Faction {faction_id} not registered")
            return False

        current = self.resources[faction_id]

        if current["primary"] < primary or current["secondary"] < secondary:
            logger.debug(
                f"{faction_id} insufficient resources: need ({primary}, {secondary}), have ({current['primary']}, {current['secondary']})"
            )
            return False

        current["primary"] -= primary
        current["secondary"] -= secondary
        logger.debug(f"{faction_id} spent {primary} primary, {secondary} secondary")
        return True

    def get_resources(self, faction_id: str) -> Dict[str, int]:
        """Get current resources for a faction."""
        return self.resources.get(faction_id, {"primary": 0, "secondary": 0})

    def record_hero_kill(self, killer_faction_id: str, victim_faction_id: str) -> None:
        """
        Record a hero kill and check win conditions.
        """
        if victim_faction_id not in self.hero_kill_counts:
            logger.warning(f"Victim faction {victim_faction_id} not registered")
            return

        self.hero_kill_counts[victim_faction_id] += 1
        kill_count = self.hero_kill_counts[victim_faction_id]

        logger.info(
            f"{killer_faction_id} killed {victim_faction_id}'s hero ({kill_count}/{HERO_KILLS_TO_WIN})"
        )

        if kill_count >= HERO_KILLS_TO_WIN:
            self.end_game(killer_faction_id, "hero_kills")

    def on_command_hall_destroyed(
        self, faction_id: str, destroyer_faction_id: str
    ) -> None:
        """Called when a Command Hall is destroyed."""
        logger.info(f"{faction_id}'s Command Hall destroyed by {destroyer_faction_id}")
        self.end_game(destroyer_faction_id, "command_hall_destroyed")

    def check_win_conditions(self) -> None:
        """Check all win conditions. Called after major events."""
        if self.match_phase != "playing":
            return

        # Win conditions are checked in real-time via record_hero_kill and on_command_hall_destroyed
        # This method is for future additional conditions (e.g., time limit, surrender)
        pass

    def end_game(self, winning_faction_id: str, reason: str) -> None:
        """End the game with a winner."""
        if self.match_phase == "ended":
            return  # Already ended

        self.match_phase = "ended"
        self.winner = winning_faction_id

        logger.info(f"GAME OVER: {winning_faction_id} wins via {reason}")

        # TODO: Trigger game over UI
        # TODO: Send network message if multiplayer

    def start_match(self) -> None:
        """Start the match."""
        self.match_phase = "playing"
        self.match_time = 0.0
        logger.info("Match started")

    def update(self, dt: float) -> None:
        """Update game state per frame."""
        if self.match_phase == "playing":
            self.match_time += dt


# Global accessor
def get_game_state() -> GameState:
    """Get the global game state singleton."""
    return GameState.get_instance()
