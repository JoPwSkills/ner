import logging
from datetime import datetime
import os

# Define the directory for log files
LOG_DIR = "logs"

# Create a log file name based on the current timestamp
LOG_FILE_NAME = "logs.txt"  # Fixed log file name

# Create the logs directory if it does not exist
os.makedirs(LOG_DIR, exist_ok=True)

# Create the full path for the log file
LOG_FILE_PATH = os.path.join(LOG_DIR, LOG_FILE_NAME)

def setup_logging():
    """Sets up logging configuration."""
    logging.basicConfig(
        filename=LOG_FILE_PATH,
        filemode="a",  # Append mode to keep previous logs
        format='[%(asctime)s] %(name)s - %(levelname)s - %(message)s',
        level=logging.INFO  # You can change this to DEBUG or ERROR as needed
    )
    logging.info("Logging setup complete.")

if __name__ == "__main__":
    setup_logging()
    logging.info("Logger initialized.")