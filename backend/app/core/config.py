
import os
from pathlib import Path

from dotenv import load_dotenv


# Locate the main QueryWise project directory
BASE_DIR = Path(__file__).resolve().parents[3]

# Load environment variables from the project root
load_dotenv(BASE_DIR / ".env")

# Common database configuration
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "5432"))
DB_NAME = os.getenv("DB_NAME", "querywise_db")


# Application database credentials
APP_DB_USER = os.getenv("APP_DB_USER")
APP_DB_PASSWORD = os.getenv("APP_DB_PASSWORD")


# Database migration credentials
MIGRATION_DB_USER = os.getenv("MIGRATION_DB_USER")
MIGRATION_DB_PASSWORD = os.getenv("MIGRATION_DB_PASSWORD")

# JWT authentication configuration
JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")

JWT_ACCESS_TOKEN_EXPIRE_MINUTES = int(
    os.getenv("JWT_ACCESS_TOKEN_EXPIRE_MINUTES", "30")
)

if not JWT_SECRET_KEY or len(JWT_SECRET_KEY) < 32:
    raise RuntimeError(
        "JWT_SECRET_KEY is missing or too short. "
        "Check your project's .env file."
    )