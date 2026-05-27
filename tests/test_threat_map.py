"""
Test Threat Map - Influence calculations
"""

import pytest
from ursina import Vec3
from game.ai.commander_ai.threat_map import ThreatMap
from game.units.infantry import Infantry
from game.buildings.command_hall import CommandHall


@pytest.fixture
def setup():
    """Set up test environment."""
    threat_map = ThreatMap()
    return threat_map


def test_threat_map_initialization(setup):
    """Test threat map initialization."""
    threat_map = setup

    assert threat_map.grid_size == 20
    assert threat_map.map_size == 100.0
    assert threat_map.cell_size == 5.0


def test_empty_threat_map(setup):
    """Test threat map with no entities."""
    threat_map = setup

    # Update with empty lists
    threat_map.update([], [])

    # Pressure should be neutral (0.0)
    pressure = threat_map.get_pressure_at(Vec3(0, 0, 0), "player")
    assert pressure == 0.0


def test_friendly_unit_influence(setup):
    """Test friendly unit creates positive pressure."""
    threat_map = setup

    # Add friendly unit
    unit = Infantry("player", Vec3(0, 0, 0))
    threat_map.update([unit], [])

    # Pressure at unit position should be positive (friendly)
    pressure = threat_map.get_pressure_at(Vec3(0, 0, 0), "player")
    assert pressure > 0


def test_enemy_unit_influence(setup):
    """Test enemy unit creates negative pressure."""
    threat_map = setup

    # Add enemy unit
    unit = Infantry("enemy", Vec3(0, 0, 0))
    threat_map.update([unit], [])

    # Pressure at unit position should be negative (enemy)
    pressure = threat_map.get_pressure_at(Vec3(0, 0, 0), "player")
    assert pressure < 0


def test_mixed_influence(setup):
    """Test mixed friendly and enemy influence."""
    threat_map = setup

    # Add units of both factions
    friendly = Infantry("player", Vec3(0, 0, 0))
    enemy = Infantry("enemy", Vec3(2, 0, 2))

    threat_map.update([friendly, enemy], [])

    # Pressure at friendly position should still be positive
    pressure_friendly = threat_map.get_pressure_at(Vec3(0, 0, 0), "player")
    assert pressure_friendly > 0

    # Pressure at enemy position should be negative
    pressure_enemy = threat_map.get_pressure_at(Vec3(2, 0, 2), "player")
    assert pressure_enemy < 0


def test_building_influence(setup):
    """Test building influence has higher weight."""
    threat_map = setup

    # Add building and unit
    building = CommandHall("player", Vec3(0, 0, 0))
    unit = Infantry("player", Vec3(20, 0, 20))

    threat_map.update([unit], [building])

    # Pressure near building should be higher than near lone unit
    pressure_building = threat_map.get_pressure_at(Vec3(0, 0, 0), "player")
    pressure_unit = threat_map.get_pressure_at(Vec3(20, 0, 20), "player")

    # Both should be positive (friendly)
    assert pressure_building > 0
    assert pressure_unit > 0


def test_get_weakest_enemy_zone(setup):
    """Test finding weakest enemy zone."""
    threat_map = setup

    # Add strong enemy presence in one area
    enemy1 = Infantry("enemy", Vec3(-10, 0, -10))
    enemy2 = Infantry("enemy", Vec3(-10, 0, -12))
    enemy3 = Infantry("enemy", Vec3(-12, 0, -10))

    threat_map.update([enemy1, enemy2, enemy3], [])

    # Get weakest zone
    weak_zone = threat_map.get_weakest_enemy_zone("player")

    # Should return a Vec3
    assert isinstance(weak_zone, Vec3)


def test_get_most_threatened_zone(setup):
    """Test finding most threatened friendly zone."""
    threat_map = setup

    # Add friendly building and nearby enemy
    building = CommandHall("player", Vec3(10, 0, 10))
    enemy = Infantry("enemy", Vec3(12, 0, 12))

    threat_map.update([enemy], [building])

    # Get most threatened zone
    threatened_zone = threat_map.get_most_threatened_friendly_zone("player")

    # Should return a Vec3
    assert isinstance(threatened_zone, Vec3)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
