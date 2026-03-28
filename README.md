# Simplified Binance Futures Trading Bot

A Python-based CLI application to place orders on the Binance Futures Testnet (USDT-M).

## Features
- Place **Market** and **Limit** orders.
- Support for **BUY** and **SELL** sides.
- Structured logging to `trading_bot.log`.
- Robust input validation and error handling.
- Modular codebase for easy maintenance.

## Prerequisites
- Python 3.8+
- Binance Futures Testnet account and API credentials.

## Setup Instructions

1. **Clone the repository** (or extract the zip).
2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Configure API Keys**:
   - Rename `.env.example` to `.env`.
   - Add your Binance Futures Testnet API Key and Secret.
   ```env
   BINANCE_API_KEY=your_key_here
   BINANCE_API_SECRET=your_secret_here
   ```

## Usage Examples

### Place a Market Order
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Place a Limit Order
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 95000
```

## Project Structure
- `bot/`: Core logic package.
  - `client.py`: Binance API client wrapper.
  - `orders.py`: Order placement logic.
  - `validators.py`: Input validation logic.
  - `logging_config.py`: Logging configuration.
- `cli.py`: Command-line interface entry point.
- `trading_bot.log`: Log file containing API requests and responses.

## Assumptions
- The bot is designed for the **USDT-M Futures Testnet** only.
- Symbols must be uppercase and end with "USDT".
- For LIMIT orders, `timeInForce` defaults to `GTC` (Good Till Cancelled).
