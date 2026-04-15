"""
Input validation for trading bot parameters.
Validates symbols, sides, order types, quantities, and prices.
"""

from typing import Tuple
import re


class InputValidator:
    """Validates all user inputs for trading operations."""
    
    # Valid trading sides
    VALID_SIDES = {"BUY", "SELL"}
    
    # Valid order types
    VALID_ORDER_TYPES = {"MARKET", "LIMIT"}
    
    @staticmethod
    def validate_symbol(symbol: str) -> Tuple[bool, str]:
        """
        Validate trading symbol format.
        Expected format: BTCUSDT, ETHUSDT, etc.
        
        Args:
            symbol: Trading pair symbol (e.g., BTCUSDT)
        
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not symbol:
            return False, "Symbol cannot be empty"
        
        symbol = symbol.upper()
        
        # Check if symbol matches expected pattern (e.g., BTCUSDT)
        if not re.match(r"^[A-Z]{2,}USDT$", symbol):
            return False, f"Invalid symbol format: {symbol}. Expected format: BTCUSDT, ETHUSDT, etc."
        
        return True, ""
    
    @staticmethod
    def validate_side(side: str) -> Tuple[bool, str]:
        """
        Validate trading side (BUY or SELL).
        
        Args:
            side: Trading side (BUY or SELL)
        
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not side:
            return False, "Side cannot be empty"
        
        side = side.upper()
        
        if side not in InputValidator.VALID_SIDES:
            return False, f"Invalid side: {side}. Must be one of: {', '.join(InputValidator.VALID_SIDES)}"
        
        return True, ""
    
    @staticmethod
    def validate_order_type(order_type: str) -> Tuple[bool, str]:
        """
        Validate order type (MARKET or LIMIT).
        
        Args:
            order_type: Order type (MARKET or LIMIT)
        
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not order_type:
            return False, "Order type cannot be empty"
        
        order_type = order_type.upper()
        
        if order_type not in InputValidator.VALID_ORDER_TYPES:
            return False, f"Invalid order type: {order_type}. Must be one of: {', '.join(InputValidator.VALID_ORDER_TYPES)}"
        
        return True, ""
    
    @staticmethod
    def validate_quantity(quantity: float) -> Tuple[bool, str]:
        """
        Validate order quantity (must be positive).
        
        Args:
            quantity: Order quantity
        
        Returns:
            Tuple of (is_valid, error_message)
        """
        try:
            qty = float(quantity)
        except (ValueError, TypeError):
            return False, f"Invalid quantity: {quantity}. Must be a valid number"
        
        if qty <= 0:
            return False, f"Invalid quantity: {qty}. Quantity must be greater than 0"
        
        return True, ""
    
    @staticmethod
    def validate_price(price: float, order_type: str) -> Tuple[bool, str]:
        """
        Validate order price. Required for LIMIT orders, optional for MARKET.
        
        Args:
            price: Order price
            order_type: Order type (MARKET or LIMIT)
        
        Returns:
            Tuple of (is_valid, error_message)
        """
        order_type = order_type.upper()
        
        # Price not required for MARKET orders
        if order_type == "MARKET":
            return True, ""
        
        # Price required for LIMIT orders
        if price is None:
            return False, "Price is required for LIMIT orders"
        
        try:
            prc = float(price)
        except (ValueError, TypeError):
            return False, f"Invalid price: {price}. Must be a valid number"
        
        if prc <= 0:
            return False, f"Invalid price: {prc}. Price must be greater than 0"
        
        return True, ""
    
    @staticmethod
    def validate_all(symbol: str, side: str, order_type: str, quantity: float, price: float = None) -> Tuple[bool, str]:
        """
        Validate all parameters together.
        
        Args:
            symbol: Trading symbol
            side: Trading side (BUY/SELL)
            order_type: Order type (MARKET/LIMIT)
            quantity: Order quantity
            price: Order price
        
        Returns:
            Tuple of (is_valid, error_message)
        """
        # Validate symbol
        is_valid, error = InputValidator.validate_symbol(symbol)
        if not is_valid:
            return False, error
        
        # Validate side
        is_valid, error = InputValidator.validate_side(side)
        if not is_valid:
            return False, error
        
        # Validate order type
        is_valid, error = InputValidator.validate_order_type(order_type)
        if not is_valid:
            return False, error
        
        # Validate quantity
        is_valid, error = InputValidator.validate_quantity(quantity)
        if not is_valid:
            return False, error
        
        # Validate price
        is_valid, error = InputValidator.validate_price(price, order_type)
        if not is_valid:
            return False, error
        
        return True, ""
