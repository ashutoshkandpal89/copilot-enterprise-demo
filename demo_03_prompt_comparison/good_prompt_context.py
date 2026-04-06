# ============================================================
# DEMO 03 — Good Prompt Context
# ============================================================
# TRAINER: Open this file AFTER bad_prompt_context.py
# Keep both open so audience can see the contrast.
# ============================================================

import logging
import smtplib
import time
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from typing import Optional

from models import User          # Existing class in this codebase
from config import EmailConfig   # Existing config class
from exceptions import NotificationError, UserNotFoundError

logger = logging.getLogger(__name__)

# Existing codebase context is visible above — Copilot uses all of this


def send_notification(
    user: User,
    subject: str,
    message: str,
    html_body: Optional[str] = None,
    max_retries: int = 3,
    retry_delay_seconds: float = 1.0,
) -> bool:
    """Send an email notification to a user with retry logic.

    Uses the centralised EmailConfig for SMTP settings.
    Logs all attempts and failures via the module logger.

    Args:
        user: User object with .email and .display_name attributes.
        subject: Email subject line.
        message: Plain text body of the notification.
        html_body: Optional HTML version of the body. Falls back to plain text.
        max_retries: Number of delivery attempts before raising NotificationError.
        retry_delay_seconds: Seconds to wait between retry attempts.

    Returns:
        True if notification sent successfully.

    Raises:
        UserNotFoundError: If user.email is missing or invalid.
        NotificationError: If all retry attempts fail.
    """
    # TODO: Copilot will generate full implementation here —
    # watch how it uses ALL the context above:
    # - User type, EmailConfig, custom exceptions
    # - retry logic from the parameters
    # - logging from the import
    # - HTML fallback from html_body parameter
    pass
