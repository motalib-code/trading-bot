"""
Logging configuration for the trading bot.
Provides structured, timestamped logging to both console and file.
"""

import logging
import sys
from pathlib import Path


def setup_logging(log_file: str = "trading_bot.log", level: int = logging.INFO) -> logging.Logger:
    """
    Configure structured logging with timestamps for the trading bot.
    
    Args:
        log_file: Path to the log file (default: trading_bot.log)
        level: Logging level (default: logging.INFO)
    
    Returns:
        Configured logger instance
    """
    # Create logger
    logger = logging.getLogger("trading_bot")
    logger.setLevel(level)
    
    # Prevent duplicate handlers
    if logger.handlers:
        return logger
    
    # Create formatters
    detailed_formatter = logging.Formatter(
        fmt="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    
    # Console handler (INFO and above)
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(level)
    console_handler.setFormatter(detailed_formatter)
    
    # File handler (all levels)
    file_handler = logging.FileHandler(log_file, mode="a", encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(detailed_formatter)
    
    # Add handlers to logger
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)
    
    return logger


def get_logger() -> logging.Logger:
    """Get the configured logger instance."""
    return logging.getLogger("trading_bot")
