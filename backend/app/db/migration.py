from sqlalchemy import create_engine
from sqlalchemy.engine import URL

from backend.app.core.config import (
    DB_HOST,
    DB_PORT,
    DB_NAME,
    MIGRATION_DB_USER,
    MIGRATION_DB_PASSWORD,
)


# Make sure migration credentials are configured
if not MIGRATION_DB_USER or not MIGRATION_DB_PASSWORD:
    raise RuntimeError(
        "Migration database credentials are missing. "
        "Check your project's .env file."
    )


# Build the database URL using the migration account
MIGRATION_DATABASE_URL = URL.create(
    drivername="postgresql+psycopg",
    username=MIGRATION_DB_USER,
    password=MIGRATION_DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME,
)


# Create a separate engine for Alembic migrations
migration_engine = create_engine(
    MIGRATION_DATABASE_URL,
    pool_pre_ping=True,
    connect_args={"connect_timeout": 5},
)