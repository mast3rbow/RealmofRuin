"""
Behaviour Tree - py_trees wrapper for unit AI
C++ swap interface — do not change method signatures
"""

import py_trees
from typing import Dict
from loguru import logger


class UnitBehaviourTree:
    """
    Behavior tree for individual unit AI.

    CRITICAL: This is a C++ extension interface.
    Method signatures must not change.
    The C++ extension (extensions/src/unit_ai_ext.cpp) mirrors this interface.
    """

    def __init__(self, unit_type: str):
        """
        Initialize behavior tree for unit type.

        Args:
            unit_type: 'infantry' | 'archer' | 'heavy'
        """
        self.unit_type = unit_type
        self.tree = self._build_tree(unit_type)

        logger.debug(f"UnitBehaviourTree created for {unit_type}")

    def run(self, unit: "Unit", world_state: dict) -> str:
        """
        Tick the behavior tree and return action.

        INTERFACE CONTRACT for C++ extension.

        Args:
            unit: Unit entity
            world_state: Dict with keys:
                - 'nearest_enemy': Enemy entity or None
                - 'nearest_cover': Cover object or None
                - 'squad_waypoint': Vec3 or None
                - 'hp_percent': float 0.0-1.0
                - 'allies_nearby': int count
                - 'enemies_nearby': int count

        Returns:
            Action string: 'attack' | 'move' | 'take_cover' | 'retreat' | 'idle'
        """
        # Set blackboard
        blackboard = py_trees.blackboard.Client(name=f"unit_{id(unit)}")
        blackboard.register_key(key="unit", access=py_trees.common.Access.WRITE)
        blackboard.register_key(key="world", access=py_trees.common.Access.WRITE)
        blackboard.register_key(
            key="current_action", access=py_trees.common.Access.WRITE
        )

        blackboard.set("unit", unit)
        blackboard.set("world", world_state)
        blackboard.set("current_action", "idle")

        # Tick tree
        self.tree.tick_once()

        # Get action from blackboard
        action = blackboard.get("current_action")

        return action if action else "idle"

    def _build_tree(self, unit_type: str) -> py_trees.trees.BehaviourTree:
        """
        Build behavior tree for unit type.

        Args:
            unit_type: 'infantry' | 'archer' | 'heavy'

        Returns:
            BehaviourTree instance
        """
        from game.ai.unit_ai.unit_behaviours import (
            AttackNearest,
            MoveToWaypoint,
            TakeCover,
            Retreat,
            Idle,
        )

        # Different trees per unit type
        if unit_type == "infantry":
            # Infantry: aggressive, prioritize attack
            root = py_trees.composites.Selector(
                name="Infantry AI",
                children=[
                    py_trees.composites.Sequence(
                        name="Combat Sequence",
                        children=[
                            AttackNearest(name="Attack Enemy"),
                        ],
                    ),
                    MoveToWaypoint(name="Move to Waypoint"),
                    Idle(name="Idle"),
                ],
            )

        elif unit_type == "archer":
            # Archer: kite, maintain range
            root = py_trees.composites.Selector(
                name="Archer AI",
                children=[
                    AttackNearest(name="Attack from Range"),
                    TakeCover(name="Take Cover"),
                    MoveToWaypoint(name="Move to Waypoint"),
                    Idle(name="Idle"),
                ],
            )

        elif unit_type == "heavy":
            # Heavy: tank, hold ground
            root = py_trees.composites.Selector(
                name="Heavy AI",
                children=[
                    AttackNearest(name="Attack Enemy"),
                    MoveToWaypoint(name="Move to Waypoint (Slow)"),
                    Idle(name="Hold Position"),
                ],
            )

        else:
            logger.warning(f"Unknown unit type {unit_type}, using default tree")
            root = Idle(name="Default Idle")

        tree = py_trees.trees.BehaviourTree(root=root)

        return tree


# ============================================================
# C++ EXTENSION SWAP
# ============================================================
try:
    from extensions import unit_ai_ext as UnitBehaviourTree  # type: ignore

    logger.info("Using C++ unit AI extension")
except ImportError:
    logger.info("Using Python unit AI (install C++ extension for better performance)")
