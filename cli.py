import argparse
from bot.client import BinanceFuturesClient
from bot.orders import OrderService
from bot.validators import *
from bot.logging_config import setup_logger


def main():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)
    parser.add_argument("--stop_price", type=float)
    parser.add_argument("--leverage", type=int)

    args = parser.parse_args()

    logger = setup_logger()

    try:
       
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)

      
        client = BinanceFuturesClient().get_client()
        service = OrderService(client, logger)

       
        print("\nOrder Request Summary:")
        print(f"Symbol: {args.symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Quantity: {quantity}")

        if price:
            print(f"Price: {price}")
        if args.stop_price:
            print(f"Stop Price: {args.stop_price}")
        if args.leverage:
            print(f"Leverage: {args.leverage}")

       
        order = service.place_order(
            symbol=args.symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
            stop_price=args.stop_price,
            leverage=args.leverage
        )

        
        print("\nOrder Response:")
        print(f"Order ID: {order.get('orderId')}")
        print(f"Status: {order.get('status')}")
        print(f"Executed Qty: {order.get('executedQty')}")
        print(f"Avg Price: {order.get('avgPrice', 'N/A')}")

        if order.get("status") in ["NEW", "FILLED", "PARTIALLY_FILLED"]:
            print("\nOrder accepted by exchange.")
        else:
            print("\nOrder placed but check status.")

    except Exception as e:
        print(f"\nOrder failed: {str(e)}")


if __name__ == "__main__":
    main()