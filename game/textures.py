"""
Procedural Texture Generation
Simple textures for terrain, buildings, and units
"""

from ursina import Texture, color
from PIL import Image, ImageDraw
import numpy as np
from loguru import logger


def create_grass_texture(size: int = 128) -> Texture:
    """
    Create a simple grass texture with green variations.

    Args:
        size: Texture size in pixels

    Returns:
        Ursina Texture object
    """
    img = Image.new("RGB", (size, size))
    pixels = img.load()

    # Base grass colors
    grass_dark = (34, 139, 34)  # Forest green
    grass_light = (50, 180, 50)  # Lighter green
    grass_yellow = (60, 160, 40)  # Yellowish green

    for y in range(size):
        for x in range(size):
            # Random variation
            rand = np.random.random()
            if rand > 0.95:
                c = grass_yellow
            elif rand > 0.7:
                c = grass_light
            else:
                c = grass_dark

            # Add some noise
            noise = int(np.random.random() * 20 - 10)
            c = (
                max(0, min(255, c[0] + noise)),
                max(0, min(255, c[1] + noise)),
                max(0, min(255, c[2] + noise)),
            )
            pixels[x, y] = c

    # Convert to Ursina texture
    texture = Texture(img)
    logger.info("Grass texture created")
    return texture


def create_brick_texture(size: int = 128) -> Texture:
    """
    Create a simple brick wall texture.

    Args:
        size: Texture size in pixels

    Returns:
        Ursina Texture object
    """
    img = Image.new("RGB", (size, size))
    draw = ImageDraw.Draw(img)

    # Background - mortar color
    mortar_color = (180, 180, 180)
    draw.rectangle([0, 0, size, size], fill=mortar_color)

    # Brick colors
    brick_base = (139, 69, 19)  # Saddle brown
    brick_dark = (120, 60, 15)
    brick_light = (160, 80, 25)

    # Brick dimensions
    brick_width = size // 4
    brick_height = size // 8
    mortar_width = 2

    # Draw bricks in pattern
    for row in range(0, size, brick_height + mortar_width):
        # Offset every other row
        offset = (brick_width // 2) if (row // (brick_height + mortar_width)) % 2 else 0

        for col in range(-brick_width, size + brick_width, brick_width + mortar_width):
            x = col + offset

            # Choose brick color variation
            rand = np.random.random()
            if rand > 0.7:
                brick_color = brick_light
            elif rand > 0.3:
                brick_color = brick_base
            else:
                brick_color = brick_dark

            # Draw brick
            draw.rectangle(
                [x, row, x + brick_width, row + brick_height], fill=brick_color
            )

    texture = Texture(img)
    logger.info("Brick texture created")
    return texture


def create_metal_texture(size: int = 64) -> Texture:
    """
    Create a simple metallic texture for towers.

    Args:
        size: Texture size in pixels

    Returns:
        Ursina Texture object
    """
    img = Image.new("RGB", (size, size))
    pixels = img.load()

    # Metal gray with variations
    metal_base = (100, 100, 120)

    for y in range(size):
        for x in range(size):
            # Add noise and highlights
            noise = int(np.random.random() * 40 - 20)
            c = (
                max(0, min(255, metal_base[0] + noise)),
                max(0, min(255, metal_base[1] + noise)),
                max(0, min(255, metal_base[2] + noise)),
            )
            pixels[x, y] = c

    texture = Texture(img)
    logger.info("Metal texture created")
    return texture


# Global texture cache
_texture_cache = {}


def create_stone_texture(size: int = 128) -> Texture:
    """
    Create stone texture for command halls and dwarf buildings.

    Args:
        size: Texture size in pixels

    Returns:
        Ursina Texture object
    """
    img = Image.new("RGB", (size, size))
    pixels = img.load()

    # Stone gray colors
    stone_base = (120, 120, 130)
    stone_dark = (90, 90, 100)
    stone_light = (140, 140, 150)

    for y in range(size):
        for x in range(size):
            # Random stone variation
            rand = np.random.random()
            if rand > 0.85:
                base = stone_light
            elif rand > 0.7:
                base = stone_dark
            else:
                base = stone_base

            # Add noise
            noise = int(np.random.random() * 30 - 15)
            c = (
                max(0, min(255, base[0] + noise)),
                max(0, min(255, base[1] + noise)),
                max(0, min(255, base[2] + noise)),
            )
            pixels[x, y] = c

    texture = Texture(img)
    logger.info("Stone texture created")
    return texture


def create_dark_stone_texture(size: int = 128) -> Texture:
    """
    Create dark stone texture for undead buildings.

    Args:
        size: Texture size in pixels

    Returns:
        Ursina Texture object
    """
    img = Image.new("RGB", (size, size))
    pixels = img.load()

    # Dark stone colors
    stone_base = (40, 40, 45)
    stone_dark = (20, 20, 25)
    stone_purple = (50, 35, 55)

    for y in range(size):
        for x in range(size):
            # Random variation
            rand = np.random.random()
            if rand > 0.9:
                base = stone_purple
            elif rand > 0.7:
                base = stone_dark
            else:
                base = stone_base

            # Add noise
            noise = int(np.random.random() * 20 - 10)
            c = (
                max(0, min(255, base[0] + noise)),
                max(0, min(255, base[1] + noise)),
                max(0, min(255, base[2] + noise)),
            )
            pixels[x, y] = c

    texture = Texture(img)
    logger.info("Dark stone texture created")
    return texture


def create_wood_texture(size: int = 128) -> Texture:
    """
    Create wood texture for elf buildings.

    Args:
        size: Texture size in pixels

    Returns:
        Ursina Texture object
    """
    img = Image.new("RGB", (size, size))
    draw = ImageDraw.Draw(img)

    # Wood grain colors
    wood_base = (139, 90, 60)
    wood_dark = (120, 70, 40)
    wood_light = (160, 110, 80)

    # Fill base
    draw.rectangle([0, 0, size, size], fill=wood_base)

    # Draw wood grain horizontal lines
    for y in range(0, size, 8):
        offset = int(np.random.random() * 10)
        grain_color = wood_dark if np.random.random() > 0.5 else wood_light
        draw.line([(0, y + offset), (size, y + offset)], fill=grain_color, width=2)

    # Add knots (darker circles)
    for _ in range(3):
        x = int(np.random.random() * size)
        y = int(np.random.random() * size)
        radius = int(np.random.random() * 8 + 5)
        draw.ellipse(
            [x - radius, y - radius, x + radius, y + radius], fill=wood_dark
        )

    texture = Texture(img)
    logger.info("Wood texture created")
    return texture


def create_demonic_texture(size: int = 128) -> Texture:
    """
    Create demonic/hellish texture for demon faction buildings.

    Args:
        size: Texture size in pixels

    Returns:
        Ursina Texture object
    """
    img = Image.new("RGB", (size, size))
    pixels = img.load()

    # Demonic red/black colors
    demon_base = (80, 20, 20)
    demon_red = (140, 20, 20)
    demon_black = (30, 10, 10)
    demon_orange = (180, 60, 20)

    for y in range(size):
        for x in range(size):
            # Create lava-like pattern
            rand = np.random.random()
            if rand > 0.95:
                base = demon_orange  # Hot spots
            elif rand > 0.8:
                base = demon_red
            elif rand > 0.6:
                base = demon_base
            else:
                base = demon_black

            # Add noise
            noise = int(np.random.random() * 25 - 12)
            c = (
                max(0, min(255, base[0] + noise)),
                max(0, min(255, base[1] + noise)),
                max(0, min(255, base[2] + noise)),
            )
            pixels[x, y] = c

    texture = Texture(img)
    logger.info("Demonic texture created")
    return texture


def get_texture(texture_name: str) -> Texture:
    """
    Get or create a texture by name.

    Args:
        texture_name: Name of texture ('grass', 'brick', 'metal', 'stone',
                      'dark_stone', 'wood', 'demonic', 'command_hall',
                      'barracks', 'tower', 'dwarf_mine', 'rune_hall',
                      'elf_farm', 'weaving_hut', 'demonic_altar',
                      'skeleton_master', 'hellgate', 'demonic_amplifier')

    Returns:
        Ursina Texture object
    """
    if texture_name not in _texture_cache:
        if texture_name == "grass":
            _texture_cache[texture_name] = create_grass_texture()
        elif texture_name == "brick":
            _texture_cache[texture_name] = create_brick_texture()
        elif texture_name == "metal":
            _texture_cache[texture_name] = create_metal_texture()
        elif texture_name == "stone":
            _texture_cache[texture_name] = create_stone_texture()
        elif texture_name == "dark_stone":
            _texture_cache[texture_name] = create_dark_stone_texture()
        elif texture_name == "wood":
            _texture_cache[texture_name] = create_wood_texture()
        elif texture_name == "demonic":
            _texture_cache[texture_name] = create_demonic_texture()
        # Building-specific textures
        elif texture_name == "command_hall":
            _texture_cache[texture_name] = create_command_hall_texture()
        elif texture_name == "barracks":
            _texture_cache[texture_name] = create_barracks_texture()
        elif texture_name == "tower":
            _texture_cache[texture_name] = create_tower_texture()
        elif texture_name == "dwarf_mine":
            _texture_cache[texture_name] = create_dwarf_mine_texture()
        elif texture_name == "rune_hall":
            _texture_cache[texture_name] = create_rune_hall_texture()
        elif texture_name == "elf_farm":
            _texture_cache[texture_name] = create_elf_farm_texture()
        elif texture_name == "weaving_hut":
            _texture_cache[texture_name] = create_weaving_hut_texture()
        elif texture_name == "demonic_altar":
            _texture_cache[texture_name] = create_demonic_altar_texture()
        elif texture_name == "skeleton_master":
            _texture_cache[texture_name] = create_skeleton_master_texture()
        elif texture_name == "hellgate":
            _texture_cache[texture_name] = create_hellgate_texture()
        elif texture_name == "demonic_amplifier":
            _texture_cache[texture_name] = create_demonic_amplifier_texture()
        else:
            logger.warning(f"Unknown texture: {texture_name}")
            return None

    return _texture_cache[texture_name]


def create_command_hall_texture(size: int = 128) -> Texture:
    """
    Create gray stone fortress texture with darker blocks.

    Args:
        size: Texture size in pixels

    Returns:
        Ursina Texture object
    """
    img = Image.new("RGB", (size, size))
    draw = ImageDraw.Draw(img)

    # Fortress gray colors
    stone_base = (120, 120, 130)
    stone_dark = (80, 80, 90)
    mortar = (60, 60, 70)

    # Fill base
    draw.rectangle([0, 0, size, size], fill=mortar)

    # Draw stone blocks
    block_height = size // 8
    block_width = size // 6

    for row in range(0, size, block_height + 2):
        offset = (block_width // 2) if (row // (block_height + 2)) % 2 else 0

        for col in range(-block_width, size + block_width, block_width + 2):
            x = col + offset
            block_color = (
                stone_dark if np.random.random() > 0.7 else stone_base
            )

            # Add variation
            noise = int(np.random.random() * 20 - 10)
            block_color = (
                max(0, min(255, block_color[0] + noise)),
                max(0, min(255, block_color[1] + noise)),
                max(0, min(255, block_color[2] + noise)),
            )

            draw.rectangle(
                [x, row, x + block_width, row + block_height], fill=block_color
            )

    texture = Texture(img)
    logger.info("Command hall texture created")
    return texture


def create_barracks_texture(size: int = 128) -> Texture:
    """
    Create military training facility texture - stone with red accents.

    Args:
        size: Texture size in pixels

    Returns:
        Ursina Texture object
    """
    img = Image.new("RGB", (size, size))
    pixels = img.load()

    # Military stone colors with red accents
    stone_base = (100, 100, 110)
    stone_dark = (70, 70, 80)
    red_accent = (140, 60, 60)

    for y in range(size):
        for x in range(size):
            # Add red accent stripes
            if y % 16 < 2:
                base = red_accent
            else:
                rand = np.random.random()
                base = stone_dark if rand > 0.7 else stone_base

            noise = int(np.random.random() * 25 - 12)
            c = (
                max(0, min(255, base[0] + noise)),
                max(0, min(255, base[1] + noise)),
                max(0, min(255, base[2] + noise)),
            )
            pixels[x, y] = c

    texture = Texture(img)
    logger.info("Barracks texture created")
    return texture


def create_tower_texture(size: int = 128) -> Texture:
    """
    Create tall metal watchtower texture with panel details.

    Args:
        size: Texture size in pixels

    Returns:
        Ursina Texture object
    """
    img = Image.new("RGB", (size, size))
    draw = ImageDraw.Draw(img)

    # Metal colors
    metal_base = (100, 100, 120)
    metal_dark = (70, 70, 90)
    metal_light = (130, 130, 150)

    # Fill base
    draw.rectangle([0, 0, size, size], fill=metal_base)

    # Draw vertical panels
    panel_width = size // 4
    for i in range(0, size, panel_width):
        if i % (panel_width * 2) == 0:
            draw.rectangle([i, 0, i + panel_width - 2, size], fill=metal_dark)

    # Add rivets
    for y in range(10, size, 20):
        for x in range(10, size, panel_width):
            draw.ellipse(
                [x - 2, y - 2, x + 2, y + 2], fill=metal_light
            )

    texture = Texture(img)
    logger.info("Tower texture created")
    return texture


def create_dwarf_mine_texture(size: int = 128) -> Texture:
    """
    Create dark stone mine entrance with orange lantern glow.

    Args:
        size: Texture size in pixels

    Returns:
        Ursina Texture object
    """
    img = Image.new("RGB", (size, size))
    pixels = img.load()

    # Dark mine stone colors
    stone_base = (60, 60, 60)
    stone_dark = (40, 40, 40)
    orange_glow = (180, 100, 40)

    for y in range(size):
        for x in range(size):
            # Add orange glow in corners
            dist_corner = min(
                ((x - 10) ** 2 + (y - 10) ** 2) ** 0.5,
                ((x - (size - 10)) ** 2 + (y - 10) ** 2) ** 0.5,
            )

            if dist_corner < 15:
                # Near lanterns - orange glow
                glow_factor = (15 - dist_corner) / 15
                base = (
                    int(stone_base[0] + (orange_glow[0] - stone_base[0]) * glow_factor),
                    int(stone_base[1] + (orange_glow[1] - stone_base[1]) * glow_factor),
                    int(stone_base[2] + (orange_glow[2] - stone_base[2]) * glow_factor),
                )
            else:
                rand = np.random.random()
                base = stone_dark if rand > 0.6 else stone_base

            noise = int(np.random.random() * 20 - 10)
            c = (
                max(0, min(255, base[0] + noise)),
                max(0, min(255, base[1] + noise)),
                max(0, min(255, base[2] + noise)),
            )
            pixels[x, y] = c

    texture = Texture(img)
    logger.info("Dwarf mine texture created")
    return texture


def create_rune_hall_texture(size: int = 128) -> Texture:
    """
    Create stone workshop texture with glowing cyan rune patterns.

    Args:
        size: Texture size in pixels

    Returns:
        Ursina Texture object
    """
    img = Image.new("RGB", (size, size))
    draw = ImageDraw.Draw(img)
    pixels = img.load()

    # Gray stone with cyan runes
    stone_base = (80, 80, 90)
    stone_dark = (60, 60, 70)
    cyan_glow = (0, 200, 200)

    # Fill base stone
    for y in range(size):
        for x in range(size):
            rand = np.random.random()
            base = stone_dark if rand > 0.7 else stone_base
            noise = int(np.random.random() * 15 - 7)
            c = (
                max(0, min(255, base[0] + noise)),
                max(0, min(255, base[1] + noise)),
                max(0, min(255, base[2] + noise)),
            )
            pixels[x, y] = c

    # Draw glowing rune symbols
    center = size // 2
    draw.ellipse(
        [center - 15, center - 15, center + 15, center + 15],
        outline=cyan_glow,
        width=3,
    )
    # Rune lines
    draw.line(
        [(center - 10, center - 10), (center + 10, center + 10)],
        fill=cyan_glow,
        width=2,
    )
    draw.line(
        [(center - 10, center + 10), (center + 10, center - 10)],
        fill=cyan_glow,
        width=2,
    )

    texture = Texture(img)
    logger.info("Rune hall texture created")
    return texture


def create_elf_farm_texture(size: int = 128) -> Texture:
    """
    Create wooden barn texture with green crop patterns.

    Args:
        size: Texture size in pixels

    Returns:
        Ursina Texture object
    """
    img = Image.new("RGB", (size, size))
    draw = ImageDraw.Draw(img)

    # Wood and crop colors
    wood_base = (139, 90, 60)
    wood_dark = (100, 60, 40)
    crop_green = (70, 160, 60)

    # Wood planks (horizontal)
    plank_height = size // 8
    for y in range(0, size, plank_height):
        plank_color = wood_base if y % (plank_height * 2) == 0 else wood_dark
        draw.rectangle([0, y, size, y + plank_height - 1], fill=plank_color)

    # Draw wood grain
    for y in range(0, size, 4):
        offset = int(np.random.random() * 6)
        draw.line(
            [(0, y + offset), (size, y + offset)],
            fill=wood_dark,
            width=1,
        )

    # Add green crop symbols in corners
    for corner_x, corner_y in [(20, 20), (size - 30, 20), (20, size - 30), (size - 30, size - 30)]:
        for i in range(3):
            draw.rectangle(
                [corner_x + i * 3, corner_y, corner_x + i * 3 + 2, corner_y + 8],
                fill=crop_green,
            )

    texture = Texture(img)
    logger.info("Elf farm texture created")
    return texture


def create_weaving_hut_texture(size: int = 128) -> Texture:
    """
    Create wooden hut texture with purple cloth patterns.

    Args:
        size: Texture size in pixels

    Returns:
        Ursina Texture object
    """
    img = Image.new("RGB", (size, size))
    pixels = img.load()

    # Wood and purple cloth colors
    wood_base = (120, 80, 50)
    wood_dark = (90, 60, 35)
    purple_cloth = (150, 80, 180)

    for y in range(size):
        for x in range(size):
            # Purple cloth stripes
            if (x + y) % 32 < 8:
                base = purple_cloth
            else:
                rand = np.random.random()
                base = wood_dark if rand > 0.6 else wood_base

            noise = int(np.random.random() * 20 - 10)
            c = (
                max(0, min(255, base[0] + noise)),
                max(0, min(255, base[1] + noise)),
                max(0, min(255, base[2] + noise)),
            )
            pixels[x, y] = c

    texture = Texture(img)
    logger.info("Weaving hut texture created")
    return texture


def create_demonic_altar_texture(size: int = 128) -> Texture:
    """
    Create dark stone altar texture with blood-red accents.

    Args:
        size: Texture size in pixels

    Returns:
        Ursina Texture object
    """
    img = Image.new("RGB", (size, size))
    pixels = img.load()

    # Dark altar colors
    stone_base = (40, 40, 45)
    stone_black = (20, 20, 25)
    blood_red = (180, 20, 20)

    for y in range(size):
        for x in range(size):
            # Blood drips from top
            if y < 30 and x % 16 < 4:
                base = blood_red
            else:
                rand = np.random.random()
                if rand > 0.9:
                    base = blood_red
                elif rand > 0.6:
                    base = stone_black
                else:
                    base = stone_base

            noise = int(np.random.random() * 15 - 7)
            c = (
                max(0, min(255, base[0] + noise)),
                max(0, min(255, base[1] + noise)),
                max(0, min(255, base[2] + noise)),
            )
            pixels[x, y] = c

    texture = Texture(img)
    logger.info("Demonic altar texture created")
    return texture


def create_skeleton_master_texture(size: int = 128) -> Texture:
    """
    Create dark necromancer tower texture with purple mystical glow.

    Args:
        size: Texture size in pixels

    Returns:
        Ursina Texture object
    """
    img = Image.new("RGB", (size, size))
    pixels = img.load()

    # Dark tower colors with purple magic
    stone_base = (40, 35, 50)
    stone_black = (20, 18, 25)
    purple_glow = (150, 50, 200)

    for y in range(size):
        for x in range(size):
            # Purple glow from center
            dist_center = ((x - size / 2) ** 2 + (y - size / 2) ** 2) ** 0.5
            max_dist = size * 0.7

            if dist_center < size / 3:
                glow_factor = (size / 3 - dist_center) / (size / 3) * 0.3
                base = (
                    int(stone_base[0] + (purple_glow[0] - stone_base[0]) * glow_factor),
                    int(stone_base[1] + (purple_glow[1] - stone_base[1]) * glow_factor),
                    int(stone_base[2] + (purple_glow[2] - stone_base[2]) * glow_factor),
                )
            else:
                rand = np.random.random()
                base = stone_black if rand > 0.7 else stone_base

            noise = int(np.random.random() * 15 - 7)
            c = (
                max(0, min(255, base[0] + noise)),
                max(0, min(255, base[1] + noise)),
                max(0, min(255, base[2] + noise)),
            )
            pixels[x, y] = c

    texture = Texture(img)
    logger.info("Skeleton master texture created")
    return texture


def create_hellgate_texture(size: int = 128) -> Texture:
    """
    Create fiery hellgate portal texture with red/orange flames.

    Args:
        size: Texture size in pixels

    Returns:
        Ursina Texture object
    """
    img = Image.new("RGB", (size, size))
    pixels = img.load()

    # Hell portal colors
    base_red = (120, 20, 20)
    flame_orange = (220, 80, 20)
    flame_yellow = (255, 150, 30)
    hell_black = (30, 10, 10)

    for y in range(size):
        for x in range(size):
            # Create flame-like pattern
            flame_intensity = (
                (np.sin(x * 0.1 + y * 0.15) + 1) / 2
                + (np.sin(x * 0.2 - y * 0.1) + 1) / 4
            )

            rand = np.random.random()
            if flame_intensity > 1.2 and rand > 0.5:
                base = flame_yellow  # Hot spots
            elif flame_intensity > 0.8:
                base = flame_orange
            elif flame_intensity > 0.4:
                base = base_red
            else:
                base = hell_black

            noise = int(np.random.random() * 30 - 15)
            c = (
                max(0, min(255, base[0] + noise)),
                max(0, min(255, base[1] + noise)),
                max(0, min(255, base[2] + noise)),
            )
            pixels[x, y] = c

    texture = Texture(img)
    logger.info("Hellgate texture created")
    return texture


def create_demonic_amplifier_texture(size: int = 128) -> Texture:
    """
    Create red crystal spire texture with glowing energy patterns.

    Args:
        size: Texture size in pixels

    Returns:
        Ursina Texture object
    """
    img = Image.new("RGB", (size, size))
    pixels = img.load()

    # Crystal colors
    crystal_base = (140, 30, 40)
    crystal_bright = (220, 60, 70)
    crystal_dark = (80, 15, 20)
    energy_glow = (255, 100, 100)

    for y in range(size):
        for x in range(size):
            # Energy veins pattern
            vein = (np.sin(x * 0.3) * np.cos(y * 0.3) + 1) / 2

            if vein > 0.85:
                base = energy_glow  # Energy veins
            elif vein > 0.7:
                base = crystal_bright
            elif vein < 0.3:
                base = crystal_dark
            else:
                base = crystal_base

            noise = int(np.random.random() * 25 - 12)
            c = (
                max(0, min(255, base[0] + noise)),
                max(0, min(255, base[1] + noise)),
                max(0, min(255, base[2] + noise)),
            )
            pixels[x, y] = c

    texture = Texture(img)
    logger.info("Demonic amplifier texture created")
    return texture
