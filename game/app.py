"""
Ursina App Initialization and Configuration
"""

from ursina import Ursina, window, Vec3, color, Entity, time
from loguru import logger
from game.constants import MAP_SIZE
from game.game_state import get_game_state
from game.camera.camera_controller import CameraController
from game.world.terrain import Terrain
from game.hud.hud_manager import HUDManager
from game.textures import get_texture
from game.buildings.command_hall import CommandHall
from game.buildings.barracks import Barracks
from game.buildings.defence_tower import DefenceTower
from game.buildings.iron_conclave_buildings import DwarfMine, RuneCarvingHall
from game.buildings.sylvan_court_buildings import ElfFarm, WeavingHut
from game.buildings.ashen_horde_buildings import DemonicRuneAltar, SkeletonMaster
from game.buildings.ember_dominion_buildings import Hellgate, DemonicAmplifier
import sys


class RealmOfRuinApp:
    """Main Ursina application class."""

    def __init__(self, dev_mode: bool = False):
        self.dev_mode = dev_mode

        # Initialize Ursina
        self.app = Ursina(
            title="Realm of Ruin",
            borderless=False,
            fullscreen=False,
            size=(1280, 720),
            vsync=True,
            show_ursina_splash=False,
        )

        window.fps_counter.enabled = dev_mode
        window.exit_button.visible = False
        window.color = color.rgb(135, 206, 235)  # Sky blue

        # Game state
        self.game_state = get_game_state()
        # Register factions
        self.game_state.register_faction("player_blue")
        self.game_state.register_faction("ai_red")

        # Initialize systems
        self._initialize_world()
        self._initialize_camera()
        self._initialize_hud()
        self._initialize_placeholder_entities()

        logger.info("RealmOfRuinApp initialized")
        logger.info(f"Dev mode: {dev_mode}")
        logger.info("Controls: WASD pan, Mouse wheel zoom, F toggle FPS mode")

    def _initialize_world(self) -> None:
        """Initialize the game world."""
        self.terrain = Terrain(size=MAP_SIZE)
        logger.info("Terrain initialized")

    def _initialize_camera(self) -> None:
        """Initialize camera system."""
        # Create hero placeholder for blue team (player-controlled)
        self.hero_blue = Entity(
            model="cube",
            color=color.cyan,
            scale=(1.5, 2.5, 1.5),
            position=Vec3(-80, 1.25, -85),  # Near blue base
            collider="box",
        )

        # Create hero placeholder for red team (AI-controlled)
        self.hero_red = Entity(
            model="cube",
            color=color.orange,
            scale=(1.5, 2.5, 1.5),
            position=Vec3(80, 1.25, 85),  # Near red base
            collider="box",
        )

        # Camera controller controls blue hero by default
        self.camera_controller = CameraController(hero=self.hero_blue)
        logger.info("Camera controller initialized with blue hero")

    def _initialize_hud(self) -> None:
        """Initialize HUD system."""
        # Player starts as Iron Conclave (Dwarves) - can be made configurable later
        player_faction_type = "iron_conclave"
        self.hud_manager = HUDManager(player_faction_type=player_faction_type)
        logger.info(f"HUD manager initialized for {player_faction_type}")

    def _initialize_placeholder_entities(self) -> None:
        """Create placeholder entities for demo."""
        # Command Halls with custom models
        self.command_hall_1 = CommandHall(
            faction_id="player_blue",
            position=Vec3(-80, 2.5, -80),
        )

        self.command_hall_2 = CommandHall(
            faction_id="ai_red",
            position=Vec3(80, 2.5, 80),
        )

        # === BLUE TEAM BUILDINGS (Iron Conclave) ===
        
        # Barracks (left of command hall)
        self.blue_barracks = Barracks(
            faction_id="player_blue",
            position=Vec3(-95, 2, -80),
        )
        self.blue_barracks.is_constructed = True
        self.blue_barracks.construction_progress = 1.0
        
        # Defence Tower (behind command hall)
        self.blue_tower = DefenceTower(
            faction_id="player_blue",
            position=Vec3(-80, 3, -95),
        )
        self.blue_tower.is_constructed = True
        self.blue_tower.construction_progress = 1.0
        
        # Dwarf Mine (right of command hall)
        self.blue_mine = DwarfMine(
            faction_id="player_blue",
            position=Vec3(-65, 1.5, -80),
            command_hall=self.command_hall_1,
        )
        self.blue_mine.is_constructed = True
        self.blue_mine.construction_progress = 1.0
        self.blue_mine.on_construction_complete()
        
        # Rune Carving Hall (in front of command hall)
        self.blue_rune_hall = RuneCarvingHall(
            faction_id="player_blue",
            position=Vec3(-80, 2.5, -65),
        )
        self.blue_rune_hall.is_constructed = True
        self.blue_rune_hall.construction_progress = 1.0
        
        # === RED TEAM BUILDINGS (Sylvan Court) ===
        
        # Barracks (right of command hall)
        self.red_barracks = Barracks(
            faction_id="ai_red",
            position=Vec3(95, 2, 80),
        )
        self.red_barracks.is_constructed = True
        self.red_barracks.construction_progress = 1.0
        
        # Defence Tower (behind command hall)
        self.red_tower = DefenceTower(
            faction_id="ai_red",
            position=Vec3(80, 3, 95),
        )
        self.red_tower.is_constructed = True
        self.red_tower.construction_progress = 1.0
        
        # Elf Farm (left of command hall)
        self.red_farm = ElfFarm(
            faction_id="ai_red",
            position=Vec3(65, 1.0, 80),
            command_hall=self.command_hall_2,
        )
        self.red_farm.is_constructed = True
        self.red_farm.construction_progress = 1.0
        self.red_farm.on_construction_complete()
        
        # Weaving Hut (in front of command hall)
        self.red_weaving_hut = WeavingHut(
            faction_id="ai_red",
            position=Vec3(80, 2, 65),
        )
        self.red_weaving_hut.is_constructed = True
        self.red_weaving_hut.construction_progress = 1.0
        
        # === UNDEAD BUILDINGS (Ashen Horde) - Around blue base for testing ===
        
        # Demonic Rune Altar (diagonal left-front from blue command)
        self.demonic_altar = DemonicRuneAltar(
            faction_id="player_blue",
            position=Vec3(-95, 2.5, -65),
            command_hall=self.command_hall_1,
        )
        self.demonic_altar.is_constructed = True
        self.demonic_altar.construction_progress = 1.0
        self.demonic_altar.on_construction_complete()
        
        # Skeleton Master (diagonal left-back from blue command)
        self.skeleton_master = SkeletonMaster(
            faction_id="player_blue",
            position=Vec3(-95, 3, -95),
        )
        self.skeleton_master.is_constructed = True
        self.skeleton_master.construction_progress = 1.0
        
        # === DEMON BUILDINGS (Ember Dominion) - Around blue base for testing ===
        
        # Hellgate (diagonal right-back from blue command)
        self.hellgate = Hellgate(
            faction_id="player_blue",
            position=Vec3(-65, 3, -95),
        )
        self.hellgate.is_constructed = True
        self.hellgate.construction_progress = 1.0
        
        # Demonic Amplifier (diagonal right-front from blue command)
        self.demonic_amplifier = DemonicAmplifier(
            faction_id="player_blue",
            position=Vec3(-65, 3.5, -65),
        )
        self.demonic_amplifier.is_constructed = True
        self.demonic_amplifier.construction_progress = 1.0

        # Example blue units (friendly) - spheres
        for i in range(5):
            Entity(
                model="sphere",
                color=color.blue,
                scale=0.8,
                position=Vec3(-75 + i * 2, 0.4, -75),
            )

        # Example red units (enemy) - spheres
        for i in range(5):
            Entity(
                model="sphere",
                color=color.red,
                scale=0.8,
                position=Vec3(75 + i * 2, 0.4, 75),
            )

        logger.info("Placeholder entities created")
        logger.info("All 11 building types spawned around command halls for testing")
        logger.info("Blue base: Command, Barracks, Tower, Mine, Rune Hall + Undead & Demon buildings")
        logger.info("Red base: Command, Barracks, Tower, Farm, Weaving Hut")

    def run(self) -> None:
        """Start the game loop."""
        logger.info("Starting game loop")
        logger.info("Press WASD to move camera, scroll to zoom, F for FPS mode")

        # Create an Entity to handle updates (Ursina way)
        class GameUpdater(Entity):
            def __init__(self, app_ref):
                super().__init__()
                self.app_ref = app_ref
                logger.debug("GameUpdater entity created")

            def update(self):
                """Called every frame by Ursina."""
                dt = time.dt
                self.app_ref.camera_controller.update(dt)
                self.app_ref.game_state.update(dt)
                self.app_ref.hud_manager.update(self.app_ref.game_state)

            def input(self, key):
                """Called when keys are pressed."""
                self.app_ref.camera_controller.handle_input(key)

        # Create updater entity
        self.updater = GameUpdater(self)

        # Run Ursina
        self.app.run()

    def shutdown(self) -> None:
        """Clean shutdown."""
        logger.info("Shutting down")
        sys.exit(0)


def main() -> None:
    """Main entry point."""
    app = RealmOfRuinApp()
    app.run()


if __name__ == "__main__":
    main()
