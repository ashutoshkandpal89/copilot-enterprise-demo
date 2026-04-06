# ============================================================
# DEMO 01 — Inline Code Completion
# ============================================================
# TRAINER SCRIPT:
#
# STEP 1 — Basic completion (2 min)
#   - Open this file in VS Code
#   - Place cursor after the docstring in process_payment()
#   - Say: "Watch how Copilot reads the type hints, docstring,
#     and imports to generate contextually correct code"
#   - Accept suggestion with Tab. Show multi-line ghost text.
#
# STEP 2 — Governance moment (3 min)
#   - Uncomment the INTENTIONAL_SECRET line below
#   - Start typing a new function below it
#   - Show how Copilot picks up the fake key in context
#   - Say: "This is EXACTLY why .copilotignore exists"
#   - Open .copilotignore and show the exclusion pattern
#   - Re-explain: excluded files never enter the context window
#
# STEP 3 — Accept vs reject (3 min)
#   - Type the get_exchange_rate() stub below
#   - Accept first suggestion, then Ctrl+Z and show Alt+] to
#     cycle through alternative suggestions
#   - Ask audience: "When would you reject a suggestion?"
# ============================================================

import logging
import os
from dataclasses import dataclass
from typing import Optional

import stripe  # pip install stripe

logger = logging.getLogger(__name__)

# INTENTIONAL_SECRET = "sk_live_abc123xyz789"  # ← Uncomment for governance demo


@dataclass
class PaymentResult:
    success: bool
    transaction_id: Optional[str]
    amount_charged: float
    currency: str
    error_message: Optional[str] = None


def process_payment(
    amount: float,
    currency: str,
    customer_id: str,
    idempotency_key: str,
) -> PaymentResult:
    """Process a payment via Stripe with full error handling.

    Args:
        amount: Payment amount in the smallest currency unit (e.g. paise for INR).
        currency: ISO 4217 currency code (e.g. 'inr', 'usd').
        customer_id: Stripe customer ID.
        idempotency_key: Unique key to prevent duplicate charges.

    Returns:
        PaymentResult with success status, transaction ID, and error details.

    Raises:
        ValueError: If amount is not positive or currency is invalid.
    """
    # ← PLACE CURSOR HERE AND WAIT FOR COPILOT SUGGESTION
    pass


def get_exchange_rate(from_currency: str, to_currency: str) -> float:
    """Fetch live exchange rate between two currencies.

    Args:
        from_currency: Source currency ISO code.
        to_currency: Target currency ISO code.

    Returns:
        Exchange rate as a float.
    """
    # ← TYPE HERE — cycle through suggestions with Alt+] / Alt+[
    pass
