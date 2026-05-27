"""
Test Game State - Win conditions and resource tracking
"""

import pytest
from game.game_state import GameState
from game.constants import HERO_KILL_LOSS_THRESHOLD


def test_resource_management():
    """Test resource adding and spending."""
    game_state = GameState()

    # Player starts with 300p, 100s
    assert game_state.resources["player"]["primary"] == 300
    assert game_state.resources["player"]["secondary"] == 100

    # Add resources
    game_state.add_resources("player", 50, 25)
    assert game_state.resources["player"]["primary"] == 350
    assert game_state.resources["player"]["secondary"] == 125

    # Spend resources successfully
    success = game_state.spend_resources("player", 100, 50)
    assert success is True
    assert game_state.resources["player"]["primary"] == 250
    assert game_state.resources["player"]["secondary"] == 75

    # Try to spend more than available
    success = game_state.spend_resources("player", 1000, 0)
    assert success is False
    # Resources should not change
    assert game_state.resources["player"]["primary"] == 250


def test_hero_kill_tracking():
    """Test hero kill tracking and win condition."""
    game_state = GameState()

    # Record kills
    game_state.record_hero_kill("player", "ai")
    assert game_state.hero_kill_count["player"] == 1

    game_state.record_hero_kill("player", "ai")
    assert game_state.hero_kill_count["player"] == 2

    # Should not trigger win yet
    assert game_state.match_over is False

    # Third kill should trigger win
    game_state.record_hero_kill("player", "ai")
    assert game_state.hero_kill_count["player"] == 3
    assert game_state.match_over is True
    assert game_state.winner == "player"


def test_command_hall_destruction():
    """Test command hall destruction win condition."""
    game_state = GameState()

    # Destroy enemy command hall
    game_state.on_command_hall_destroyed("ai")

    # Should trigger win
    assert game_state.match_over is True
    assert game_state.winner == "player"


def test_check_win_conditions():
    """Test win condition checking."""
    game_state = GameState()

    # No win conditions met
    game_state.check_win_conditions()
    assert game_state.match_over is False

    # Hero kill threshold met
    game_state.hero_kill_count["ai"] = HERO_KILL_LOSS_THRESHOLD
    game_state.check_win_conditions()
    assert game_state.match_over is True
    assert game_state.winner == "player"


def test_match_timer():
    """Test match time tracking."""
    game_state = GameState()

    initial_time = game_state.match_time

    # Update with delta time
    game_state.update(dt=1.0)

    assert game_state.match_time > initial_time


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
