
from datetime import datetime

from sqlalchemy import (
    Boolean,
    DateTime,
    String,
    func,
    true,
)
from sqlalchemy.orm import Mapped, mapped_column

from backend.app.db.base import Base


class User(Base):
    """SQLAlchemy model representing a QueryWise user."""

    __tablename__ = "users"

    # Primary key
    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    # User email address
    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        index=True,
        nullable=False
    )

    # User's full name
    full_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    # Store the password hash, never the raw password
    password_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    # Account status
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        server_default=true(),
        nullable=False
    )

    # Account creation timestamp
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
