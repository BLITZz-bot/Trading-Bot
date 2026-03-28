from binance.exceptions import BinanceAPIException, BinanceRequestException
from .logging_config import logger

class OrderManager:
    def __init__(self, binance_client):
        self.client = binance_client.get_client()

    def place_order(self, symbol: str, side: str, order_type: str, quantity: float, price: float = None):
        """
        Place a futures market or limit order.
        """
        logger.info(f"Placing {order_type} {side} order for {symbol} with quantity {quantity} and price {price}")
        
        try:
            # Prepare arguments
            params = {
                'symbol': symbol,
                'side': side,
                'type': order_type,
                'quantity': quantity,
            }
            
            # For LIMIT order, price and timeInForce are mandatory
            if order_type == 'LIMIT':
                params['price'] = str(price)
                params['timeInForce'] = 'GTC'  # Good Till Cancelled
            
            # API Request
            response = self.client.futures_create_order(**params)
            
            # Structured Logging for Response
            logger.info(f"Order Success! Response: {response}")
            return response

        except BinanceAPIException as e:
            logger.error(f"Binance API Error: {e.status_code} - {e.message}")
            return {"error": True, "message": e.message, "code": e.status_code}
        except BinanceRequestException as e:
            logger.error(f"Binance Request Error: {e.message}")
            return {"error": True, "message": e.message}
        except Exception as e:
            logger.error(f"Unexpected Error: {e}")
            return {"error": True, "message": str(e)}
