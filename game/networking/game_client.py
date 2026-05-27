"""
Game Client - Client connection and state sync
STUB: Full implementation to be completed
"""

from twisted.internet import reactor, protocol
from twisted.protocols.basic import LineReceiver
from loguru import logger
from game.networking.messages import (
    PlayerInputMsg,
    GameStateUpdateMsg,
    deserialize_message,
    serialize_message,
)


class GameClientProtocol(LineReceiver):
    """
    Client protocol for connecting to game server.
    Sends player inputs and receives game state updates.
    """

    def __init__(self, factory):
        self.factory = factory

    def connectionMade(self):
        """Called when connected to server."""
        logger.info(f"Connected to server: {self.transport.getPeer()}")
        self.factory.on_connected(self)
        # TODO: Send authentication/join request

    def connectionLost(self, reason):
        """Called when disconnected from server."""
        logger.info(f"Disconnected from server: {reason}")
        self.factory.on_disconnected()

    def lineReceived(self, line: bytes):
        """Called when a message is received from server."""
        try:
            # TODO: Parse message type
            # TODO: Deserialize and apply to local game state
            logger.debug(f"Received from server: {line}")
            self.factory.on_message_received(line)
        except Exception as e:
            logger.error(f"Error processing server message: {e}")

    def sendPlayerInput(self, input_msg: PlayerInputMsg):
        """Send player input to server."""
        data = serialize_message(input_msg)
        self.sendLine(data)


class GameClientFactory(protocol.ClientFactory):
    """
    Factory for creating GameClientProtocol instances.
    Manages server connection.
    """

    def __init__(self):
        self.protocol_instance = None
        self.is_connected = False
        logger.info("GameClientFactory initialized")

    def buildProtocol(self, addr):
        """Create protocol instance for server connection."""
        proto = GameClientProtocol(self)
        self.protocol_instance = proto
        return proto

    def on_connected(self, protocol_instance):
        """Called when successfully connected to server."""
        self.is_connected = True
        logger.info("Successfully connected to game server")

    def on_disconnected(self):
        """Called when disconnected from server."""
        self.is_connected = False
        logger.warning("Disconnected from game server")

    def on_message_received(self, data: bytes):
        """Called when message received from server."""
        # TODO: Parse and route to appropriate handler
        pass

    def send_player_input(self, input_msg: PlayerInputMsg):
        """Send player input to server."""
        if self.is_connected and self.protocol_instance:
            self.protocol_instance.sendPlayerInput(input_msg)

    def clientConnectionFailed(self, connector, reason):
        """Called when connection fails."""
        logger.error(f"Connection to server failed: {reason}")
        reactor.stop()

    def clientConnectionLost(self, connector, reason):
        """Called when connection is lost."""
        logger.warning(f"Connection to server lost: {reason}")


def connect_to_server(host: str = "localhost", port: int = 9999):
    """
    Connect to game server.

    Args:
        host: Server hostname/IP
        port: Server port

    Returns:
        GameClientFactory instance
    """
    factory = GameClientFactory()
    reactor.connectTCP(host, port, factory)

    logger.info(f"Connecting to server at {host}:{port}")

    return factory


if __name__ == "__main__":
    import sys

    host = sys.argv[1] if len(sys.argv) > 1 else "localhost"
    port = int(sys.argv[2]) if len(sys.argv) > 2 else 9999

    factory = connect_to_server(host, port)
    reactor.run()
