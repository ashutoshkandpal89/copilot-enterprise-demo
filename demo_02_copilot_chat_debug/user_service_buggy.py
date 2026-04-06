# ============================================================
# DEMO 02 — Copilot Chat for Debugging
# ============================================================
# TRAINER SCRIPT:
#
# STEP 1 — Show the bug (2 min)
#   - Open this file and run it: python user_service.py
#   - Show the error in terminal
#   - Ask audience: "Can anyone spot the bug just by reading?"
#
# STEP 2 — Use Copilot Chat to debug (4 min)
#   - Select ALL the code (Ctrl+A)
#   - Open Copilot Chat (Ctrl+Alt+I)
#   - Type this prompt exactly:
#       "This code throws an error at runtime. Identify all bugs,
#        explain why each is a bug, and suggest the fix.
#        Also flag any security concerns."
#   - Walk through Copilot's response with audience
#
# STEP 3 — Ask follow-up (2 min)
#   - In the same chat, type:
#       "Now rewrite the create_user function with all fixes applied,
#        using our enterprise standards (type hints, logging, no bare except)"
#   - Show inline diff apply
#
# STEP 4 — Key message (2 min)
#   - Say: "Notice Copilot flagged the SQL injection AND the
#     bare except AND the missing password hashing — three
#     separate categories of issue. A junior dev might miss all three."
#   - "This is not a replacement for code review. It's a pre-review."
# ============================================================

import sqlite3
import hashlib
import logging

logger = logging.getLogger(__name__)


# BUG 1: Direct string interpolation = SQL injection vulnerability
# BUG 2: MD5 is cryptographically broken for password hashing
# BUG 3: Bare except swallows all errors silently
# BUG 4: No input validation — empty username/password accepted
# BUG 5: Returns True even when insert fails silently
# BUG 6: Database connection never closed (resource leak)


def create_user(username, password, email):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # BUG 1: SQL Injection — never do this
    query = f"INSERT INTO users (username, password, email) VALUES ('{username}', '{password}', '{email}')"

    # BUG 2: MD5 is broken — use bcrypt or argon2
    hashed_password = hashlib.md5(password.encode()).hexdigest()

    try:
        cursor.execute(query)
        conn.commit()
        return True
    except:  # BUG 3: bare except — hides ALL errors
        return False
    # BUG 6: conn.close() never called


def get_user(user_id):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # BUG 1 again: SQL Injection
    result = cursor.execute(f"SELECT * FROM users WHERE id = {user_id}")
    return result.fetchone()


def update_email(user_id, new_email):
    # BUG 4: No validation — what if new_email is empty string or None?
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute(f"UPDATE users SET email = '{new_email}' WHERE id = {user_id}")
    conn.commit()
    # BUG 6: Connection leak again


if __name__ == "__main__":
    # This will fail — intentional for demo
    result = create_user("alice", "password123", "alice@example.com")
    print(f"User created: {result}")
