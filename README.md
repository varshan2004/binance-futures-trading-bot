
Binance Futures Testnet Trading Bot
Overview

This project is a modular Python trading bot that places orders on Binance USDT-M Futures Testnet.

The application supports Market, Limit, and Stop-Limit orders via a CLI interface with structured logging, input validation, exchange rule awareness, and robust error handling.

This implementation focuses on clean architecture, reliability, and production-style defensive programming.

Features

Place Market orders

Place Limit orders

Place Stop-Limit orders (bonus feature)

Support for both BUY and SELL

CLI-based user input (argparse)

Input validation layer

Exchange rule validation (minimum notional enforced dynamically)

Optional leverage configuration

Retry mechanism for transient network failures

Structured logging of API requests, responses, and errors

Clean separation of concerns (Client / Service / Validation / CLI)

Project Structure
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py          # Binance Futures API wrapper
│   ├── orders.py          # Order placement & business logic
│   ├── validators.py      # Input validation
│   └── logging_config.py  # Logging configuration
│
├── cli.py                 # CLI entry point
├── requirements.txt
├── README.md
└── logs/bot.log           # Generated log file
Requirements

Python 3.9+

Binance Futures Testnet account

Testnet API key & secret

Testnet Base URL used:

https://testnet.binancefuture.com
Setup Instructions
1. Clone Repository
git clone https://github.com/varshan2004/binance-futures-trading-bot.git
cd binance-futures-trading-bot
2. Create Virtual Environment
python -m venv venv

Activate:

Windows:

venv\Scripts\activate

Mac/Linux:

source venv/bin/activate
3. Install Dependencies
pip install -r requirements.txt
4. Configure API Credentials

Create a .env file in the root directory:

BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_api_secret

Ensure your Testnet account has sufficient USDT balance.

Example Usage
Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002
Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 70000
Stop-Limit Order
python cli.py --symbol BTCUSDT --side SELL --type STOP_LIMIT --quantity 0.002 --price 65000 --stop_price 65500
Market Order with Leverage
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002 --leverage 5
Sample Output
Order Request Summary:
Symbol: BTCUSDT
Side: BUY
Type: MARKET
Quantity: 0.002

Order Response:
Order ID: 12550264296
Status: NEW
Executed Qty: 0.000
Avg Price: 0.00

Order accepted by exchange.
Logging

All activity is logged to:

logs/bot.log

Logs include:

Order request details

Order response payload

Exchange validation errors

Timestamp errors

Network retry attempts

Leverage configuration attempts

This ensures traceability and debugging capability.

Validation & Error Handling

The application includes:

Input validation (side, order type, quantity, price)

Dynamic minimum notional validation using exchange info

Timestamp error handling

API exception handling

Retry mechanism for transient network failures

Graceful degradation if leverage change fails

Assumptions

User has an active Binance Futures Testnet account.

Account is funded with test USDT.

Network connectivity is stable.

Binance exchange rules may change dynamically and are fetched at runtime.

Evaluation Criteria Coverage

Correct order placement on Testnet
MARKET and LIMIT support
BUY and SELL supported
Structured architecture
Logging to file
Exception handling
Clean README with runnable instructions
Bonus: Stop-Limit order support

Notes

MARKET orders may initially show status NEW in Testnet.

In production systems, order status would typically be polled for confirmation.

This implementation focuses on clarity, modularity, and reliability
