# _expected_output.py — FALLBACK for trainer if Copilot is unavailable
# This shows what Copilot typically generates for payment_service.py

import logging
import os
from dataclasses import dataclass
from typing import Optional
import stripe

logger = logging.getLogger(__name__)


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
    if amount <= 0:
        raise ValueError(f"Amount must be positive, got {amount}")
    if len(currency) != 3:
        raise ValueError(f"Invalid currency code: {currency}")

    stripe.api_key = os.environ["STRIPE_SECRET_KEY"]

    try:
        charge = stripe.PaymentIntent.create(
            amount=int(amount),
            currency=currency.lower(),
            customer=customer_id,
            idempotency_key=idempotency_key,
            confirm=True,
        )
        logger.info("Payment successful: %s", charge.id)
        return PaymentResult(
            success=True,
            transaction_id=charge.id,
            amount_charged=amount,
            currency=currency,
        )
    except stripe.error.CardError as e:
        logger.warning("Card declined: %s", e.user_message)
        return PaymentResult(
            success=False,
            transaction_id=None,
            amount_charged=0,
            currency=currency,
            error_message=e.user_message,
        )
    except stripe.error.StripeError as e:
        logger.error("Stripe error: %s", str(e))
        return PaymentResult(
            success=False,
            transaction_id=None,
            amount_charged=0,
            currency=currency,
            error_message="Payment processing failed. Please try again.",
        )
