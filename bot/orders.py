"""
Order placement and management logic.
Handles order creation workflow and response formatting.
"""

from typing import Any, Dict, Optional, Tuple
from bot.client import BinanceClient
from bot.validators import InputValidator
from bot.logging_config import get_logger


class OrderManager:
    """
    Manages order placement and provides clean output formatting.
    """
    
    def __init__(self, client: BinanceClient):
        """
        Initialize OrderManager with a BinanceClient instance.
        
        Args:
            client: BinanceClient instance
        """
        self.client = client
        self.logger = get_logger()
    
    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None
    ) -> Tuple[bool, Dict[str, Any], str]:
        """
        Place an order on Binance Futures Testnet.
        
        Args:
            symbol: Trading symbol (e.g., BTCUSDT)
            side: Order side (BUY or SELL)
            order_type: Order type (MARKET or LIMIT)
            quantity: Order quantity
            price: Order price (required for LIMIT)
        
        Returns:
            Tuple of (success, response_dict, message)
        """
        # Validate inputs
        is_valid, error_msg = InputValidator.validate_all(
            symbol, side, order_type, quantity, price
        )
        
        if not is_valid:
            self.logger.error(f"Validation failed: {error_msg}")
            return False, {}, error_msg
        
        try:
            # Create order via client
            response = self.client.create_order(
                symbol=symbol,
                side=side,
                order_type=order_type,
                quantity=quantity,
                price=price,
                time_in_force="GTC" if order_type.upper() == "LIMIT" else None
            )
            
            success_msg = f"Order placed successfully!"
            return True, response, success_msg
        
        except ValueError as e:
            error_msg = f"Invalid input: {str(e)}"
            self.logger.error(error_msg)
            return False, {}, error_msg
        
        except ConnectionError as e:
            error_msg = f"Connection error: {str(e)}"
            self.logger.error(error_msg)
            return False, {}, error_msg
        
        except Exception as e:
            error_msg = f"Failed to place order: {str(e)}"
            self.logger.error(error_msg)
            return False, {}, error_msg
    
    @staticmethod
    def format_order_summary(
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None
    ) -> str:
        """
        Format order request summary for display.
        
        Args:
            symbol: Trading symbol
            side: Order side
            order_type: Order type
            quantity: Order quantity
            price: Order price
        
        Returns:
            Formatted summary string
        """
        summary = f"""
╔═══════════════════════════════════════════════════════════╗
║           ORDER REQUEST SUMMARY                           ║
╟───────────────────────────────────────────────────────────╢
║ Symbol:      {symbol:<46}║
║ Side:        {side:<46}║
║ Type:        {order_type:<46}║
║ Quantity:    {str(quantity):<46}║"""
        
        if price is not None:
            summary += f"\n║ Price:       {str(price):<46}║"
        
        summary += "\n╚═══════════════════════════════════════════════════════════╝"
        
        return summary
    
    @staticmethod
    def format_order_response(response: Dict[str, Any]) -> str:
        """
        Format order response for clean display.
        
        Args:
            response: Order response from Binance API
        
        Returns:
            Formatted response string
        """
        order_id = response.get("orderId", "N/A")
        status = response.get("status", "N/A")
        executed_qty = response.get("executedQty", "N/A")
        avg_price = response.get("avgPrice", "N/A")
        
        response_str = f"""
╔═══════════════════════════════════════════════════════════╗
║           ORDER RESPONSE DETAILS                          ║
╟───────────────────────────────────────────────────────────╢
║ Order ID:        {str(order_id):<43}║
║ Status:          {str(status):<43}║
║ Executed Qty:    {str(executed_qty):<43}║"""
        
        if avg_price != "N/A" and float(avg_price) > 0:
            response_str += f"\n║ Average Price:   {str(avg_price):<43}║"
        
        response_str += "\n╚═══════════════════════════════════════════════════════════╝"
        
        return response_str
    
    @staticmethod
    def format_success_message() -> str:
        """Format success message."""
        return """
✓ Order placed successfully on Binance Futures Testnet!
"""
    
    @staticmethod
    def format_error_message(error: str) -> str:
        """Format error message."""
        return f"""
✗ Failed to place order: {error}
"""
