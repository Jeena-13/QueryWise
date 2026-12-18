
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker

from backend.app.core.config import (
    DB_HOST,
    DB_PORT,
    DB_NAME,
    APP_DB_USER,
    APP_DB_PASSWORD,
)


# Validate application database credentials
if not APP_DB_USER or not APP_DB_PASSWORD:
    raise RuntimeError(
        "Application database credentials are missing."
    )


# Build the application database URL
DATABASE_URL = URL.create(
    drivername="postgresql+psycopg",
    username=APP_DB_USER,
    password=APP_DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME,
)


# Create the application database engine
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    connect_args={"connect_timeout": 5},
)


# Create database sessions for FastAPI
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=True,
)
