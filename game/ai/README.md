# Realm of Ruin - AI Architecture

## 3-Layer AI System

The AI is designed with three hierarchical layers:

### 1. Unit AI (Tactical Layer)
- **Technology**: py_trees behavior trees
- **Frequency**: Every 0.1 seconds per unit
- **Responsibilities**:
  - Individual combat decisions (attack, retreat, take cover)
  - Movement to waypoints assigned by Squad AI
  - Target selection within vision range
  - Self-preservation (retreat when low HP)

**C++ Swap Plan**: The `BehaviourTree.run()` method is the interface contract. Replace with a C++ BT evaluator that reads the same tree structure and outputs action strings. Expected performance: 200+ units at 60fps.

### 2. Squad AI (Operational Layer)
- **Technology**: Formation steering behaviors + state machine
- **Frequency**: Continuous (formation updates) + event-driven (orders)
- **Responsibilities**:
  - Assign waypoints to squad members
  - Maintain formation (line, wedge, circle)
  - Coordinated tactics (focus fire, flank, hold chokepoint)
  - Squad-level retreat decisions

### 3. Commander AI (Strategic Layer)
- **Technology**: Threat map + utility-based decision making
- **Frequency**: Every 3 seconds
- **Responsibilities**:
  - Analyze threat map to identify weak/strong zones
  - Order squads to push, defend, expand, or recall
  - Resource allocation decisions
  - Build order execution

**C++ Swap Plan**: The `ThreatMap.update()` and `get_pressure_at()` methods are interface contracts. The threat map uses Gaussian influence falloff over a 20x20 grid - this is computationally expensive in Python but trivial in C++.

## C++ Extension Interfaces

Three modules designed for C++ replacement:

1. **`nav_mesh.py`** → `pathfinding_ext.cpp`
   - Interface: `find_path(start, end) -> List[waypoints]`
   - Algorithm: A* with batch processing
   - Target: 10+ simultaneous pathfinding queries per frame

2. **`threat_map.py`** → `threat_map_ext.cpp`
   - Interface: `update(units, buildings)` + `get_pressure_at(pos)`
   - Algorithm: Gaussian influence grid
   - Target: 200+ units + 50 buildings, 20x20 grid, <5ms

3. **`behaviour_tree.py`** → `unit_ai_ext.cpp`
   - Interface: `run(unit, world_state) -> action_string`
   - Algorithm: BT evaluation with blackboard
   - Target: 200+ units with unique trees, <1ms per unit

## Usage Notes

- Python implementations are fully functional for prototyping
- C++ extensions are drop-in replacements via try/except import
- All three layers can run in Python or C++ independently
- Profiling should guide which extensions to build first

## Future Enhancements

- Machine learning opponent modeling
- Dynamic difficulty adjustment
- Emergent squad tactics via reinforcement learning
