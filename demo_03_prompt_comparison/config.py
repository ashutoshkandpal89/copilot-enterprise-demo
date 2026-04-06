# config.py and exceptions.py — supporting imports for demo_03

# Trainer: These exist so Copilot sees real imports and generates
# contextually correct code rather than generic boilerplate.

from models import EmailConfig, NotificationError, UserNotFoundError

config = EmailConfig.from_env if False else None  # placeholder
