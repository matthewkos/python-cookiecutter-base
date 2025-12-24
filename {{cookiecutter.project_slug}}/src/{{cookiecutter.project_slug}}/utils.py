"""Utility helpers for the package.

This module provides a small example function used by tests and documentation.
"""

from structlog import get_logger

logger = get_logger()


def greet(name: str) -> str:
    """Return a greeting for ``name`` and log the event.

    Args:
        name: The person's name.

    Returns:
        A greeting string in the form "Hello, {name}!".
    """
    message = f"Hello, {name}!"
    logger.info("greet", name=name, message=message)
    return message

