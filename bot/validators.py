from .logging_config import logger

def validate_input(symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    # Symbol validation
    if not symbol or not symbol.isupper() or not symbol.endswith("USDT"):
        logger.error(f"Invalid symbol: {symbol}")
        raise ValueError("Symbol must be uppercase and end with 'USDT' (e.g., BTCUSDT)")
    
    # Side validation
    if side not in ["BUY", "SELL"]:
        logger.error(f"Invalid side: {side}")
        raise ValueError("Side must be either 'BUY' or 'SELL'")
    
    # Order Type validation
    if order_type not in ["MARKET", "LIMIT"]:
        logger.error(f"Invalid order type: {order_type}")
        raise ValueError("Order type must be either 'MARKET' or 'LIMIT'")
    
    # Quantity validation
    if quantity <= 0:
        logger.error(f"Invalid quantity: {quantity}")
        raise ValueError("Quantity must be a positive number")
        
    # Price validation for LIMIT orders
    if order_type == "LIMIT":
        if price is None or price <= 0:
            logger.error(f"Invalid price for LIMIT order: {price}")
            raise ValueError("Price is required and must be positive for LIMIT orders")
    
    return True
