
from uuid import uuid4

from backend.app.db.session import SessionLocal
from backend.app.models import User


def test_user_can_be_inserted_and_retrieved():
    db = SessionLocal()

    try:
        # Create a temporary test user
        user = User(
            email=f"{uuid4().hex}@example.test",
            full_name="QueryWise Test User",
            password_hash="test-only-placeholder"
        )

        # Insert the user into PostgreSQL
        db.add(user)
        db.flush()

        user_id = user.id

        assert user_id is not None

        # Force a database read
        db.expire_all()

        stored_user = db.get(User, user_id)

        assert stored_user is not None
        assert stored_user.full_name == "QueryWise Test User"

    finally:
        # Undo the test insertion
        db.rollback()
        db.close()
