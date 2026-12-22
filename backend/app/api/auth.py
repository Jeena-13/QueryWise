from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from backend.app.db.dependencies import get_db
from backend.app.schemas.user import UserCreate, UserResponse
from backend.app.services.user_service import (
    register_user,
    EmailAlreadyRegisteredError,
)


# Create an authentication router
router = APIRouter()


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def register(
    user_data: UserCreate,
    db: Session = Depends(get_db)
):
    """
    Register a new QueryWise user.
    """

    try:
        # Create the user using our registration service
        user = register_user(db, user_data)

        # Save the transaction in PostgreSQL
        db.commit()

        # Refresh the user to retrieve database-generated values
        db.refresh(user)

        return user

    except EmailAlreadyRegisteredError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="An account with this email already exists."
        )

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="This registration conflicts with an existing record."
        )