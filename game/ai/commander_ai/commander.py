"""
Commander AI - Strategic decision maker for faction
"""

from typing import List
from ursina import Vec3
from loguru import logger
from game.constants import COMMANDER_TICK_RATE
from game.ai.commander_ai.threat_map import ThreatMap
from game.ai.squad_ai.squad import Squad
import time as time_module


class CommanderAI:
    """
    Commander AI - makes strategic decisions for a faction.
    Runs every 3 seconds to analyze the battlefield and issue orders.
    """

    def __init__(self, faction_id: str, map_size: int):
        """
        Initialize Commander AI.

        Args:
            faction_id: Faction this commander controls
            map_size: Map size for threat map
        """
        self.faction_id = faction_id
        self.threat_map = ThreatMap(grid_size=20, map_size=float(map_size))
        self.squads: List[Squad] = []

        self.tick_interval: float = COMMANDER_TICK_RATE
        self.tick_accumulator: float = 0.0
        self.last_decision_time: float = time_module.time()

        # Strategy state
        self.current_strategy: str = "expand"  # 'expand' | 'push' | 'defend' | 'all_in'

        logger.info(f"CommanderAI initialized for {faction_id}")

    def tick(self, dt: float, units: List, buildings: List) -> None:
        """
        Update commander AI.

        Args:
            dt: Delta time
            units: All units in game (for threat map)
            buildings: All buildings in game (for threat map)
        """
        self.tick_accumulator += dt

        if self.tick_accumulator >= self.tick_interval:
            self.tick_accumulator = 0.0
            self._make_decisions(units, buildings)

    def _make_decisions(self, units: List, buildings: List) -> None:
        """Execute strategic decision cycle."""
        # 1. Update threat map
        self.threat_map.update(units, buildings)

        # 2. Analyze situation
        base_pressure = self._get_base_pressure()

        # 3. Make strategic decisions
        if base_pressure < -0.5:
            # Base under heavy threat - recall squads to defend
            self.current_strategy = "defend"
            self._order_defend_base()
            logger.info(
                f"{self.faction_id} Commander: DEFEND BASE (pressure={base_pressure:.2f})"
            )

        elif base_pressure > 0.3:
            # Base is secure, find enemy weak point
            self.current_strategy = "push"
            weak_zone = self.threat_map.get_weakest_enemy_zone(self.faction_id)
            if weak_zone:
                self._order_attack_push(weak_zone)
                logger.info(f"{self.faction_id} Commander: PUSH to {weak_zone}")

        else:
            # Neutral situation - expand resources
            self.current_strategy = "expand"
            self._order_expand()
            logger.debug(f"{self.faction_id} Commander: EXPAND")

        self.last_decision_time = time_module.time()

    def _get_base_pressure(self) -> float:
        """Get threat pressure at faction's base."""
        # TODO: Get Command Hall position
        base_position = Vec3(0, 0, 0)  # Placeholder
        return self.threat_map.get_pressure_at(base_position, self.faction_id)

    def _order_defend_base(self) -> None:
        """Order all squads to return to base and defend."""
        for squad in self.squads:
            # TODO: Get Command Hall position
            base_position = Vec3(0, 0, 0)
            self.order_squad(squad, "defend", base_position)

    def _order_attack_push(self, target: Vec3) -> None:
        """Order squads to attack target location."""
        for squad in self.squads:
            self.order_squad(squad, "attack", target)

    def _order_expand(self) -> None:
        """Order squads to move toward resource nodes."""
        # TODO: Find unclaimed resource nodes
        # TODO: Send squads to secure them
        pass

    def order_squad(self, squad: Squad, action: str, destination: Vec3) -> None:
        """
        Issue an order to a squad.

        Args:
            squad: Squad to command
            action: 'attack' | 'defend' | 'expand' | 'recall'
            destination: Target position
        """
        squad.set_objective(action, destination)
        logger.debug(
            f"Commander ordered Squad {squad.squad_id}: {action} to {destination}"
        )

    def on_unit_spawned(self, unit) -> None:
        """Assign newly spawned unit to a squad."""
        # Find squad with space
        for squad in self.squads:
            if not squad.is_full():
                squad.add_unit(unit)
                return

        # No space - create new squad
        new_squad = Squad(
            squad_id=f"{self.faction_id}_squad_{len(self.squads)}",
            faction_id=self.faction_id,
        )
        new_squad.add_unit(unit)
        self.squads.append(new_squad)

        logger.info(f"Created new squad: {new_squad.squad_id}")

    def on_unit_died(self, unit) -> None:
        """Handle unit death."""
        if unit.squad_ref:
            squad = unit.squad_ref
            squad.remove_unit(unit)

            # Disband squad if too small
            if squad.is_below_minimum():
                self.squads.remove(squad)
                logger.info(f"Disbanded squad {squad.squad_id}")
