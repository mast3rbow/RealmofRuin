"""
Unit Behaviours - py_trees leaf node implementations
"""

import py_trees
from py_trees.behaviour import Behaviour
from py_trees.common import Status
from loguru import logger


class AttackNearest(Behaviour):
    """Attack the nearest enemy in vision range."""

    def __init__(self, name: str = "Attack Nearest"):
        super().__init__(name)

    def update(self) -> Status:
        """Execute behavior."""
        blackboard = py_trees.blackboard.Client(name=self.name)

        unit = blackboard.get("unit")
        world = blackboard.get("world")

        nearest_enemy = world.get("nearest_enemy")

        if nearest_enemy:
            # Attack enemy
            unit.attack(nearest_enemy)
            blackboard.set("current_action", "attack")
            return Status.SUCCESS

        return Status.FAILURE


class MoveToWaypoint(Behaviour):
    """Move unit toward squad waypoint."""

    def __init__(self, name: str = "Move To Waypoint"):
        super().__init__(name)

    def update(self) -> Status:
        """Execute behavior."""
        blackboard = py_trees.blackboard.Client(name=self.name)

        unit = blackboard.get("unit")
        world = blackboard.get("world")

        waypoint = world.get("squad_waypoint")

        if waypoint:
            unit.move_to(waypoint)
            blackboard.set("current_action", "move")
            return Status.SUCCESS

        return Status.FAILURE


class TakeCover(Behaviour):
    """Find and move to nearest cover object."""

    def __init__(self, name: str = "Take Cover"):
        super().__init__(name)

    def update(self) -> Status:
        """Execute behavior."""
        blackboard = py_trees.blackboard.Client(name=self.name)

        unit = blackboard.get("unit")
        world = blackboard.get("world")

        nearest_cover = world.get("nearest_cover")

        if nearest_cover:
            # Move toward cover
            unit.move_to(nearest_cover.position)
            blackboard.set("current_action", "take_cover")
            return Status.SUCCESS

        return Status.FAILURE


class Retreat(Behaviour):
    """Retreat toward faction Command Hall."""

    def __init__(self, name: str = "Retreat"):
        super().__init__(name)

    def update(self) -> Status:
        """Execute behavior."""
        blackboard = py_trees.blackboard.Client(name=self.name)

        unit = blackboard.get("unit")
        world = blackboard.get("world")

        hp_percent = world.get("hp_percent", 1.0)

        # Retreat if HP below 30%
        if hp_percent < 0.3:
            # TODO: Get Command Hall position
            # unit.move_to(command_hall_position)
            blackboard.set("current_action", "retreat")
            return Status.SUCCESS

        return Status.FAILURE


class Idle(Behaviour):
    """Do nothing (success always)."""

    def __init__(self, name: str = "Idle"):
        super().__init__(name)

    def update(self) -> Status:
        """Execute behavior."""
        blackboard = py_trees.blackboard.Client(name=self.name)
        blackboard.set("current_action", "idle")
        return Status.SUCCESS


class PatrolArea(Behaviour):
    """Patrol between random points in assigned area."""

    def __init__(self, name: str = "Patrol Area"):
        super().__init__(name)
        self.patrol_points = []
        self.current_patrol_index = 0

    def update(self) -> Status:
        """Execute behavior."""
        blackboard = py_trees.blackboard.Client(name=self.name)

        unit = blackboard.get("unit")

        # TODO: Generate patrol points if empty
        # TODO: Move to next patrol point

        blackboard.set("current_action", "patrol")
        return Status.RUNNING
