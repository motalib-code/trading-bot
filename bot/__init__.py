"""
Simplified Trading Bot - Binance Futures Testnet
A clean, production-ready trading bot with structured logging and error handling.
"""

__version__ = "1.0.0"
__author__ = "Trading Bot Team"

from bot.client import BinanceClient
from bot.orders import OrderManager
from bot.validators import InputValidator
from bot.logging_config import setup_logging

__all__ = [
    "BinanceClient",
    "OrderManager",
    "InputValidator",
    "setup_logging",
]
