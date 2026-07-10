import logging
import os

# Project root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Logs folder
LOG_DIR = os.path.join(BASE_DIR, "logs")
os.makedirs(LOG_DIR, exist_ok=True)


def get_logger(name, filename):
    """
    Creates and returns a logger.
    """

    logger = logging.getLogger(name)

    if logger.hasHandlers():
        return logger

    logger.setLevel(logging.INFO)

    file_handler = logging.FileHandler(
        os.path.join(LOG_DIR, filename)
    )

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

    return logger


# Different loggers
app_logger = get_logger("app_logger", "app.log")
api_logger = get_logger("api_logger", "api.log")
database_logger = get_logger("database_logger", "database.log")
error_logger = get_logger("error_logger", "error.log")