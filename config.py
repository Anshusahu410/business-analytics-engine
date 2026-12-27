
import os
import logging
from pathlib import Path

from dotenv import load_dotenv


# Project directory
BASE_DIR = Path(__file__).resolve().parent

# Load environment variables
load_dotenv(BASE_DIR / ".env")


# API credentials
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


# Data source configuration
# Supported values: mysql, csv, excel
DATA_SOURCE = os.getenv("DATA_SOURCE", "mysql").lower()

DATA_FILE_PATH = BASE_DIR / "data" / "sales.csv"

if DATA_SOURCE not in ["mysql", "csv", "excel"]:
    raise ValueError(
        "Invalid DATA_SOURCE. Choose mysql, csv, or excel."
    )


# Database configuration
MYSQL_HOST = "127.0.0.1"
MYSQL_PORT = 3307
MYSQL_USER = "root"
MYSQL_DATABASE = "ecommerce_analytics"


# Gemini configuration
GEMINI_MODEL = "gemini-3.5-flash-lite"


# Report configuration
REPORTS_FOLDER = BASE_DIR / "reports"
REPORTS_FOLDER.mkdir(exist_ok=True)


# Logging configuration
LOG_FILE = BASE_DIR / "application.log"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(
            LOG_FILE,
            encoding="utf-8"
        ),
        logging.StreamHandler()
    ]
)


# Validate required credentials
if DATA_SOURCE == "mysql" and not MYSQL_PASSWORD:
    raise ValueError(
        "MYSQL_PASSWORD is missing from .env"
    )

if not GEMINI_API_KEY:
    raise ValueError(
        "GEMINI_API_KEY is missing from .env"
    )


logging.info(
    "Configuration loaded successfully. Data source: %s",
    DATA_SOURCE
)
