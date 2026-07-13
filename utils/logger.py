import logging
import os

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/jarvis.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    encoding="utf-8"
)


class Logger:

    @staticmethod
    def info(message):
        logging.info(message)
        print(f"[INFO] {message}")

    @staticmethod
    def warning(message):
        logging.warning(message)
        print(f"[WARNING] {message}")

    @staticmethod
    def error(message):
        logging.error(message)
        print(f"[ERROR] {message}")

    @staticmethod
    def debug(message):
        logging.debug(message)
        print(f"[DEBUG] {message}")


logger = Logger()