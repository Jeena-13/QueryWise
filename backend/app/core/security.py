from pwdlib import PasswordHash

# Create a password hashing utility using Argon2.
password_hash = PasswordHash.recommended()


# Converts a password into a secure hash during registration.
def hash_password(password: str) -> str:
    """
    Convert a plain-text password into a secure hash.
    """
    return password_hash.hash(password)


# Checks whether a login password matches the stored hash.
def verify_password(
    plain_password: str,
    hashed_password: str
) -> bool:
    """
    Verify a plain-text password against its stored hash.
    """
    return password_hash.verify(
        plain_password,
        hashed_password
    )