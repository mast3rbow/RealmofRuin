cmake_minimum_required(VERSION 3.15)
project(RealmOfRuinExtensions)

# Set C++ standard
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Find Python
find_package(Python 3.11 COMPONENTS Interpreter Development REQUIRED)

# Find pybind11
find_package(pybind11 CONFIG REQUIRED)

# Output directory (parent directory, next to Python modules)
set(CMAKE_LIBRARY_OUTPUT_DIRECTORY ${CMAKE_CURRENT_SOURCE_DIR})
set(CMAKE_RUNTIME_OUTPUT_DIRECTORY ${CMAKE_CURRENT_SOURCE_DIR})

# ============================================================
# Pathfinding Extension
# ============================================================
pybind11_add_module(pathfinding_ext src/pathfinding_ext.cpp)

target_compile_definitions(pathfinding_ext PRIVATE VERSION_INFO="0.1.0")

# ============================================================
# Threat Map Extension
# ============================================================
pybind11_add_module(threat_map_ext src/threat_map_ext.cpp)

target_compile_definitions(threat_map_ext PRIVATE VERSION_INFO="0.1.0")

# ============================================================
# Unit AI Extension (Future)
# ============================================================
# pybind11_add_module(unit_ai_ext src/unit_ai_ext.cpp)
# target_compile_definitions(unit_ai_ext PRIVATE VERSION_INFO="0.1.0")

# ============================================================
# Installation (optional)
# ============================================================
install(TARGETS pathfinding_ext threat_map_ext
        LIBRARY DESTINATION ${CMAKE_CURRENT_SOURCE_DIR}
        RUNTIME DESTINATION ${CMAKE_CURRENT_SOURCE_DIR}
)
