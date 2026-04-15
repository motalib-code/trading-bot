# Simplified Trading Bot - Binance Futures Testnet

A clean, production-ready Python trading bot for placing Market and Limit orders on **Binance Futures Testnet (USDT-M)** with structured logging, validation, and error handling.

## Features

✅ **Market & Limit Orders** - Support for both order types  
✅ **BUY & SELL Sides** - Full two-way trading capability  
✅ **Structured Logging** - Timestamped logs to both console and file  
✅ **Input Validation** - Comprehensive validation for all parameters  
✅ **Error Handling** - Meaningful error messages and exception handling  
✅ **Clean Architecture** - Separated concerns (client, orders, validators, logging)  
✅ **CLI Interface** - Easy-to-use command-line arguments with argparse  
✅ **Testnet Only** - Safe testing environment (no real funds at risk)  

## Technology Stack

- **Language**: Python 3.7+
- **Exchange API**: [python-binance](https://github.com/sammchardy/python-binance) (official library)
- **Configuration**: python-dotenv
- **CLI**: argparse (built-in)

## Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py           # Package initialization
│   ├── client.py             # Binance API client wrapper
│   ├── orders.py             # Order placement logic & formatting
│   ├── validators.py         # Input validation
│   ├── logging_config.py     # Logging setup
│   └── cli.py                # CLI entry point
├── README.md                 # This file
├── requirements.txt          # Python dependencies
└── .env.example              # Example environment variables
```

## Prerequisites

1. **Python 3.7 or higher**
   ```bash
   python --version
   ```

2. **Binance Futures Testnet Account**
   - Register at: https://testnet.binancefuture.com
   - Create API key and secret from: https://testnet.binancefuture.com/en/userCenter/settings/api-management
   - **Important**: Enable "Futures Trading" in API restrictions
   - Leave IP whitelist empty or add your current IP

3. **pip** (Python package manager)
   ```bash
   pip --version
   ```

## Setup Instructions

### 1. Clone or Download the Project

```bash
# If using git
git clone <repository-url>
cd trading_bot

# Or extract the zip folder
cd trading_bot
```

### 2. Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

```bash
# Copy the example .env file
cp .env.example .env

# On Windows (PowerShell)
Copy-Item .env.example .env
```

Edit `.env` and add your Binance Testnet credentials:

```env
BINANCE_API_KEY=your_actual_api_key_here
BINANCE_API_SECRET=your_actual_api_secret_here
```

**⚠️ Security Warning**: Never commit `.env` to version control. Add it to `.gitignore`.

### 5. Verify Setup

```bash
# Check if python-binance is installed correctly
python -c "from binance.client import Client; print('✓ python-binance installed successfully')"
```

## Usage

### Basic Commands

Run the bot with required arguments:

```bash
python -m bot.cli --symbol SYMBOL --side SIDE --type ORDER_TYPE --quantity QTY [--price PRICE]
```

### Arguments

- `--symbol` (required): Trading symbol, e.g., `BTCUSDT`, `ETHUSDT`, `BNBUSDT`
- `--side` (required): Order side - `BUY` or `SELL`
- `--type` (required): Order type - `MARKET` or `LIMIT`
- `--quantity` (required): Order quantity (positive number)
- `--price` (optional): Order price in USDT (required only for LIMIT orders)
- `--log-file` (optional): Log file path (default: `trading_bot.log`)

### Example: Market Order (BUY)

Place a market buy order for BTC with 0.01 BTC on testnet:

```bash
python -m bot.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

**Output:**
```
╔═══════════════════════════════════════════════════════════╗
║           ORDER REQUEST SUMMARY                           ║
╟───────────────────────────────────────────────────────────╢
║ Symbol:      BTCUSDT                                      ║
║ Side:        BUY                                          ║
║ Type:        MARKET                                       ║
║ Quantity:    0.01                                         ║
╚═══════════════════════════════════════════════════════════╝

╔═══════════════════════════════════════════════════════════╗
║           ORDER RESPONSE DETAILS                          ║
╟───────────────────────────────────────────────────────────╢
║ Order ID:        2024234125                               ║
║ Status:          FILLED                                   ║
║ Executed Qty:    0.01                                     ║
║ Average Price:   43521.50                                 ║
╚═══════════════════════════════════════════════════════════╝

✓ Order placed successfully on Binance Futures Testnet!
```

### Example: Limit Order (SELL)

Place a limit sell order for ETH with 1 ETH at 1800 USDT on testnet:

```bash
python -m bot.cli --symbol ETHUSDT --side SELL --type LIMIT --quantity 1 --price 1800
```

**Output:**
```
╔═══════════════════════════════════════════════════════════╗
║           ORDER REQUEST SUMMARY                           ║
╟───────────────────────────────────────────────────────────╢
║ Symbol:      ETHUSDT                                      ║
║ Side:        SELL                                         ║
║ Type:        LIMIT                                        ║
║ Quantity:    1                                            ║
║ Price:       1800                                         ║
╚═══════════════════════════════════════════════════════════╝

╔═══════════════════════════════════════════════════════════╗
║           ORDER RESPONSE DETAILS                          ║
╟───────────────────────────────────────────────────────────╢
║ Order ID:        2024234126                               ║
║ Status:          NEW                                      ║
║ Executed Qty:    0                                        ║
╚═══════════════════════════════════════════════════════════╝

✓ Order placed successfully on Binance Futures Testnet!
```

## Logging

All API requests, responses, and errors are logged to `trading_bot.log`:

```
2024-04-15 10:30:45 - trading_bot - INFO - Binance Futures client initialized (testnet=True)
2024-04-15 10:30:46 - trading_bot - INFO - Creating MARKET order - Symbol: BTCUSDT, Side: BUY, Qty: 0.01, Price: None
2024-04-15 10:30:47 - trading_bot - INFO - Order created successfully - Response: {'orderId': 2024234125, 'status': 'FILLED', ...}
```

**Log Features:**
- ✓ Timestamps with date and time
- ✓ Logging level (INFO, WARNING, ERROR)
- ✓ Both console and file output
- ✓ Detailed request/response information
- ✓ Error messages with context

## Error Handling

The bot handles various error scenarios gracefully:

| Error | Cause | Resolution |
|-------|-------|-----------|
| `Invalid symbol format` | Wrong symbol syntax | Use BTCUSDT, ETHUSDT format |
| `Invalid side: BYE` | Typo in side | Use BUY or SELL (case-insensitive) |
| `Quantity must be > 0` | Zero or negative qty | Enter positive number |
| `Price required for LIMIT` | Missing price for limit | Add `--price` argument |
| `API credentials not found` | .env file missing | Copy .env.example to .env |
| `Network connection error` | Testnet unreachable | Check internet connection |
| `Unknown symbol: BTCUSD` | Symbol not available | Verify symbol on testnet |

### Example Error Output

```bash
$ python -m bot.cli --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.01
# Missing --price argument

✗ Price is required for LIMIT orders
```

## Code Examples

### Placing an Order Programmatically

```python
from bot.client import BinanceClient
from bot.orders import OrderManager
from bot.logging_config import setup_logging
import os
from dotenv import load_dotenv

# Setup
load_dotenv()
setup_logging()

# Initialize client
client = BinanceClient(
    api_key=os.getenv("BINANCE_API_KEY"),
    api_secret=os.getenv("BINANCE_API_SECRET"),
    testnet=True
)

# Create order manager
order_manager = OrderManager(client)

# Place a market buy order
success, response, message = order_manager.place_order(
    symbol="BTCUSDT",
    side="BUY",
    order_type="MARKET",
    quantity=0.01
)

if success:
    print(f"Order placed: {response['orderId']}")
else:
    print(f"Error: {message}")
```

### Validating Input

```python
from bot.validators import InputValidator

# Validate all parameters
is_valid, error = InputValidator.validate_all(
    symbol="BTCUSDT",
    side="BUY",
    order_type="MARKET",
    quantity=0.01,
    price=None
)

if not is_valid:
    print(f"Validation error: {error}")
```

## Assumptions & Constraints

1. **Testnet Only**: This bot is configured for Binance Futures **Testnet** only. Do not modify to use mainnet without full testing.

2. **USDT-M Futures**: Orders are placed on USDT-M (perpetual) futures contracts, not spot trading.

3. **GTC Time-In-Force**: LIMIT orders use "Good-Till-Cancel" (GTC) by default, which remains active until filled or manually canceled.

4. **Quantity Precision**: Ensure quantities match Binance's precision requirements for each symbol (varies by trading pair).

5. **Price Precision**: LIMIT order prices must match Binance's tick size for each symbol.

6. **API Rate Limits**: Binance has rate limits. Respect them to avoid temporary bans:
   - Weight limits: 1200/minute (1 second endpoint)
   - Order limits: 10/second, 100000/day

7. **Account Balance**: Testnet accounts start with 10 USDT, replenish by trading or contacting support.

8. **Environment Variables**: API credentials must be in `.env`. Never hardcode credentials in code.

9. **Decimal Precision**: Use Python floats for price and quantity; no string formatting required.

10. **Logging Level**: Configured to INFO level. Change in `logging_config.py` if needed.

## Testing

### Quick Test - Check Connectivity

```bash
python -c "
from bot.client import BinanceClient
from bot.logging_config import setup_logging
import os
from dotenv import load_dotenv

load_dotenv()
setup_logging()

try:
    client = BinanceClient(os.getenv('BINANCE_API_KEY'), os.getenv('BINANCE_API_SECRET'), testnet=True)
    account = client.get_account_info()
    print(f'✓ Connected! Available balance: {account[\"totalWalletBalance\"]} USDT')
except Exception as e:
    print(f'✗ Error: {e}')
"
```

### Test Market Order

```bash
python -m bot.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Test Limit Order

```bash
python -m bot.cli --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.1 --price 2000
```

## Verification Checklist

After setup, verify everything works:

- [ ] `.env` file created with valid API credentials
- [ ] `requirements.txt` installed: `pip install -r requirements.txt`
- [ ] Connectivity test passes (check-connectivity above)
- [ ] Market order placed successfully
- [ ] Limit order placed successfully
- [ ] `trading_bot.log` file created with entries
- [ ] Log entries show timestamps, levels, and details

## Log File Example

```
2024-04-15 14:20:30 - trading_bot - INFO - ============================================================
2024-04-15 14:20:30 - trading_bot - INFO - Trading Bot Started
2024-04-15 14:20:30 - trading_bot - INFO - ============================================================
2024-04-15 14:20:30 - trading_bot - INFO - API credentials loaded from .env
2024-04-15 14:20:30 - trading_bot - INFO - Binance Futures client initialized (testnet=True)
2024-04-15 14:20:31 - trading_bot - INFO - Creating MARKET order - Symbol: BTCUSDT, Side: BUY, Qty: 0.01, Price: None
2024-04-15 14:20:32 - trading_bot - INFO - Order created successfully - Response: {'orderId': 2024234125, 'status': 'FILLED', 'executedQty': '0.01', 'avgPrice': '43521.50', ...}
2024-04-15 14:20:32 - trading_bot - INFO - Order placement completed successfully
2024-04-15 14:20:32 - trading_bot - INFO - ============================================================

2024-04-15 14:21:15 - trading_bot - INFO - ============================================================
2024-04-15 14:21:15 - trading_bot - INFO - Trading Bot Started
2024-04-15 14:21:15 - trading_bot - INFO - ============================================================
2024-04-15 14:21:15 - trading_bot - INFO - API credentials loaded from .env
2024-04-15 14:21:15 - trading_bot - INFO - Binance Futures client initialized (testnet=True)
2024-04-15 14:21:16 - trading_bot - INFO - Creating LIMIT order - Symbol: ETHUSDT, Side: SELL, Qty: 1, Price: 1800
2024-04-15 14:21:17 - trading_bot - INFO - Order created successfully - Response: {'orderId': 2024234126, 'status': 'NEW', 'executedQty': '0', 'avgPrice': '0', ...}
2024-04-15 14:21:17 - trading_bot - INFO - Order placement completed successfully
2024-04-15 14:21:17 - trading_bot - INFO - ============================================================
```

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'binance'"

**Solution:**
```bash
pip install -r requirements.txt
# or
pip install python-binance python-dotenv
```

### Issue: "BINANCE_API_KEY and BINANCE_API_SECRET not found in .env file"

**Solution:**
1. Check if `.env` file exists in the project root
2. Verify the file contains `BINANCE_API_KEY` and `BINANCE_API_SECRET`
3. Ensure you've copied `.env.example` to `.env` correctly

### Issue: "Unknown symbol error"

**Solution:**
- Check symbol format (e.g., BTCUSDT, not BTC-USDT)
- Verify the symbol is available on Binance Futures Testnet
- Visit https://testnet.binancefuture.com to see available symbols

### Issue: "Invalid API credentials" or "Unauthorized"

**Solution:**
1. Verify your API credentials at https://testnet.binancefuture.com/userCenter/settings/api-management
2. Ensure "Futures Trading" is enabled in API key settings
3. Confirm .env file has correct key and secret (no extra spaces)

### Issue: "Connection refused" or "Network error"

**Solution:**
1. Check your internet connection
2. Verify Binance Testnet is accessible: https://testnet.binancefuture.com
3. Check if your firewall is blocking Binance API

## Advanced Usage

### Custom Log File Location

```bash
python -m bot.cli \
  --symbol BTCUSDT \
  --side BUY \
  --type MARKET \
  --quantity 0.01 \
  --log-file /path/to/custom_log.log
```

### Integration with Other Systems

The bot can be imported and used in other Python applications:

```python
from bot.orders import OrderManager
from bot.client import BinanceClient

# Your custom integration code
```

## Code Quality

- **Type Hints**: Full type hints for better IDE support and error detection
- **Docstrings**: Comprehensive docstrings for all functions
- **Error Handling**: Specific exception handling for different error types
- **Logging**: Detailed logging at every step
- **Validation**: Multi-layer input validation
- **Separation of Concerns**: Clear separation between layers

## Performance Considerations

- **API Calls**: Each order placement requires 1 API call (within Binance limits)
- **Logging**: Asynchronous file writing for minimal impact
- **Memory**: Minimal memory footprint, suitable for long-running bots

## Future Enhancements (Optional)

Potential features for future versions:

1. **Additional Order Types**: Stop-Loss, OCO (One-Cancels-Other), TWAP (Time-Weighted Average Price)
2. **Portfolio Management**: Position tracking, PnL calculation
3. **Advanced CLI**: Interactive menus and prompts using Typer or Prompt Toolkit
4. **Web UI**: Lightweight dashboard using Flask/FastAPI
5. **Webhooks**: Listen for external signals and place orders automatically
6. **Database Integration**: Store order history in SQLite or PostgreSQL
7. **Backtesting**: Simulate strategy performance with historical data
8. **Risk Management**: Position sizing, stop-loss automation, risk controls

## Support & Issues

For issues or questions:

1. Check the **Troubleshooting** section above
2. Review the **Log File** for detailed error information
3. Verify all **Prerequisites** are met
4. Ensure `.env` credentials are correct
5. Test connectivity with the provided test command

## License

This project is provided as-is for educational and trading purposes.

## Disclaimer

⚠️ **WARNING**: This bot is for **testnet trading only**. Always test thoroughly before any real money trading. The authors are not responsible for any financial losses. Use at your own risk.

**Binance Futures Testnet**: https://testnet.binancefuture.com
<img width="1636" height="1010" alt="image" src="https://github.com/user-attachments/assets/3c5c0ec0-3e59-4dc6-9d43-02d6263eca7e" />
    <img width="1077" height="862" alt="image" src="https://github.com/user-attachments/assets/c1e4d23b-2b6b-48e1-bd48-52c99410494a" />
<img width="680" height="846" alt="image" src="https://github.com/user-attachments/assets/0e385562-e825-44f0-b977-aa5f713bf8c6" />

---

**Version**: 1.0.0  
**Last Updated**: April 2024  
**Python**: 3.7+  
**Status**: Production-ready ✓
