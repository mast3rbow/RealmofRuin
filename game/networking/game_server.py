"""
Game Server - Authoritative server using Twisted
STUB: Full implementation to be completed
"""

from twisted.internet import reactor, protocol
from twisted.protocols.basic import LineReceiver
from loguru import logger
from game.networking.messages import (
    PlayerInputMsg,
    BuildingPlaceRequestMsg,
    GameStateUpdateMsg,
    deserialize_message,
    serialize_message,
)


class GameServerProtocol(LineReceiver):
    """
    Server protocol for handling client connections.
    Receives client inputs and broadcasts game state.
    """

    def __init__(self, factory):
        self.factory = factory
        self.player_id: str = None

    def connectionMade(self):
        """Called when client connects."""
        logger.info(f"Client connected: {self.transport.getPeer()}")
        self.factory.clients.append(self)
        # TODO: Send initial game state to client

    def connectionLost(self, reason):
        """Called when client disconnects."""
        logger.info(f"Client disconnected: {self.transport.getPeer()}")
        if self in self.factory.clients:
            self.factory.clients.remove(self)
        # TODO: Handle player disconnect (remove from match)

    def lineReceived(self, line: bytes):
        """Called when a message is received from client."""
        try:
            # TODO: Parse message type and deserialize
            # TODO: Validate input
            # TODO: Apply to game state
            # TODO: Broadcast state update
            logger.debug(f"Received: {line}")
        except Exception as e:
            logger.error(f"Error processing client message: {e}")

    def sendGameState(self, state: GameStateUpdateMsg):
        """Send game state to this client."""
        data = serialize_message(state)
        self.sendLine(data)


class GameServerFactory(protocol.Factory):
    """
    Factory for creating GameServerProtocol instances.
    Manages connected clients and game state.
    """

    def __init__(self):
        self.clients = []
        # TODO: Initialize game state
        logger.info("GameServerFactory initialized")

    def buildProtocol(self, addr):
        """Create protocol instance for new connection."""
        return GameServerProtocol(self)

    def broadcastGameState(self):
        """Broadcast current game state to all clients."""
        # TODO: Serialize game state
        # TODO: Send to all connected clients
        pass

    def tick(self):
        """Server game tick (20 Hz)."""
        # TODO: Update game simulation
        # TODO: Run AI
        # TODO: Process queued inputs
        # TODO: Broadcast state updates
        pass


def start_server(port: int = 9999):
    """
    Start the game server.

    Args:
        port: Port to listen on
    """
    factory = GameServerFactory()
    reactor.listenTCP(port, factory)

    logger.info(f"Game server listening on port {port}")

    # TODO: Schedule tick() at 20 Hz
    # from twisted.internet import task
    # tick_loop = task.LoopingCall(factory.tick)
    # tick_loop.start(0.05)  # 20 Hz

    reactor.run()


if __name__ == "__main__":
    import sys

    port = int(sys.argv[1]) if len(sys.argv) > 1 else 9999
    start_server(port)
