"""
Strategy - Strategic decision logic
"""

from typing import Dict
from loguru import logger


class StrategyState:
    """Enumeration of strategic states."""

    EXPAND = "expand"  # Build economy, capture resources
    PUSH = "push"  # Offensive, attack enemy
    DEFEND = "defend"  # Defensive, protect base
    ALL_IN = "all_in"  # Desperate final push


class StrategyEvaluator:
    """
    Utility-based strategy evaluator.
    Scores each strategy and picks the highest.
    """

    @staticmethod
    def evaluate_strategies(
        faction_resources: Dict[str, int],
        base_pressure: float,
        unit_count: int,
        enemy_unit_count: int,
    ) -> str:
        """
        Evaluate all strategies and return best one.

        Args:
            faction_resources: Current faction resources
            base_pressure: Threat pressure at base (-1 to 1)
            unit_count: Friendly unit count
            enemy_unit_count: Enemy unit count estimate

        Returns:
            Strategy name
        """
        scores = {
            StrategyState.EXPAND: StrategyEvaluator._score_expand(
                faction_resources, base_pressure, unit_count
            ),
            StrategyState.PUSH: StrategyEvaluator._score_push(
                faction_resources, unit_count, enemy_unit_count
            ),
            StrategyState.DEFEND: StrategyEvaluator._score_defend(
                base_pressure, unit_count
            ),
            StrategyState.ALL_IN: StrategyEvaluator._score_all_in(
                faction_resources, base_pressure, unit_count
            ),
        }

        best_strategy = max(scores, key=scores.get)
        logger.debug(f"Strategy scores: {scores} -> {best_strategy}")

        return best_strategy

    @staticmethod
    def _score_expand(
        resources: Dict[str, int], base_pressure: float, unit_count: int
    ) -> float:
        """Score EXPAND strategy."""
        score = 0.0

        # Good if base is secure
        if base_pressure > 0:
            score += base_pressure * 50

        # Good if low resources
        if resources["primary"] < 200:
            score += 30

        # Good if we have some units for defense
        if unit_count > 5:
            score += 20

        return score

    @staticmethod
    def _score_push(
        resources: Dict[str, int], unit_count: int, enemy_unit_count: int
    ) -> float:
        """Score PUSH strategy."""
        score = 0.0

        # Good if we have resource advantage
        if resources["primary"] > 300:
            score += 30

        # Good if we have unit advantage
        if unit_count > enemy_unit_count:
            score += (unit_count - enemy_unit_count) * 5

        return score

    @staticmethod
    def _score_defend(base_pressure: float, unit_count: int) -> float:
        """Score DEFEND strategy."""
        score = 0.0

        # Very good if base under threat
        if base_pressure < 0:
            score += abs(base_pressure) * 100

        # Need units to defend
        if unit_count < 3:
            score -= 50

        return score

    @staticmethod
    def _score_all_in(
        resources: Dict[str, int], base_pressure: float, unit_count: int
    ) -> float:
        """Score ALL_IN strategy."""
        score = 0.0

        # Desperate move - only if losing badly
        if base_pressure < -0.7 and resources["primary"] < 100:
            score += 80

        # Need some units to attack with
        if unit_count < 5:
            score -= 100

        return score
