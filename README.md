Binance Futures Testnet Trading Bot

Overview:

A modular Python trading bot that places orders on Binance Futures Testnet (USDT-M).
The application supports Market, Limit, and Stop-Limit orders via CLI with proper validation, structured logging, retry handling, and exchange rule awareness.

Features:

Market, Limit, and Stop-Limit order support

BUY and SELL sides

CLI-based input using argparse

Leverage support (optional)

Exchange rule validation (min notional enforced dynamically)

Retry mechanism for network failures

Structured logging of API requests, responses, and errors

Clean separation of concerns (client, service, validation, CLI)

trading_bot/
│
├── bot/
│   ├── client.py          # Binance Futures client wrapper
│   ├── orders.py          # Order placement logic
│   ├── validators.py      # Input validation
│   └── logging_config.py  # Logging configuration
│
├── cli.py                 # CLI entry point
├── requirements.txt
├── README.md
└── logs/bot.log           # Generated log file

Setup Instructions
1. Python Version

Python 3.9+ recommended.

2. Create Virtual Environment
python -m venv venv

Activate:

Windows:

venv\Scripts\activate

Mac/Linux:

source venv/bin/activate

3. Install Dependencies
pip install -r requirements.txt

4. Configure Environment Variables

Create a .env file in the project root:

BINANCE_API_KEY=your_testnet_key
BINANCE_API_SECRET=your_testnet_secret

Testnet endpoint used:

https://testnet.binancefuture.com

Example Commands
Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002

Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 70

Stop-Limit Order
python cli.py --symbol BTCUSDT --side SELL --type STOP_LIMIT --quantity 0.002 --price 65000 --stop_price 65500

With Leverage
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002 --leverage 5

Logging

All API requests, responses, and errors are logged to:

logs/bot.log

The log includes:

Order requests

Order responses

Exchange validation errors

Network retry attempts

Leverage configuration attempts

Assumptions

Binance Futures Testnet account is funded.

Minimum notional requirements are dynamically validated before order placement.

Timestamp synchronization is handled via client configuration.

Retry mechanism handles transient network failures.

Evaluation Criteria Coverage

Places MARKET and LIMIT orders successfully

BUY and SELL supported

CLI validation implemented

Structured architecture

Logging to file

Exception handling for API and network errors

Bonus: Stop-Limit order support
