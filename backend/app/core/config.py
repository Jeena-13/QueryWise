
import os
from pathlib import Path

from dotenv import load_dotenv


# Locate the main QueryWise project directory
BASE_DIR = Path(__file__).resolve().parents[3]

# Load environment variables from the project root
load_dotenv(BASE_DIR / ".env")


# Database configuration
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "5432"))
DB_NAME = os.getenv("DB_NAME", "querywise_db")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD")

# Ensure that the database password is configured
if not DB_PASSWORD:
    raise RuntimeError(
        "DB_PASSWORD is missing. Check your project's .env file."
    )
