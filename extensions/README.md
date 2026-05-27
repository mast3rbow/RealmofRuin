# Realm of Ruin - C++ Extension Guide

## Overview

Three Python modules are designed with C++ extension interfaces for performance optimization:

1. **Pathfinding** (`game/world/nav_mesh.py` → `pathfinding_ext.cpp`)
2. **Threat Map** (`game/ai/commander_ai/threat_map.py` → `threat_map_ext.cpp`)
3. **Unit AI** (`game/ai/unit_ai/behaviour_tree.py` → `unit_ai_ext.cpp`)

## Prerequisites

- **CMake** 3.15+
- **Python 3.11+** with development headers
- **pybind11** 2.10+
- **C++17** compatible compiler (MSVC, GCC, Clang)

## Building Extensions

### Windows (MSVC)

```bash
cd extensions
mkdir build
cd build

cmake .. -G "Visual Studio 17 2022" -A x64
cmake --build . --config Release

# Copy built .pyd files to extensions/
copy Release\*.pyd ..
```

### Linux/macOS

```bash
cd extensions
mkdir build
cd build

cmake ..
make -j4

# Libraries are already output to extensions/
```

## Extension Interfaces

### 1. Pathfinding Extension

**Python Interface** (`game/world/nav_mesh.py`):
```python
class NavMesh:
    def __init__(self, width: int, height: int): ...
    def find_path(self, start: tuple, end: tuple) -> List[tuple]: ...
    def mark_blocked(self, x: int, z: int): ...
    def mark_passable(self, x: int, z: int): ...
```

**C++ Implementation** (`extensions/src/pathfinding_ext.cpp`):
- Use A* with binary heap priority queue
- Batch pathfinding requests for cache efficiency
- Target: 10+ simultaneous paths per frame

**Performance Goal**: 200+ units pathfinding at 60 FPS

### 2. Threat Map Extension

**Python Interface** (`game/ai/commander_ai/threat_map.py`):
```python
class ThreatMap:
    def __init__(self, grid_size: int, map_size: float): ...
    def update(self, units: List, buildings: List): ...
    def get_pressure_at(self, world_pos: Vec3, faction_id: str) -> float: ...
    def get_weakest_enemy_zone(self, faction_id: str) -> Vec3: ...
```

**C++ Implementation** (`extensions/src/threat_map_ext.cpp`):
- Gaussian influence grid with SIMD optimization
- Spatial hashing for entity → grid queries
- Target: < 5ms update for 200 units + 50 buildings

**Performance Goal**: 20x20 grid, 200+ entities, < 5ms

### 3. Unit AI Extension (Future)

**Python Interface** (`game/ai/unit_ai/behaviour_tree.py`):
```python
class UnitBehaviourTree:
    def __init__(self, unit_type: str): ...
    def run(self, unit: Unit, world_state: dict) -> str: ...
```

**C++ Implementation**: Behavior tree evaluator with blackboard

**Performance Goal**: 200+ units with unique trees, < 1ms per unit

## Development Workflow

1. **Profile Python version** to identify bottlenecks
2. **Implement C++ version** matching Python interface exactly
3. **Test with Python fallback** to ensure correctness
4. **Benchmark** C++ vs Python performance
5. **Optimize** based on profiling data

## Debugging

Enable debug logging in C++ extensions:

```cpp
#define PYBIND11_DEBUG
```

Python will automatically fall back to pure Python if C++ extension fails to load.

Check extension loading in logs:
```
INFO: Using C++ pathfinding extension
INFO: Using Python threat map (install C++ extension for better performance)
```

## Contributing

When adding new C++ extensions:

1. Define Python interface first
2. Add try/except import in Python module
3. Document interface contract in docstrings
4. Add pybind11 bindings in `extensions/src/`
5. Update `CMakeLists.txt`
6. Add performance benchmarks in `tests/`

## Performance Targets Summary

| Module | Target | Metric |
|--------|--------|--------|
| Pathfinding | 10+ paths/frame | 200 units @ 60 FPS |
| Threat Map | < 5ms update | 200 units + 50 buildings |
| Unit AI | < 1ms/unit | 200 units @ 60 FPS |

## References

- [pybind11 documentation](https://pybind11.readthedocs.io/)
- [CMake documentation](https://cmake.org/documentation/)
- Python C API: Use pybind11 instead for safety
