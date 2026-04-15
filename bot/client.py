"""
Binance Futures Testnet client wrapper.
Handles all API interactions with structured error handling and logging.
"""

import os
from typing import Any, Dict, Optional
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException, BinanceOrderUnknownSymbolException
import requests

from bot.logging_config import get_logger


class BinanceClient:
    """
    Wrapper for Binance Futures Testnet client.
    All API calls are routed through this layer for consistency and error handling.
    """
    
    def __init__(self, api_key: str, api_secret: str, testnet: bool = True):
        """
        Initialize Binance Futures client.
        
        Args:
            api_key: Binance API key
            api_secret: Binance API secret
            testnet: Use testnet (True) or mainnet (False)
        """
        self.logger = get_logger()
        self.api_key = api_key
        self.api_secret = api_secret
        self.testnet = testnet
        
        # Initialize Binance client
        self.client = Client(
            api_key=api_key,
            api_secret=api_secret,
            testnet=testnet
        )
        
        self.logger.info(f"Binance Futures client initialized (testnet={testnet})")
    
    def create_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None,
        time_in_force: str = "GTC"
    ) -> Dict[str, Any]:
        """
        Create a futures order on Binance Testnet.
        
        Args:
            symbol: Trading symbol (e.g., BTCUSDT)
            side: Order side (BUY or SELL)
            order_type: Order type (MARKET or LIMIT)
            quantity: Order quantity
            price: Order price (required for LIMIT orders)
            time_in_force: Time in force (default: GTC for LIMIT orders)
        
        Returns:
            Order response dictionary
        
        Raises:
            BinanceAPIException: If API returns an error
            ConnectionError: If network connection fails
            ValueError: If parameters are invalid
        """
        try:
            # Log request details (without using secret)
            self.logger.info(
                f"Creating {order_type} order - Symbol: {symbol}, Side: {side}, Qty: {quantity}, Price: {price}"
            )
            
            # Prepare order parameters
            order_params = {
                "symbol": symbol.upper(),
                "side": side.upper(),
                "type": order_type.upper(),
                "quantity": quantity,
            }
            
            # Add price and timeInForce for LIMIT orders
            if order_type.upper() == "LIMIT":
                if price is None:
                    raise ValueError("Price is required for LIMIT orders")
                order_params["price"] = price
                order_params["timeInForce"] = time_in_force
            
            # Create the order
            response = self.client.futures_create_order(**order_params)
            
            # Log successful response
            self.logger.info(f"Order created successfully - Response: {response}")
            
            return response
        
        except BinanceAPIException as e:
            error_msg = f"Binance API Error: {e.status_code} - {e.message}"
            self.logger.error(error_msg)
            raise
        
        except BinanceOrderException as e:
            error_msg = f"Binance Order Error: {e}"
            self.logger.error(error_msg)
            raise ValueError(error_msg)
        
        except BinanceOrderUnknownSymbolException as e:
            error_msg = f"Unknown symbol: {e}"
            self.logger.error(error_msg)
            raise ValueError(error_msg)
        
        except requests.exceptions.ConnectionError as e:
            error_msg = f"Network connection error: {e}"
            self.logger.error(error_msg)
            raise ConnectionError(error_msg)
        
        except Exception as e:
            error_msg = f"Unexpected error creating order: {e}"
            self.logger.error(error_msg)
            raise
    
    def get_account_info(self) -> Dict[str, Any]:
        """
        Get account information from Binance Futures.
        
        Returns:
            Account information dictionary
        """
        try:
            account = self.client.futures_account()
            self.logger.info(f"Account info retrieved - Available balance: {account.get('totalWalletBalance', 'N/A')} USDT")
            return account
        except Exception as e:
            self.logger.error(f"Error fetching account info: {e}")
            raise
    
    def get_order_status(self, symbol: str, order_id: int) -> Dict[str, Any]:
        """
        Get order status from Binance Futures.
        
        Args:
            symbol: Trading symbol
            order_id: Order ID
        
        Returns:
            Order details dictionary
        """
        try:
            order = self.client.futures_get_order(symbol=symbol, orderId=order_id)
            self.logger.info(f"Order status retrieved - OrderID: {order_id}, Status: {order.get('status')}")
            return order
        except Exception as e:
            self.logger.error(f"Error fetching order status: {e}")
            raise
