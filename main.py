"""
Realm of Ruin - Main Entry Point
"""

import argparse
import sys
from pathlib import Path
from loguru import logger
from dotenv import load_dotenv


def setup_logging(dev_mode: bool = False) -> None:
    """Configure loguru logging."""
    log_level = "DEBUG" if dev_mode else "INFO"

    # Remove default handler
    logger.remove()

    # Console handler
    logger.add(
        sys.stderr,
        format="<green>{time:HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan> - <level>{message}</level>",
        level=log_level,
        colorize=True,
    )

    # File handler
    log_dir = Path("logs")
    log_dir.mkdir(exist_ok=True)

    logger.add(
        log_dir / "realm_of_ruin_{time}.log",
        rotation="10 MB",
        retention="7 days",
        level=log_level,
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function} - {message}",
    )

    logger.info("Logging initialized")


def parse_args() -> argparse.Namespace:
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        description="Realm of Ruin - Fantasy RTS/FPS Hybrid"
    )

    parser.add_argument(
        "--dev",
        action="store_true",
        help="Enable developer mode (god mode, no fog of war, FPS counter)",
    )

    return parser.parse_args()


def main() -> None:
    """Main entry point."""
    # Load environment variables
    load_dotenv()

    # Parse arguments
    args = parse_args()

    # Setup logging
    setup_logging(dev_mode=args.dev)

    logger.info("=" * 60)
    logger.info("REALM OF RUIN - Fantasy RTS/FPS Hybrid")
    logger.info("=" * 60)
    logger.info("Python version: {}", sys.version)

    # Import game app (after logging is set up)
    from game.app import RealmOfRuinApp

    # Create and run application
    try:
        app = RealmOfRuinApp(dev_mode=args.dev)
        app.run()
    except KeyboardInterrupt:
        logger.info("Interrupted by user")
        sys.exit(0)
    except Exception as e:
        logger.exception("Fatal error: {}", e)
        sys.exit(1)


if __name__ == "__main__":
    main()
