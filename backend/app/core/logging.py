import logging
import os
from logging.handlers import RotatingFileHandler


# ==========================================================
# Create Logs Directory
# ==========================================================

LOG_DIR = "logs"

if not os.path.exists(LOG_DIR):
    os.makedirs(LOG_DIR)


# ==========================================================
# Log File
# ==========================================================

LOG_FILE = os.path.join(LOG_DIR, "application.log")


# ==========================================================
# Log Formatter
# ==========================================================

LOG_FORMAT = (
    "%(asctime)s | "
    "%(levelname)s | "
    "%(name)s | "
    "%(filename)s:%(lineno)d | "
    "%(message)s"
)

formatter = logging.Formatter(LOG_FORMAT)


# ==========================================================
# File Handler
# ==========================================================

file_handler = RotatingFileHandler(
    LOG_FILE,
    maxBytes=5 * 1024 * 1024,   # 5 MB
    backupCount=5,
)

file_handler.setFormatter(formatter)


# ==========================================================
# Console Handler
# ==========================================================

console_handler = logging.StreamHandler()

console_handler.setFormatter(formatter)


# ==========================================================
# Root Logger
# ==========================================================

logger = logging.getLogger("multi_vendor_platform")

logger.setLevel(logging.INFO)

logger.addHandler(file_handler)
logger.addHandler(console_handler)

logger.propagate = False


# ==========================================================
# Helper Function
# ==========================================================

def get_logger(name: str):
    """
    Return a logger instance.

    Example:
        logger = get_logger(__name__)
    """
    return logging.getLogger(name)