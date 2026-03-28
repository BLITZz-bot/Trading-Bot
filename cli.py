import click
import os
import json
from bot.client import BinanceClient
from bot.orders import OrderManager
from bot.validators import validate_input
from bot.logging_config import logger

@click.command()
@click.option('--symbol', required=True, type=str, help='Trading symbol (e.g., BTCUSDT)')
@click.option('--side', required=True, type=click.Choice(['BUY', 'SELL'], case_sensitive=False), help='Order side (BUY or SELL)')
@click.option('--type', 'order_type', required=True, type=click.Choice(['MARKET', 'LIMIT'], case_sensitive=False), help='Order type (MARKET or LIMIT)')
@click.option('--quantity', required=True, type=float, help='Quantity to trade')
@click.option('--price', type=float, default=None, help='Price for LIMIT orders')
def main(symbol, side, order_type, quantity, price):
    """
    Simplified Trading Bot CLI for Binance Futures Testnet.
    """
    # Normalize input
    symbol = symbol.upper()
    side = side.upper()
    order_type = order_type.upper()
    
    # Validation
    try:
        validate_input(symbol, side, order_type, quantity, price)
    except ValueError as e:
        click.echo(f"Validation Error: {str(e)}")
        return

    # Initialization
    try:
        client = BinanceClient()
        order_manager = OrderManager(client)
    except Exception as e:
        click.echo(f"Initialization Error: {str(e)}")
        return

    # Order Placement Summary
    click.echo(f"Placing {order_type} {side} order for {symbol}...")
    
    # Place Order
    response = order_manager.place_order(symbol, side, order_type, quantity, price)
    
    # Check for Error in Response
    if isinstance(response, dict) and response.get('error'):
        click.echo(f"Order failed: {response.get('message')}")
        return

    # Success Output
    click.echo(f"Order Successful!")
    click.echo(f"Order ID: {response.get('orderId')}")
    click.echo(f"Status: {response.get('status')}")
    click.echo(f"Executed Qty: {response.get('executedQty')}")
    click.echo(f"Avg Price: {response.get('avgPrice')}")
    click.echo(f"Full response logged to trading_bot.log")

if __name__ == '__main__':
    main()
