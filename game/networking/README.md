# Realm of Ruin - Networking Architecture

## Overview

The networking system uses **Twisted** for authoritative server architecture with client-side prediction and server reconciliation.

## Architecture

### Server (Authoritative)
- **Framework**: Twisted Protocol/Factory
- **Responsibilities**:
  - Simulate full game state (units, buildings, resources)
  - Validate all client commands
  - Broadcast state updates to all clients
  - Handle matchmaking and lobby
  - Anti-cheat validation

### Client
- **Framework**: Twisted Protocol
- **Responsibilities**:
  - Send player inputs to server (movement, building placement, hero actions)
  - Receive and apply state updates
  - Client-side prediction for local player
  - Interpolation for remote entities

## Message Protocol

All messages use **Pydantic v2** for serialization/validation.

See `messages.py` for full schema definitions.

### Client → Server Messages
- `PlayerInputMsg` - Hero movement/attack commands
- `BuildingPlaceRequestMsg` - Request to place building
- `AbilityUseMsg` - Hero ability activation

### Server → Client Messages
- `GameStateUpdateMsg` - Full state snapshot (periodic)
- `EntityUpdateMsg` - Individual entity updates (per-frame)
- `BuildingPlacedMsg` - Building placement confirmation
- `HeroDiedMsg` - Hero death notification
- `GameOverMsg` - Match end

## Implementation Status

⚠️ **STUB**: Full multiplayer is not yet implemented.

Current implementation:
- Message schemas defined
- Server/Client classes stubbed
- TODO comments indicate where sync logic goes

Future implementation:
- Client-side prediction for hero movement
- Server reconciliation for mispredicted moves
- Lag compensation for hit detection
- Delta compression for bandwidth optimization

## Testing

For now, the game runs entirely locally (single-player).

To test networking (future):
```bash
# Terminal 1: Start server
python -m game.networking.game_server --port 9999

# Terminal 2: Start client
python main.py --connect localhost:9999
```

## Performance Targets

- Server tick rate: 20 Hz (50ms)
- Client update rate: 60 Hz
- Max latency tolerance: 200ms
- Support: 2 players (1v1)

## Security Considerations

- All game logic runs on server
- Clients only send inputs, never state
- Server validates all actions (resources, tech, cooldowns)
- Rate limiting on client commands
