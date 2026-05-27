"""
Formation - Steering behaviors for squad cohesion
"""

from ursina import Vec3
from typing import List
from game.constants import SQUAD_SIZE_MAX


class Formation:
    """
    Formation controller for squad units.
    Uses steering behaviors to maintain formation shape.
    """

    @staticmethod
    def calculate_line_formation(
        leader_position: Vec3, unit_count: int, spacing: float = 2.0
    ) -> List[Vec3]:
        """
        Calculate positions for line formation.

        Args:
            leader_position: Leader unit position
            unit_count: Number of units
            spacing: Distance between units

        Returns:
            List of Vec3 positions
        """
        positions = [leader_position]

        # Spread units left and right of leader
        for i in range(1, unit_count):
            offset = (i // 2) * spacing * (1 if i % 2 == 0 else -1)
            pos = leader_position + Vec3(offset, 0, 0)
            positions.append(pos)

        return positions

    @staticmethod
    def calculate_wedge_formation(
        leader_position: Vec3, unit_count: int, spacing: float = 2.0
    ) -> List[Vec3]:
        """
        Calculate positions for wedge formation.
        Leader at front, units spread behind in V shape.
        """
        positions = [leader_position]

        for i in range(1, unit_count):
            row = (i + 1) // 2
            offset_x = (i % 2) * spacing * (1 if i % 2 == 0 else -1)
            offset_z = -row * spacing

            pos = leader_position + Vec3(offset_x, 0, offset_z)
            positions.append(pos)

        return positions

    @staticmethod
    def calculate_circle_formation(
        center: Vec3, unit_count: int, radius: float = 5.0
    ) -> List[Vec3]:
        """
        Calculate positions for circle formation.
        Units spread evenly around center point.
        """
        import math

        positions = []
        angle_step = (2 * math.pi) / unit_count

        for i in range(unit_count):
            angle = i * angle_step
            x = center.x + radius * math.cos(angle)
            z = center.z + radius * math.sin(angle)
            positions.append(Vec3(x, center.y, z))

        return positions

    @staticmethod
    def apply_separation(
        unit_position: Vec3, nearby_units: List, min_distance: float = 1.5
    ) -> Vec3:
        """
        Steering: avoid crowding nearby units.

        Returns:
            Separation force vector
        """
        force = Vec3(0, 0, 0)

        for other in nearby_units:
            distance = (unit_position - other.position).length()
            if distance < min_distance and distance > 0:
                # Push away
                direction = (unit_position - other.position).normalized()
                force += direction * (min_distance - distance)

        return force

    @staticmethod
    def apply_cohesion(
        unit_position: Vec3, squad_center: Vec3, strength: float = 0.5
    ) -> Vec3:
        """
        Steering: move toward squad center.

        Returns:
            Cohesion force vector
        """
        direction = (squad_center - unit_position).normalized()
        return direction * strength

    @staticmethod
    def apply_alignment(unit, squad_units: List, strength: float = 0.3) -> Vec3:
        """
        Steering: align movement with squad average velocity.

        Returns:
            Alignment force vector
        """
        # TODO: Track unit velocities
        # For now, return zero vector
        return Vec3(0, 0, 0)
