"""
Custom building models for faction-specific structures
"""

from ursina import Entity, Vec3, color, Mesh
from typing import Tuple


def create_dwarf_mine_model(parent: Entity) -> None:
    """
    Create dwarf mine entrance with stone arch and minecart tracks.
    Dark stone archway built into a hillside.
    """
    # Main stone archway
    arch_back = Entity(
        parent=parent,
        model="cube",
        color=color.rgb(60, 60, 60),  # Dark stone
        scale=(3, 2.5, 0.5),
        position=(0, 0, 0.25),
    )

    # Arch entrance (darker, recessed)
    entrance = Entity(
        parent=parent,
        model="cube",
        color=color.rgb(20, 20, 20),  # Black entrance
        scale=(2, 2, 0.3),
        position=(0, 0, 0),
    )

    # Left pillar
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(70, 70, 70),
        scale=(0.8, 2.5, 0.5),
        position=(-1.1, 0, 0.3),
    )

    # Right pillar
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(70, 70, 70),
        scale=(0.8, 2.5, 0.5),
        position=(1.1, 0, 0.3),
    )

    # Top arch stone
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(65, 65, 65),
        scale=(3, 0.6, 0.5),
        position=(0, 1.55, 0.3),
    )

    # Minecart track rails (left)
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(100, 80, 60),  # Rusty brown
        scale=(0.1, 0.05, 2),
        position=(-0.3, -1, 0),
    )

    # Minecart track rails (right)
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(100, 80, 60),
        scale=(0.1, 0.05, 2),
        position=(0.3, -1, 0),
    )

    # Ore cart
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(80, 60, 40),
        scale=(0.4, 0.3, 0.5),
        position=(0, -0.85, -0.5),
    )

    # Lanterns on pillars
    Entity(
        parent=parent,
        model="sphere",
        color=color.orange,
        scale=0.15,
        position=(-1.1, 1.8, 0.5),
    )
    Entity(
        parent=parent,
        model="sphere",
        color=color.orange,
        scale=0.15,
        position=(1.1, 1.8, 0.5),
    )


def create_rune_carving_hall_model(parent: Entity) -> None:
    """
    Rune Carving Hall - stone workshop with glowing runes.
    """
    # Main building body
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(80, 80, 90),  # Gray stone
        scale=(2.5, 3, 2.5),
        position=(0, 0, 0),
    )

    # Peaked roof
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(50, 50, 70),
        scale=(2.8, 0.5, 2.8),
        position=(0, 1.75, 0),
        rotation=(0, 0, 0),
    )

    # Roof peak
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(40, 40, 60),
        scale=(0.3, 0.8, 2.8),
        position=(0, 2.4, 0),
    )

    # Glowing rune crystals on corners
    for x, z in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
        Entity(
            parent=parent,
            model="cube",
            color=color.azure,
            scale=(0.2, 0.6, 0.2),
            position=(x, -0.7, z),
        )
        # Glow sphere
        Entity(
            parent=parent,
            model="sphere",
            color=color.cyan,
            scale=0.3,
            position=(x, 0, z),
        )

    # Central glowing rune
    Entity(
        parent=parent,
        model="sphere",
        color=color.cyan,
        scale=0.5,
        position=(0, 0, 0),
    )


def create_elf_farm_model(parent: Entity) -> None:
    """
    Elf Farm - wooden structure with crop rows and natural aesthetic.
    """
    # Barn structure
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(139, 90, 60),  # Wood brown
        scale=(3, 1.5, 3),
        position=(0, 0, 0),
    )

    # Sloped roof (green thatched)
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(100, 140, 80),  # Green thatch
        scale=(3.2, 0.4, 3.2),
        position=(0, 1.2, 0),
    )
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(90, 130, 70),
        scale=(3.2, 0.3, 0.3),
        position=(0, 1.5, 0),
    )

    # Crop rows (green rectangles)
    for i, x_pos in enumerate([-1.5, -0.5, 0.5, 1.5]):
        crop_green = color.rgb(50 + i * 20, 180 - i * 10, 40 + i * 15)
        Entity(
            parent=parent,
            model="cube",
            color=crop_green,
            scale=(0.3, 0.2, 2.5),
            position=(x_pos, -0.6, 0),
        )

    # Fence posts
    for z_pos in [-1.5, 1.5]:
        for x_pos in [-1.8, 0, 1.8]:
            Entity(
                parent=parent,
                model="cube",
                color=color.rgb(100, 70, 50),
                scale=(0.1, 0.5, 0.1),
                position=(x_pos, -0.5, z_pos),
            )


def create_weaving_hut_model(parent: Entity) -> None:
    """
    Weaving Hut - elegant elven structure with flowing fabric motifs.
    """
    # Main hut (lighter wood)
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(180, 150, 120),  # Light wood
        scale=(2, 2.5, 2),
        position=(0, 0, 0),
    )

    # Conical roof
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(150, 120, 180),  # Purple cloth
        scale=(2.3, 0.4, 2.3),
        position=(0, 1.5, 0),
    )
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(140, 110, 170),
        scale=(1.8, 0.4, 1.8),
        position=(0, 1.9, 0),
    )
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(130, 100, 160),
        scale=(1.3, 0.4, 1.3),
        position=(0, 2.3, 0),
    )

    # Hanging fabric strips (cyan/magenta)
    for angle in [0, 90, 180, 270]:
        import math

        rad = math.radians(angle)
        x = math.cos(rad) * 1.2
        z = math.sin(rad) * 1.2
        Entity(
            parent=parent,
            model="cube",
            color=color.cyan if angle % 180 == 0 else color.magenta,
            scale=(0.15, 1.5, 0.05),
            position=(x, -0.3, z),
        )

    # Loom frame indicator
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(200, 180, 140),
        scale=(1.5, 0.1, 0.1),
        position=(0, 0, 1.1),
    )


def create_demonic_altar_model(parent: Entity) -> None:
    """
    Demonic Rune Altar - dark stone altar with blood red runes.
    """
    # Altar base (wide)
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(40, 20, 20),  # Very dark red stone
        scale=(2.5, 0.4, 2.5),
        position=(0, -0.8, 0),
    )

    # Altar pillar
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(30, 15, 15),
        scale=(1.5, 2, 1.5),
        position=(0, 0, 0),
    )

    # Top altar stone
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(50, 20, 20),
        scale=(1.8, 0.3, 1.8),
        position=(0, 1.3, 0),
    )

    # Blood red glowing runes (floating)
    Entity(
        parent=parent,
        model="sphere",
        color=color.red,
        scale=0.4,
        position=(0, 1.6, 0),
    )

    # Corner skulls
    for x, z in [(-0.8, -0.8), (0.8, -0.8), (-0.8, 0.8), (0.8, 0.8)]:
        Entity(
            parent=parent,
            model="sphere",
            color=color.rgb(200, 200, 180),  # Bone white
            scale=0.25,
            position=(x, 1.5, z),
        )

    # Dark spikes
    for x, z in [(-1.2, 0), (1.2, 0), (0, -1.2), (0, 1.2)]:
        Entity(
            parent=parent,
            model="cube",
            color=color.rgb(20, 10, 10),
            scale=(0.15, 1.2, 0.15),
            position=(x, -0.2, z),
        )


def create_skeleton_master_model(parent: Entity) -> None:
    """
    Skeleton Master - necromancer tower with bone decorations.
    """
    # Main tower (dark stone)
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(40, 40, 50),
        scale=(2, 4, 2),
        position=(0, 0, 0),
    )

    # Tower top
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(30, 30, 40),
        scale=(2.3, 0.5, 2.3),
        position=(0, 2.25, 0),
    )

    # Spire
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(25, 25, 35),
        scale=(0.4, 1.5, 0.4),
        position=(0, 3.25, 0),
    )

    # Bone decorations on sides
    for side in [(-1.1, 0), (1.1, 0), (0, -1.1), (0, 1.1)]:
        # Ribcage effect
        for y in [-0.5, 0, 0.5, 1.0]:
            Entity(
                parent=parent,
                model="cube",
                color=color.rgb(220, 220, 200),  # Bone
                scale=(0.1, 0.08, 0.3) if side[0] != 0 else (0.3, 0.08, 0.1),
                position=(side[0], y, side[1]),
            )

    # Purple necromantic glow
    Entity(
        parent=parent,
        model="sphere",
        color=color.violet,
        scale=0.5,
        position=(0, 2.5, 0),
    )


def create_hellgate_model(parent: Entity) -> None:
    """
    Hellgate - demonic portal with flames and dark energy.
    """
    # Gate frame (left pillar)
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(80, 20, 10),  # Dark red stone
        scale=(0.6, 4, 0.6),
        position=(-1.5, 0, 0),
    )

    # Gate frame (right pillar)
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(80, 20, 10),
        scale=(0.6, 4, 0.6),
        position=(1.5, 0, 0),
    )

    # Top arch
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(70, 15, 10),
        scale=(3.6, 0.6, 0.6),
        position=(0, 2.3, 0),
    )

    # Portal surface (swirling orange/red)
    Entity(
        parent=parent,
        model="cube",
        color=color.orange,
        scale=(2.4, 4, 0.1),
        position=(0, 0, 0),
    )

    # Inner darker portal
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(150, 50, 0),
        scale=(1.8, 3.4, 0.08),
        position=(0, 0, 0),
    )

    # Portal core (bright)
    Entity(
        parent=parent,
        model="sphere",
        color=color.rgb(255, 150, 0),
        scale=(0.8, 0.8, 0.3),
        position=(0, 0, 0),
    )

    # Flame effects on pillars
    for x_pos in [-1.5, 1.5]:
        for y_pos in [-1.5, -0.5, 0.5, 1.5]:
            Entity(
                parent=parent,
                model="sphere",
                color=color.rgb(255, 100, 0),
                scale=0.2,
                position=(x_pos, y_pos, 0.4),
            )


def create_demonic_amplifier_model(parent: Entity) -> None:
    """
    Demonic Amplifier - crystalline structure radiating dark energy.
    """
    # Base platform
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(60, 20, 40),  # Dark purple
        scale=(2.5, 0.3, 2.5),
        position=(0, -1.5, 0),
    )

    # Central crystal (tall)
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(150, 50, 150),  # Magenta crystal
        scale=(0.6, 3, 0.6),
        position=(0, 0, 0),
        rotation=(0, 45, 0),
    )

    # Crystal top point
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(200, 100, 200),
        scale=(0.4, 0.8, 0.4),
        position=(0, 2.2, 0),
        rotation=(0, 45, 0),
    )

    # Orbiting energy crystals
    import math

    for i, angle in enumerate([0, 120, 240]):
        rad = math.radians(angle)
        x = math.cos(rad) * 1.2
        z = math.sin(rad) * 1.2

        Entity(
            parent=parent,
            model="cube",
            color=color.magenta if i % 2 == 0 else color.violet,
            scale=(0.3, 0.8, 0.3),
            position=(x, 0.5, z),
            rotation=(0, angle, 0),
        )

    # Energy glow sphere
    Entity(
        parent=parent,
        model="sphere",
        color=color.rgb(255, 0, 255),
        scale=0.8,
        position=(0, 0, 0),
    )

    # Floating runes around it
    for i, angle in enumerate([45, 135, 225, 315]):
        rad = math.radians(angle)
        x = math.cos(rad) * 0.9
        z = math.sin(rad) * 0.9

        Entity(
            parent=parent,
            model="sphere",
            color=color.rgb(255, 100, 255),
            scale=0.15,
            position=(x, 1.5, z),
        )


def create_command_hall_model(parent: Entity, faction_color=color.blue) -> None:
    """
    Command Hall - impressive fortress-style headquarters.
    Large central keep with towers and battlements.
    """
    # Main keep body
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(90, 90, 100),  # Stone gray
        scale=(4, 4, 4),
        position=(0, 0, 0),
    )

    # Top battlements
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(80, 80, 90),
        scale=(4.2, 0.4, 4.2),
        position=(0, 2.2, 0),
    )

    # Crenellations (battlements)
    for x in [-1.8, -0.6, 0.6, 1.8]:
        for z in [-1.8, 1.8]:
            Entity(
                parent=parent,
                model="cube",
                color=color.rgb(75, 75, 85),
                scale=(0.4, 0.6, 0.4),
                position=(x, 2.7, z),
            )
    for z in [-1.8, -0.6, 0.6, 1.8]:
        for x in [-1.8, 1.8]:
            Entity(
                parent=parent,
                model="cube",
                color=color.rgb(75, 75, 85),
                scale=(0.4, 0.6, 0.4),
                position=(x, 2.7, z),
            )

    # Corner towers
    for x, z in [(-2.2, -2.2), (2.2, -2.2), (-2.2, 2.2), (2.2, 2.2)]:
        # Tower body
        Entity(
            parent=parent,
            model="cube",
            color=color.rgb(85, 85, 95),
            scale=(0.8, 5, 0.8),
            position=(x, 0.5, z),
        )
        # Tower top
        Entity(
            parent=parent,
            model="cube",
            color=color.rgb(70, 70, 80),
            scale=(1, 0.5, 1),
            position=(x, 3.25, z),
        )
        # Tower spire
        Entity(
            parent=parent,
            model="cube",
            color=color.rgb(60, 60, 70),
            scale=(0.3, 1.2, 0.3),
            position=(x, 4.1, z),
        )

    # Faction banner/flag on main building
    Entity(
        parent=parent,
        model="cube",
        color=faction_color,
        scale=(0.15, 1.5, 0.8),
        position=(0, 3.5, 0),
    )

    # Main entrance (dark)
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(30, 30, 40),
        scale=(1.5, 2, 0.2),
        position=(0, -1, 2.1),
    )

    # Windows
    for y in [0.5, 1.5]:
        for x in [-1.5, 1.5]:
            Entity(
                parent=parent,
                model="cube",
                color=color.rgb(200, 180, 100),  # Lit window
                scale=(0.3, 0.4, 0.1),
                position=(x, y, 2.05),
            )


def create_barracks_model(parent: Entity) -> None:
    """
    Barracks - military training facility with practice grounds.
    Rectangular building with weapon racks and training dummies.
    """
    # Main building
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(110, 80, 60),  # Dark wood/stone
        scale=(3.5, 2.5, 3),
        position=(0, 0, 0),
    )

    # Sloped roof
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(80, 50, 40),  # Dark brown
        scale=(3.7, 0.4, 3.2),
        position=(0, 1.45, 0),
    )

    # Roof ridge
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(70, 45, 35),
        scale=(0.3, 0.6, 3.2),
        position=(0, 1.8, 0),
    )

    # Training dummy posts outside
    for x, z in [(-2, -2), (2, -2)]:
        # Post
        Entity(
            parent=parent,
            model="cube",
            color=color.rgb(100, 70, 50),
            scale=(0.15, 1.5, 0.15),
            position=(x, -0.5, z),
        )
        # Dummy head
        Entity(
            parent=parent,
            model="sphere",
            color=color.rgb(200, 180, 160),  # Straw
            scale=0.3,
            position=(x, 0.5, z),
        )
        # Dummy body
        Entity(
            parent=parent,
            model="cube",
            color=color.rgb(150, 130, 110),
            scale=(0.4, 0.6, 0.3),
            position=(x, 0, z),
        )

    # Weapon rack
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(90, 60, 40),
        scale=(0.1, 1.2, 1.5),
        position=(-2, -0.4, 0.5),
    )

    # Swords on rack
    for z in [-0.5, 0, 0.5]:
        Entity(
            parent=parent,
            model="cube",
            color=color.rgb(150, 150, 160),  # Metal
            scale=(0.05, 0.8, 0.1),
            position=(-2, 0, z),
            rotation=(45, 0, 0),
        )

    # Entrance
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(40, 30, 25),
        scale=(1.2, 1.8, 0.2),
        position=(0, -0.4, 1.6),
    )

    # Banner above entrance
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(150, 50, 50),  # Red banner
        scale=(0.1, 0.8, 0.5),
        position=(0, 1, 1.7),
    )


def create_defence_tower_model(parent: Entity) -> None:
    """
    Defence Tower - tall stone watchtower with archer platforms.
    Tapered tower with battlements and arrow slits.
    """
    # Tower base (wider)
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(70, 70, 80),  # Dark stone
        scale=(1.8, 1.5, 1.8),
        position=(0, -1.5, 0),
    )

    # Main tower shaft
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(80, 80, 90),
        scale=(1.5, 4, 1.5),
        position=(0, 0.25, 0),
    )

    # Tower top platform
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(75, 75, 85),
        scale=(1.8, 0.4, 1.8),
        position=(0, 2.5, 0),
    )

    # Battlements on top
    for x in [-0.8, 0, 0.8]:
        for z in [-0.8, 0.8]:
            Entity(
                parent=parent,
                model="cube",
                color=color.rgb(70, 70, 80),
                scale=(0.3, 0.5, 0.3),
                position=(x, 3, z),
            )
    for z in [-0.8, 0, 0.8]:
        for x in [-0.8, 0.8]:
            Entity(
                parent=parent,
                model="cube",
                color=color.rgb(70, 70, 80),
                scale=(0.3, 0.5, 0.3),
                position=(x, 3, z),
            )

    # Arrow slits (dark windows)
    arrow_slit_positions = [
        (-0.76, 0.5, 0),
        (0.76, 0.5, 0),
        (0, 0.5, -0.76),
        (0, 0.5, 0.76),
        (-0.76, 1.5, 0),
        (0.76, 1.5, 0),
        (0, 1.5, -0.76),
        (0, 1.5, 0.76),
    ]
    for x, y, z in arrow_slit_positions:
        if x != 0:  # Side slits
            Entity(
                parent=parent,
                model="cube",
                color=color.rgb(20, 20, 30),
                scale=(0.05, 0.4, 0.1),
                position=(x, y, z),
            )
        else:  # Front/back slits
            Entity(
                parent=parent,
                model="cube",
                color=color.rgb(20, 20, 30),
                scale=(0.1, 0.4, 0.05),
                position=(x, y, z),
            )

    # Brazier on top (fire)
    Entity(
        parent=parent,
        model="cube",
        color=color.rgb(100, 80, 60),  # Metal brazier
        scale=(0.4, 0.2, 0.4),
        position=(0, 3.3, 0),
    )
    Entity(
        parent=parent,
        model="sphere",
        color=color.orange,  # Fire
        scale=(0.3, 0.4, 0.3),
        position=(0, 3.6, 0),
    )

    # Support buttresses
    for x, z in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
        Entity(
            parent=parent,
            model="cube",
            color=color.rgb(65, 65, 75),
            scale=(0.3, 2, 0.3),
            position=(x, -0.75, z),
        )
