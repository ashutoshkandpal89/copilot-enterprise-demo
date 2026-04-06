# _fixed_version.py — What Copilot Chat should help you arrive at
# TRAINER: Use this as reference / fallback

import sqlite3
import logging
from contextlib import contextmanager
from typing import Optional, Tuple

import bcrypt  # pip install bcrypt

logger = logging.getLogger(__name__)


@contextmanager
def get_db_connection(db_path: str = "users.db"):
    """Context manager for safe database connection handling."""
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()


def create_user(username: str, password: str, email: str) -> Tuple[bool, Optional[str]]:
    """Create a new user with securely hashed password.

    Args:
        username: Unique username string, 3-50 characters.
        password: Plain text password (will be hashed before storage).
        email: Valid email address.

    Returns:
        Tuple of (success: bool, error_message: Optional[str]).

    Raises:
        ValueError: If any input fails validation.
    """
    # Input validation
    if not username or len(username) < 3:
        raise ValueError("Username must be at least 3 characters.")
    if not password or len(password) < 8:
        raise ValueError("Password must be at least 8 characters.")
    if not email or "@" not in email:
        raise ValueError("Invalid email address.")

    # Secure password hashing with bcrypt
    hashed_password = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())

    # Parameterised query — no SQL injection possible
    try:
        with get_db_connection() as conn:
            conn.execute(
                "INSERT INTO users (username, password, email) VALUES (?, ?, ?)",
                (username, hashed_password.decode("utf-8"), email),
            )
            conn.commit()
            logger.info("User created successfully: %s", username)
            return True, None
    except sqlite3.IntegrityError:
        logger.warning("Duplicate user attempt: %s", username)
        return False, "Username or email already exists."
    except sqlite3.Error as e:
        logger.error("Database error creating user: %s", str(e))
        return False, "Internal error. Please try again."


def get_user(user_id: int) -> Optional[sqlite3.Row]:
    """Fetch user by ID using parameterised query."""
    with get_db_connection() as conn:
        return conn.execute(
            "SELECT id, username, email FROM users WHERE id = ?", (user_id,)
        ).fetchone()


def update_email(user_id: int, new_email: str) -> bool:
    """Update user email with validation."""
    if not new_email or "@" not in new_email:
        raise ValueError(f"Invalid email: {new_email}")

    with get_db_connection() as conn:
        cursor = conn.execute(
            "UPDATE users SET email = ? WHERE id = ?", (new_email, user_id)
        )
        conn.commit()
        if cursor.rowcount == 0:
            logger.warning("No user found with id: %d", user_id)
            return False
        return True
