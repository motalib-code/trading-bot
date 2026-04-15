"""
Command-line interface for the trading bot.
Handles argument parsing and orchestrates order placement.
"""

import argparse
import sys
import os
from dotenv import load_dotenv

from bot.client import BinanceClient
from bot.orders import OrderManager
from bot.logging_config import setup_logging, get_logger


def create_parser() -> argparse.ArgumentParser:
    """
    Create and configure argument parser for CLI.
    
    Returns:
        Configured ArgumentParser instance
    """
    parser = argparse.ArgumentParser(
        description="Simplified Trading Bot for Binance Futures Testnet",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Place a market buy order for BTCUSDT with 0.01 BTC
  python -m bot.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

  # Place a limit sell order for ETHUSDT with 1 ETH at 1800 USDT
  python -m bot.cli --symbol ETHUSDT --side SELL --type LIMIT --quantity 1 --price 1800
        """
    )
    
    parser.add_argument(
        "--symbol",
        type=str,
        required=True,
        help="Trading symbol (e.g., BTCUSDT, ETHUSDT)"
    )
    
    parser.add_argument(
        "--side",
        type=str,
        required=True,
        choices=["BUY", "SELL"],
        help="Order side: BUY or SELL"
    )
    
    parser.add_argument(
        "--type",
        type=str,
        required=True,
        dest="order_type",
        choices=["MARKET", "LIMIT"],
        help="Order type: MARKET or LIMIT"
    )
    
    parser.add_argument(
        "--quantity",
        type=float,
        required=True,
        help="Order quantity (e.g., 0.01 for BTC)"
    )
    
    parser.add_argument(
        "--price",
        type=float,
        default=None,
        help="Order price in USDT (required for LIMIT orders)"
    )
    
    parser.add_argument(
        "--log-file",
        type=str,
        default="trading_bot.log",
        help="Log file path (default: trading_bot.log)"
    )
    
    return parser


def main():
    """
    Main entry point for the CLI application.
    """
    # Setup logging first
    parser = create_parser()
    args = parser.parse_args()
    
    # Initialize logger with specified log file
    logger = setup_logging(log_file=args.log_file)
    
    logger.info("=" * 60)
    logger.info("Trading Bot Started")
    logger.info("=" * 60)
    
    try:
        # Load environment variables
        load_dotenv()
        
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")
        
        # Validate environment variables
        if not api_key or not api_secret:
            error_msg = "Error: BINANCE_API_KEY and BINANCE_API_SECRET not found in .env file"
            logger.error(error_msg)
            print(f"\n✗ {error_msg}\n")
            sys.exit(1)
        
        logger.info(f"API credentials loaded from .env")
        
        # Initialize Binance client (testnet=True)
        client = BinanceClient(
            api_key=api_key,
            api_secret=api_secret,
            testnet=True
        )
        
        # Initialize order manager
        order_manager = OrderManager(client)
        
        # Print order request summary
        summary = order_manager.format_order_summary(
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price
        )
        print(summary)
        
        # Place order
        success, response, message = order_manager.place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price
        )
        
        if success:
            # Print formatted response
            response_str = order_manager.format_order_response(response)
            print(response_str)
            
            # Print success message
            success_msg = order_manager.format_success_message()
            print(success_msg)
            
            logger.info("Order placement completed successfully")
        else:
            # Print error message
            error_msg = order_manager.format_error_message(message)
            print(error_msg)
            
            logger.error(f"Order placement failed: {message}")
            sys.exit(1)
        
        logger.info("=" * 60)
    
    except KeyboardInterrupt:
        logger.warning("Application interrupted by user")
        print("\n\nApplication interrupted.")
        sys.exit(0)
    
    except Exception as e:
        error_msg = f"Unexpected error: {str(e)}"
        logger.error(error_msg)
        print(f"\n✗ {error_msg}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
