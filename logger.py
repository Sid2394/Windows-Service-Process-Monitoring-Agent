import logging
import os
from csv_logger import write_csv
from config import LOG_FILE

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    force=True   # <-- Important
)

def write_log(level, message):

    if level.lower() == "info":
        logging.info(message)

    elif level.lower() == "warning":
        logging.warning(message)

    elif level.lower() == "error":
        logging.error(message)

    elif level.lower() == "critical":
        logging.critical(message)

    logging.shutdown()      # <-- Flush logs immediately

    write_csv(level, message)

    print(f"[{level.upper()}] {message}")