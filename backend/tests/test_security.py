from backend.app.core.security import (
    hash_password,
    verify_password
)


def test_password_hashing_and_verification():
    password = "QueryWiseTest123!"

    # Generate a secure password hash
    hashed_password = hash_password(password)

    # The hash must not be the original password
    assert hashed_password != password

    # Correct password should pass verification
    assert verify_password(password, hashed_password)

    # Incorrect password should fail verification
    assert not verify_password(
        "WrongPassword123!",
        hashed_password
    )


def test_same_password_produces_different_hashes():
    password = "QueryWiseTest123!"

    first_hash = hash_password(password)
    second_hash = hash_password(password)

    # Random salts make the hashes different
    assert first_hash != second_hash

    # Both hashes should verify against the original password
    assert verify_password(password, first_hash)
    assert verify_password(password, second_hash)