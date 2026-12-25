"""Central logging configuration for UCore."""

import logging
from pathlib import Path


def configure_logging(level: str = "INFO", debug: bool = False) -> logging.Logger:
    logger = logging.getLogger("uai")
    logger.setLevel(logging.DEBUG if debug else getattr(logging, level.upper(), logging.INFO))
    if logger.handlers:
        return logger

    Path("logs").mkdir(exist_ok=True)
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )
    file_handler = logging.FileHandler("logs/uai.log", encoding="utf-8")
    file_handler.setFormatter(formatter)
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    logger.propagate = False
    return logger
