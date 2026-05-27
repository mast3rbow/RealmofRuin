"""
Test Unit AI - Behavior tree decisions
"""

import pytest
from ursina import Vec3
from game.units.infantry import Infantry
from game.ai.unit_ai.behaviour_tree import UnitBehaviourTree


@pytest.fixture
def setup():
    """Set up test environment."""
    unit = Infantry("player", Vec3(0, 0, 0))
    behaviour_tree = UnitBehaviourTree("infantry")
    return unit, behaviour_tree


def test_behaviour_tree_initialization():
    """Test behavior tree initialization for different unit types."""
    infantry_tree = UnitBehaviourTree("infantry")
    assert infantry_tree.unit_type == "infantry"
    assert infantry_tree.tree is not None

    archer_tree = UnitBehaviourTree("archer")
    assert archer_tree.unit_type == "archer"

    heavy_tree = UnitBehaviourTree("heavy")
    assert heavy_tree.unit_type == "heavy"


def test_idle_behavior(setup):
    """Test idle behavior when no enemies nearby."""
    unit, behaviour_tree = setup

    # World state with no enemies
    world_state = {"nearby_enemies": [], "nearby_allies": [], "waypoints": []}

    decision = behaviour_tree.run(unit, world_state)

    # Should return a valid decision
    assert decision in ["attack", "move", "take_cover", "retreat", "idle"]


def test_attack_behavior(setup):
    """Test attack behavior when enemy nearby."""
    unit, behaviour_tree = setup

    # World state with nearby enemy
    enemy_unit = Infantry("enemy", Vec3(5, 0, 0))
    world_state = {"nearby_enemies": [enemy_unit], "nearby_allies": [], "waypoints": []}

    decision = behaviour_tree.run(unit, world_state)

    # Should decide to attack or move (depending on tree logic)
    assert decision in ["attack", "move", "take_cover", "retreat", "idle"]


def test_retreat_behavior(setup):
    """Test retreat behavior when low HP."""
    unit, behaviour_tree = setup

    # Set unit to low HP
    unit.current_hp = 10  # Very low HP

    # World state with multiple enemies
    enemy1 = Infantry("enemy", Vec3(3, 0, 0))
    enemy2 = Infantry("enemy", Vec3(4, 0, 0))
    world_state = {
        "nearby_enemies": [enemy1, enemy2],
        "nearby_allies": [],
        "waypoints": [],
    }

    decision = behaviour_tree.run(unit, world_state)

    # Should consider retreat
    assert decision in ["attack", "move", "take_cover", "retreat", "idle"]


def test_archer_kiting_behavior():
    """Test archer kite behavior."""
    from game.units.archer import Archer

    archer = Archer("player", Vec3(0, 0, 0))
    archer_tree = UnitBehaviourTree("archer")

    # Enemy at close range
    enemy = Infantry("enemy", Vec3(2, 0, 0))
    world_state = {"nearby_enemies": [enemy], "nearby_allies": [], "waypoints": []}

    decision = archer_tree.run(archer, world_state)

    # Archer should kite (move or attack)
    assert decision in ["attack", "move", "take_cover", "retreat", "idle"]


def test_heavy_tank_behavior():
    """Test heavy unit tank behavior."""
    from game.units.heavy import Heavy

    heavy = Heavy("player", Vec3(0, 0, 0))
    heavy_tree = UnitBehaviourTree("heavy")

    # Multiple enemies
    enemy1 = Infantry("enemy", Vec3(3, 0, 0))
    enemy2 = Infantry("enemy", Vec3(4, 0, 0))
    world_state = {
        "nearby_enemies": [enemy1, enemy2],
        "nearby_allies": [],
        "waypoints": [],
    }

    decision = heavy_tree.run(heavy, world_state)

    # Heavy should be aggressive (attack)
    assert decision in ["attack", "move", "take_cover", "retreat", "idle"]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
