"""
Pydantic Message Schemas for Client-Server Protocol
"""

from pydantic import BaseModel, Field
from typing import List, Tuple, Optional

# ============================================================
# Client → Server Messages
# ============================================================


class PlayerInputMsg(BaseModel):
    """Player input command (hero movement, looking)."""

    player_id: str
    timestamp: float
    movement_input: Tuple[float, float, float]  # (x, y, z) direction
    look_direction: Tuple[float, float]  # (yaw, pitch)
    action_flags: int  # Bitfield: attack=1, ability_q=2, ability_e=4, ability_r=8


class BuildingPlaceRequestMsg(BaseModel):
    """Request to place a building."""

    player_id: str
    faction_id: str
    building_type: str
    position: Tuple[float, float, float]
    timestamp: float


class AbilityUseMsg(BaseModel):
    """Hero ability activation."""

    player_id: str
    ability_slot: str  # 'q' | 'e' | 'r'
    target_position: Optional[Tuple[float, float, float]] = None
    timestamp: float


# ============================================================
# Server → Client Messages
# ============================================================


class EntityState(BaseModel):
    """State of a single entity."""

    entity_id: str
    entity_type: str  # 'unit' | 'building' | 'hero'
    position: Tuple[float, float, float]
    rotation: Tuple[float, float, float]
    hp: int
    max_hp: int


class GameStateUpdateMsg(BaseModel):
    """Full game state snapshot (sent periodically)."""

    timestamp: float
    match_phase: str
    entities: List[EntityState]
    resources: dict  # faction_id -> {primary, secondary}


class EntityUpdateMsg(BaseModel):
    """Individual entity update (per-frame)."""

    entity_id: str
    position: Tuple[float, float, float]
    rotation: Tuple[float, float, float]
    timestamp: float


class BuildingPlacedMsg(BaseModel):
    """Building placement confirmation."""

    faction_id: str
    building_type: str
    building_id: str
    position: Tuple[float, float, float]
    timestamp: float


class UnitSpawnedMsg(BaseModel):
    """Unit spawn notification."""

    faction_id: str
    unit_type: str
    unit_id: str
    position: Tuple[float, float, float]
    timestamp: float


class HeroPositionMsg(BaseModel):
    """Hero position update (high frequency)."""

    faction_id: str
    position: Tuple[float, float, float]
    rotation: Tuple[float, float, float]
    timestamp: float


class HeroDiedMsg(BaseModel):
    """Hero death notification."""

    faction_id: str
    killer_faction_id: str
    kill_count: int  # Total kills against this hero
    timestamp: float


class ResourceUpdateMsg(BaseModel):
    """Resource update notification."""

    faction_id: str
    primary: int
    secondary: int
    timestamp: float


class GameOverMsg(BaseModel):
    """Match end notification."""

    winning_faction_id: str
    reason: str  # 'command_hall_destroyed' | 'hero_kills' | 'surrender'
    match_duration: float
    timestamp: float


# ============================================================
# Helper Functions
# ============================================================


def serialize_message(msg: BaseModel) -> bytes:
    """Serialize Pydantic message to bytes."""
    return msg.model_dump_json().encode("utf-8")


def deserialize_message(msg_type: type[BaseModel], data: bytes) -> BaseModel:
    """Deserialize bytes to Pydantic message."""
    return msg_type.model_validate_json(data)
