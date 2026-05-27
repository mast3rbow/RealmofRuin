"""
Unit AI Factory - Returns correct behavior tree for unit type
"""

from game.ai.unit_ai.behaviour_tree import UnitBehaviourTree
from loguru import logger


class UnitAIFactory:
    """
    Factory for creating unit behavior trees.
    Caches trees per unit type for efficiency.
    """

    _tree_cache: dict = {}

    @classmethod
    def get_behaviour_tree(cls, unit_type: str) -> UnitBehaviourTree:
        """
        Get behavior tree for unit type.

        Args:
            unit_type: 'infantry' | 'archer' | 'heavy'

        Returns:
            UnitBehaviourTree instance
        """
        if unit_type not in cls._tree_cache:
            logger.debug(f"Creating new behavior tree for {unit_type}")
            cls._tree_cache[unit_type] = UnitBehaviourTree(unit_type)

        return cls._tree_cache[unit_type]

    @classmethod
    def clear_cache(cls) -> None:
        """Clear the tree cache (for testing)."""
        cls._tree_cache.clear()
        logger.debug("UnitAIFactory cache cleared")
