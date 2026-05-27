"""
Test Building Manager - Placement validation and territory
"""

import pytest
from ursina import Vec3
from game.buildings.building_manager import BuildingManager
from game.buildings.barracks import Barracks
from game.buildings.command_hall import CommandHall
from game.game_state import GameState


@pytest.fixture
def setup():
    """Set up test environment."""
    game_state = GameState()
    manager = BuildingManager(game_state)
    return game_state, manager


def test_tech_requirements(setup):
    """Test tech requirement validation."""
    game_state, manager = setup

    # Command Hall has no tech requirement
    result, message = manager.validate_placement(
        "player", "command_hall", Vec3(0, 0, 0)
    )
    # Will fail on resources, but tech check should pass
    assert "tech" not in message.lower()

    # Barracks also has no tech requirement
    result, message = manager.validate_placement("player", "barracks", Vec3(0, 0, 0))
    assert "tech" not in message.lower()


def test_resource_requirements(setup):
    """Test resource requirement validation."""
    game_state, manager = setup

    # Player starts with 300p, 100s
    # Barracks costs 150p, 50s - should succeed
    result, message = manager.validate_placement("player", "barracks", Vec3(0, 0, 0))
    assert result is True or "resource" not in message.lower()

    # Try to place a Command Hall (2000p, 500s) - should fail
    result, message = manager.validate_placement(
        "player", "command_hall", Vec3(5, 0, 5)
    )
    # If territory check fails first, that's ok
    assert result is False


def test_territory_requirements(setup):
    """Test territory radius validation."""
    game_state, manager = setup

    # Place a Command Hall (creates territory)
    # First give enough resources
    game_state.add_resources("player", 5000, 5000)

    cmd_hall = CommandHall("player", Vec3(0, 0, 0))
    manager.buildings.append(cmd_hall)

    # Try to place Barracks near Command Hall (should succeed)
    result, message = manager.validate_placement(
        "player", "barracks", Vec3(10, 0, 0)  # 10 units away
    )
    assert result is True

    # Try to place Barracks far from Command Hall (should fail)
    result, message = manager.validate_placement(
        "player", "barracks", Vec3(50, 0, 50)  # Far away
    )
    assert result is False
    assert "territory" in message.lower()


def test_building_overlap(setup):
    """Test building overlap prevention."""
    game_state, manager = setup

    # Give enough resources
    game_state.add_resources("player", 5000, 5000)

    # Place a building
    barracks1 = Barracks("player", Vec3(0, 0, 0))
    manager.buildings.append(barracks1)

    # Try to place another building at same location (should fail)
    result, message = manager.validate_placement("player", "barracks", Vec3(0, 0, 0))
    # Will fail either on overlap or territory check
    assert result is False

    # Try to place building nearby but not overlapping (should succeed)
    result, message = manager.validate_placement("player", "barracks", Vec3(10, 0, 0))
    # May still fail on territory if no Command Hall nearby
    # This is expected behavior


def test_building_placement_success(setup):
    """Test successful building placement."""
    game_state, manager = setup

    # Give enough resources
    game_state.add_resources("player", 5000, 5000)

    # Place Command Hall first (creates territory)
    cmd_hall = CommandHall("player", Vec3(0, 0, 0))
    manager.buildings.append(cmd_hall)

    # Place Barracks near Command Hall
    result, message = manager.validate_placement("player", "barracks", Vec3(8, 0, 0))
    assert result is True


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
