import os
from binance.client import Client
from binance.exceptions import BinanceAPIException
from dotenv import load_dotenv
from .logging_config import logger

load_dotenv()

class BinanceClient:
    def __init__(self, api_key: str = None, api_secret: str = None):
        self.api_key = api_key or os.getenv("BINANCE_API_KEY")
        self.api_secret = api_secret or os.getenv("BINANCE_API_SECRET")
        
        if not self.api_key or not self.api_secret:
            logger.error("API Key or Secret missing. Check your .env file.")
            raise ValueError("API Key and Secret must be provided.")
        
        try:
            # Initialize with testnet=True for Futures Testnet
            self.client = Client(
                self.api_key, 
                self.api_secret, 
                testnet=True
            )
            # Verify connectivity
            self.client.futures_ping()
            logger.info("Connected to Binance Futures Testnet.")
        except BinanceAPIException as e:
            logger.error(f"Failed to connect: {e.message}")
            raise
        except Exception as e:
            logger.error(f"Networking error: {e}")
            raise

    def get_client(self):
        return self.client
