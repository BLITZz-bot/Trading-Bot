import logging
import os

def setup_logging():
    # Create logs directory if it doesn't exist
    log_file = "trading_bot.log"
    
    # Configure root logger
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)

    # Formatters
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

    # File handler
    file_handler = logging.FileHandler(log_file)
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # Specific logger for bot
    return logging.getLogger("trading_bot")

logger = setup_logging()
