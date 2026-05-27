"""
Game Constants - All configurable game parameters
DO NOT use magic numbers elsewhere - reference these constants
"""

from typing import Final

# ============================================================
# MAP
# ============================================================
MAP_SIZE: Final[int] = 200  # world units
TERRITORY_RADIUS: Final[float] = 15.0  # building placement radius from owned buildings

# ============================================================
# RESOURCES
# ============================================================
RESOURCE_TICK_INTERVAL: Final[float] = 1.0  # seconds between resource income
STARTING_RESOURCES: Final[dict] = {"primary": 300, "secondary": 100}

# Worker Units (Faction-Specific)
WORKER_HP: Final[int] = 50
WORKER_SPEED: Final[float] = 6.0
WORKER_RESPAWN_TIME: Final[float] = 30.0  # seconds after death

# Iron Conclave (Dwarves) - Mining
MINE_WORKERS_COUNT: Final[int] = 3  # Workers per mine
MINE_GATHER_TIME: Final[float] = 5.0  # seconds to mine
MINE_GOLD_PER_TRIP: Final[int] = 10
RUNE_CARVING_TECH_PER_TICK: Final[float] = 0.1  # Tech points per second

# Sylvan Court (Elves) - Farming
FARM_WORKERS_COUNT: Final[int] = 2  # Workers per farm
FARM_GATHER_TIME: Final[float] = 4.0  # seconds to gather
FARM_FOOD_PER_TRIP: Final[int] = 8
WEAVING_TECH_PER_TICK: Final[float] = 0.1

# Ashen Horde (Undead) - Sacrifice
DEMONIC_RUNE_WORKERS_COUNT: Final[int] = 2
SACRIFICE_RESOURCE_BURST: Final[int] = 50  # Large burst on sacrifice
SKELETON_MASTER_TECH_PER_TICK: Final[float] = 0.15

# Ember Dominion (Demons) - Passive
HELLGATE_RESOURCE_PER_TICK: Final[int] = 5  # Per second, no workers
DEMONIC_AMPLIFIER_TECH_PER_TICK: Final[float] = 0.2

# ============================================================
# BUILDINGS
# ============================================================
BUILD_TIME_BASE: Final[float] = 5.0  # seconds
COMMAND_HALL_HP: Final[int] = 2000
BARRACKS_HP: Final[int] = 1000
RESOURCE_BUILDING_HP: Final[int] = 800
DEFENCE_TOWER_HP: Final[int] = 1200
DEFENCE_TOWER_RANGE: Final[float] = 15.0
DEFENCE_TOWER_DAMAGE: Final[int] = 25

# Building Costs (Generic)
COMMAND_HALL_COST: Final[dict] = {"primary": 0, "secondary": 0}  # Pre-placed
BARRACKS_COST: Final[dict] = {"primary": 150, "secondary": 50}
RESOURCE_BUILDING_COST: Final[dict] = {
    "primary": 100,
    "secondary": 0,
}  # Generic fallback
DEFENCE_TOWER_COST: Final[dict] = {"primary": 125, "secondary": 75}

# Faction-Specific Building Costs
MINE_COST: Final[dict] = {"primary": 100, "secondary": 0}
RUNE_CARVING_COST: Final[dict] = {"primary": 0, "secondary": 150}
FARM_COST: Final[dict] = {"primary": 80, "secondary": 0}
WEAVING_HUT_COST: Final[dict] = {"primary": 0, "secondary": 120}
DEMONIC_RUNE_ALTAR_COST: Final[dict] = {"primary": 120, "secondary": 0}
SKELETON_MASTER_COST: Final[dict] = {"primary": 0, "secondary": 180}
HELLGATE_COST: Final[dict] = {"primary": 150, "secondary": 0}
DEMONIC_AMPLIFIER_COST: Final[dict] = {"primary": 0, "secondary": 200}

# ============================================================
# UNITS
# ============================================================
UNIT_TICK_RATE: Final[float] = 0.1  # seconds between AI updates per unit
SQUAD_SIZE_MIN: Final[int] = 4
SQUAD_SIZE_MAX: Final[int] = 8
UNIT_ATTACK_RANGE: Final[float] = 3.0
UNIT_VISION_RANGE: Final[float] = 10.0

# Unit Stats
INFANTRY_HP: Final[int] = 100
INFANTRY_SPEED: Final[float] = 5.0
INFANTRY_DAMAGE: Final[int] = 15
INFANTRY_ATTACK_COOLDOWN: Final[float] = 1.0

ARCHER_HP: Final[int] = 75
ARCHER_SPEED: Final[float] = 4.5
ARCHER_DAMAGE: Final[int] = 20
ARCHER_ATTACK_RANGE: Final[float] = 8.0
ARCHER_ATTACK_COOLDOWN: Final[float] = 1.5

HEAVY_HP: Final[int] = 200
HEAVY_SPEED: Final[float] = 3.0
HEAVY_DAMAGE: Final[int] = 30
HEAVY_ATTACK_COOLDOWN: Final[float] = 2.0

# Unit Costs
INFANTRY_COST: Final[dict] = {"primary": 50, "secondary": 0}
ARCHER_COST: Final[dict] = {"primary": 60, "secondary": 20}
HEAVY_COST: Final[dict] = {"primary": 80, "secondary": 40}

# ============================================================
# HERO
# ============================================================
HERO_RESPAWN_TIME: Final[float] = 30.0  # seconds
HERO_KILLS_TO_WIN: Final[int] = 3
HERO_MAX_HP: Final[int] = 300
HERO_SPEED: Final[float] = 10.0
HERO_PRIMARY_ATTACK_DAMAGE: Final[int] = 40
HERO_CHARGED_ATTACK_DAMAGE: Final[int] = 80
HERO_CHARGED_ATTACK_WINDUP: Final[float] = 1.5
HERO_ATTACK_RANGE: Final[float] = 50.0  # raycast range
HERO_AURA_RADIUS: Final[float] = 8.0

# Ability Cooldowns
ABILITY_Q_COOLDOWN: Final[float] = 8.0
ABILITY_E_COOLDOWN: Final[float] = 12.0
ABILITY_R_COOLDOWN: Final[float] = 60.0  # Ultimate

# ============================================================
# COMMANDER AI
# ============================================================
COMMANDER_TICK_RATE: Final[float] = 3.0  # seconds between strategic decisions
THREAT_MAP_GRID_SIZE: Final[int] = 20  # NxN grid over the map
THREAT_INFLUENCE_RADIUS: Final[float] = 10.0  # Gaussian falloff radius
THREAT_BUILDING_WEIGHT: Final[float] = 2.0  # Buildings count more than units
THREAT_HERO_WEIGHT: Final[float] = 3.0  # Hero counts most

# ============================================================
# CAMERA
# ============================================================
RTS_CAMERA_HEIGHT: Final[float] = 40.0
RTS_CAMERA_MIN_HEIGHT: Final[float] = 15.0
RTS_CAMERA_MAX_HEIGHT: Final[float] = 100.0
RTS_CAMERA_SPEED: Final[float] = 50.0
RTS_CAMERA_ROTATION_SPEED: Final[float] = 20.0  # Degrees per scroll tick
RTS_CAMERA_MOUSE_ROTATION_SPEED: Final[float] = (
    40.0  # Mouse rotation sensitivity (reduced from 80)
)
RTS_CAMERA_ROTATION_DEADZONE: Final[float] = (
    0.001  # Minimum mouse velocity to trigger rotation
)
RTS_CAMERA_ZOOM_SPEED: Final[float] = 8.0  # Zoom speed with scroll wheel
RTS_CAMERA_MIN_PITCH: Final[float] = -89.0  # Looking almost straight down
RTS_CAMERA_MAX_PITCH: Final[float] = -10.0  # More horizontal view
RTS_EDGE_SCROLL_MARGIN: Final[float] = 0.05  # fraction of screen edge
FPS_MOUSE_SENSITIVITY: Final[float] = 30.0
FPS_CAMERA_HEIGHT: Final[float] = 1.8  # eye level from hero origin

# ============================================================
# FACTIONS
# ============================================================
FACTION_NAMES: Final[list] = [
    "Iron Conclave",  # Dwarves
    "Sylvan Court",  # Elves
    "Ashen Horde",  # Undead
    "Ember Dominion",  # Demons
]

# ============================================================
# PERFORMANCE
# ============================================================
TARGET_FPS: Final[int] = 60
MAX_UNITS_PER_FACTION: Final[int] = 100
PATHFINDING_BATCH_SIZE: Final[int] = 10  # units per frame to recalculate paths
