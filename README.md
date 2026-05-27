# Realm of Ruin

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Ursina 6.0+](https://img.shields.io/badge/ursina-6.0+-orange.svg)](https://www.ursinaengine.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**Realm of Ruin** is a fantasy RTS/FPS hybrid game where you command armies from an overhead strategy view and seamlessly switch to first-person mode to control your hero on the battlefield. Built with Python and Ursina Engine, featuring a 3-layer AI system and designed for C++ extension optimization.

![Screenshot Placeholder](docs/screenshot.png)

## Features

### Dual Camera Modes
- **RTS Mode**: Overhead strategy camera (WASD pan, scroll zoom, edge scrolling)
- **FPS Mode**: First-person hero control (WASD movement, mouse look, abilities)
- **Seamless Toggle**: Press `F` to switch between modes instantly

### 3-Layer AI System
1. **Unit AI**: Behavior tree-based autonomous unit control (attack, kite, retreat, patrol)
2. **Squad AI**: Tactical formation management for 4-8 unit groups
3. **Commander AI**: Faction-level strategic decision making using threat map analysis

### Four Unique Factions
- **Iron Conclave (Dwarves)**: +25% building HP, +50% tower range, -10% unit speed
- **Sylvan Court (Elves)**: +20% unit speed, +30% archer damage/range, -20% building HP
- **Ashen Horde (Undead)**: -30% unit cost, death explosions, -15% unit HP
- **Ember Dominion (Demons)**: Fire DoT, fear aura, +20% unit cost

### Game Systems
- **Building System**: Command halls, barracks, resource buildings, defense towers
- **Unit System**: Infantry, archers, heavy units with unique behaviors
- **Hero System**: Respawning hero with 3 abilities (Q/E/R), auras, and customizable fitouts
- **Resource Economy**: Dual-resource system (primary/secondary)
- **Win Conditions**: Destroy enemy command hall OR achieve 3 hero kills

### Performance Optimization
- **C++ Extension Interfaces**: Pathfinding, threat map, and unit AI designed for C++ swap-in
- **Targets**: 200+ units @ 60 FPS with optimized pathfinding and influence calculations

## Screenshots

*Coming soon*

## Installation

### Prerequisites
- Python 3.11 or higher
- Git

### Setup

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/RealmofRuin.git
cd RealmofRuin
```

2. **Create virtual environment**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/macOS
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run the game**
```bash
python main.py
```

### Optional: Build C++ Extensions

For better performance, build the C++ extensions:

```bash
cd extensions
mkdir build
cd build

# Windows
cmake .. -G "Visual Studio 17 2022" -A x64
cmake --build . --config Release
copy Release\*.pyd ..

# Linux/macOS
cmake ..
make -j4
```

See [`extensions/README.md`](extensions/README.md) for detailed instructions.

## Usage

### Controls

#### RTS Mode
- **WASD** - Pan camera
- **Mouse Wheel** - Zoom in/out
- **Mouse Edge Scrolling** - Pan camera (5% screen margin)
- **Middle Mouse Drag** - Pan camera
- **F** - Switch to FPS mode (control hero)
- **B** - Toggle build menu

#### FPS Mode
- **WASD** - Move hero
- **Mouse** - Look around (locked cursor)
- **Left Click** - Primary attack (40 damage)
- **Right Click (Hold)** - Charged attack (80 damage, 1.5s windup)
- **Q** - Ability 1
- **E** - Ability 2
- **R** - Ability 3
- **F** - Return to RTS mode

### Command Line Options

```bash
# Development mode (verbose logging)
python main.py --dev

# Connect to multiplayer server (future)
python main.py --connect localhost:9999
```

## Architecture

### Project Structure

```
RealmofRuin/
├── main.py                    # Entry point
├── requirements.txt           # Python dependencies
├── .env.example              # Environment variables template
├── game/
│   ├── constants.py          # All game balance constants
│   ├── game_state.py         # Global match state (singleton)
│   ├── app.py                # Ursina application initialization
│   ├── camera/               # Camera system
│   │   ├── camera_controller.py  # Mode switching (F key)
│   │   ├── rts_camera.py         # Overhead strategy camera
│   │   └── fps_camera.py         # First-person camera
│   ├── world/                # Terrain and navigation
│   │   ├── terrain.py            # Flat plane with NavMesh
│   │   └── nav_mesh.py           # Pathfinding (C++ swap interface)
│   ├── factions/             # Faction definitions
│   │   ├── iron_conclave.py      # Dwarves
│   │   ├── sylvan_court.py       # Elves
│   │   ├── ashen_horde.py        # Undead
│   │   └── ember_dominion.py     # Demons
│   ├── buildings/            # Building system
│   │   ├── building.py           # Base class
│   │   ├── building_manager.py   # Placement validation
│   │   ├── command_hall.py       # Main base
│   │   ├── barracks.py           # Unit training
│   │   ├── resource_building.py  # Resource generation
│   │   └── defence_tower.py      # Auto-attack tower
│   ├── units/                # Unit system
│   │   ├── unit.py               # Base autonomous unit
│   │   ├── unit_manager.py       # Unit lifecycle
│   │   ├── infantry.py           # Melee unit
│   │   ├── archer.py             # Ranged unit (kiting)
│   │   └── heavy.py              # Tank unit
│   ├── hero/                 # Hero system
│   │   ├── hero.py               # Player-controlled hero
│   │   ├── hero_controller.py    # FPS input handler
│   │   ├── fitout.py             # Hero loadout system
│   │   └── abilities.py          # Hero abilities (Q/E/R)
│   ├── ai/                   # 3-Layer AI system
│   │   ├── unit_ai/              # Layer 1: Individual unit behaviors
│   │   │   ├── behaviour_tree.py     # C++ swap interface
│   │   │   └── unit_behaviours.py    # py_trees leaf nodes
│   │   ├── squad_ai/             # Layer 2: Tactical squad control
│   │   │   ├── squad.py              # Squad coordination
│   │   │   └── formation.py          # Steering behaviors
│   │   └── commander_ai/         # Layer 3: Strategic decisions
│   │       ├── commander.py          # Faction AI (3s tick)
│   │       └── threat_map.py         # C++ swap interface (20x20 grid)
│   ├── hud/                  # User interface
│   │   ├── hud_manager.py        # Mode switching
│   │   ├── rts_hud.py            # RTS overlay
│   │   ├── fps_hud.py            # FPS overlay
│   │   └── build_menu.py         # Building selection
│   └── networking/           # Multiplayer (stub)
│       ├── README.md             # Architecture notes
│       ├── game_server.py        # Twisted server (stub)
│       ├── game_client.py        # Client connection (stub)
│       └── messages.py           # Pydantic message schemas
├── extensions/               # C++ Performance Extensions
│   ├── README.md             # Build instructions
│   ├── CMakeLists.txt        # CMake configuration
│   └── src/
│       ├── pathfinding_ext.cpp   # A* pathfinding
│       └── threat_map_ext.cpp    # Gaussian influence grid
├── tests/                    # Unit tests
│   ├── test_game_state.py
│   ├── test_building_manager.py
│   ├── test_unit_ai.py
│   └── test_threat_map.py
└── docs/
    └── GDD.pdf              # Game Design Document (placeholder)
```

### Key Design Patterns

- **Singleton**: GameState (global match state)
- **Entity-Component**: Ursina Entity-based architecture
- **Behavior Trees**: py_trees for unit AI
- **C++ Swap Interface**: Try/except ImportError pattern for performance extensions
- **Authoritative Server**: Twisted-based multiplayer (future)

### C++ Extension Swap Pattern

Performance-critical systems are implemented in pure Python with C++ swap interfaces:

```python
try:
    from extensions import pathfinding_ext as nav_mesh_impl
    logger.info("Using C++ pathfinding extension")
except ImportError:
    import game.world.nav_mesh_python as nav_mesh_impl
    logger.info("Using Python pathfinding (slower)")

NavMesh = nav_mesh_impl.NavMesh
```

This allows:
- Development in pure Python
- Incremental optimization with C++ extensions
- Graceful fallback if extensions aren't built

## Testing

Run the test suite:

```bash
# All tests
pytest tests/ -v

# Specific test file
pytest tests/test_game_state.py -v

# With coverage
pytest tests/ --cov=game --cov-report=html
```

## Development

### Coding Standards

- **Type Hints**: Required on all function signatures
- **Docstrings**: Required on all classes and public methods
- **No Magic Numbers**: All values in `game/constants.py`
- **Logging**: Use `loguru` for structured logging
- **Line Length**: 120 characters max

### Adding a New Unit Type

1. Create unit class in `game/units/` inheriting from `Unit`
2. Add stats to `game/constants.py`
3. Create behavior tree in `game/ai/unit_ai/behaviour_tree.py`
4. Register in `game/units/unit_manager.py`

### Adding a New Faction

1. Create faction file in `game/factions/` inheriting from `Faction`
2. Define unique traits (modifiers, passive abilities)
3. Add faction color and icon constants
4. Test with `pytest tests/test_factions.py`

## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Follow coding standards (type hints, docstrings, constants)
4. Add tests for new features
5. Run tests (`pytest tests/`)
6. Commit changes (`git commit -m 'Add amazing feature'`)
7. Push to branch (`git push origin feature/amazing-feature`)
8. Open a Pull Request

## Roadmap

- [x] Core game loop and camera system
- [x] Building and unit systems
- [x] 3-layer AI system
- [x] Hero control and abilities
- [ ] Complete C++ extensions (pathfinding, threat map)
- [ ] Multiplayer networking (Twisted)
- [ ] Map editor
- [ ] Campaign mode
- [ ] More factions and units
- [ ] Particle effects and audio
- [ ] Steam integration

## Performance Targets

| System | Current (Python) | Target (C++) | Status |
|--------|-----------------|--------------|--------|
| Pathfinding | 50 units @ 30 FPS | 200 units @ 60 FPS | ⏳ Stub |
| Threat Map | 100 entities, 10ms | 200 entities, <5ms | ⏳ Stub |
| Unit AI | 100 units @ 30 FPS | 200 units @ 60 FPS | ⏳ Stub |

## Documentation

- [Game Design Document](docs/GDD.pdf) - Full design specification
- [C++ Extensions Guide](extensions/README.md) - Build and optimization guide
- [Networking Architecture](game/networking/README.md) - Multiplayer design

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- **Ursina Engine** - Simple Python game engine
- **py_trees** - Behavior tree library
- **pybind11** - C++ Python bindings
- **Twisted** - Networking framework

## Contact

- **Author**: Your Name
- **Project Link**: https://github.com/yourusername/RealmofRuin
- **Discord**: Coming soon

---

**Made with ❤️ and Python**
