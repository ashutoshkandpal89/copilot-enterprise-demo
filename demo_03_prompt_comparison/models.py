# Supporting classes for good_prompt_context.py demo
# These give Copilot codebase context to work with

from dataclasses import dataclass
from typing import Optional


@dataclass
class User:
    user_id: str
    username: str
    email: str
    display_name: str
    is_active: bool = True
    preferred_language: str = "en"


@dataclass
class EmailConfig:
    smtp_host: str
    smtp_port: int
    sender_email: str
    sender_name: str
    use_tls: bool = True

    @classmethod
    def from_env(cls) -> "EmailConfig":
        import os
        return cls(
            smtp_host=os.environ["SMTP_HOST"],
            smtp_port=int(os.environ.get("SMTP_PORT", "587")),
            sender_email=os.environ["SMTP_SENDER_EMAIL"],
            sender_name=os.environ.get("SMTP_SENDER_NAME", "Enterprise System"),
        )


class NotificationError(Exception):
    """Raised when notification delivery fails after all retries."""
    pass


class UserNotFoundError(Exception):
    """Raised when the target user cannot be found or has no valid email."""
    pass
