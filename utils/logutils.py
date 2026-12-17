import logging
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
LOGS_DIR = ROOT_DIR/"logs"

LOGS_DIR.mkdir(parents=True, exist_ok=True)
LOG_FILE = LOGS_DIR/"sessions.log"

logger = logging.getLogger("game_logger")
logger.setLevel(logging.INFO)

# prevent duplicates
if not logger.handlers:
    formatter = logging.Formatter(
        fmt="[%(asctime)s] [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
file_handler.setLevel(logging.INFO)
file_handler.setFormatter(formatter)

# register file_handler
logger.addHandler(file_handler)

def log_session(message: str) -> None:
    """
    Logs info about the session to logs/session.log
    """
    logger.info(message)
    
