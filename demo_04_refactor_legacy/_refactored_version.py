# _refactored_version.py — Target state after Copilot-assisted modernisation
# TRAINER: Use this to show the "after" state if time is short

from __future__ import annotations

import logging
import time
import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Optional

logger = logging.getLogger(__name__)


class OrderStatus(Enum):
    PENDING = "pending"
    COMPLETED = "completed"
    FAILED = "failed"


@dataclass
class OrderItem:
    product_id: str
    name: str
    price: float
    quantity: int
    discount_percent: float = 0.0

    @property
    def line_total(self) -> float:
        subtotal = self.price * self.quantity
        return subtotal * (1 - self.discount_percent / 100)


@dataclass
class Customer:
    customer_id: str
    name: str
    email: str


@dataclass
class Order:
    customer: Customer
    items: list[OrderItem]
    order_id: str = field(default_factory=lambda: f"ORD-{uuid.uuid4().hex[:8].upper()}")
    status: OrderStatus = OrderStatus.PENDING
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    completed_at: Optional[datetime] = None

    @property
    def total(self) -> float:
        return sum(item.line_total for item in self.items)


class PaymentGateway:
    """Dependency-injected payment gateway — easily mocked in tests."""

    def charge(self, customer_id: str, amount: float, idempotency_key: str) -> bool:
        raise NotImplementedError


class OrderProcessor:
    def __init__(self, payment_gateway: PaymentGateway) -> None:
        self._gateway = payment_gateway
        self._processed: dict[str, Order] = {}
        self._failed: list[Order] = []

    def process_order(self, order: Order) -> Order:
        """Process an order through the payment gateway.

        Args:
            order: Order object with customer and items populated.

        Returns:
            Updated Order with status set to COMPLETED or FAILED.
        """
        logger.info("Processing order %s for customer %s", order.order_id, order.customer.customer_id)

        if not order.items:
            raise ValueError(f"Order {order.order_id} has no items.")
        if order.total <= 0:
            raise ValueError(f"Order {order.order_id} has invalid total: {order.total}")

        try:
            success = self._gateway.charge(
                customer_id=order.customer.customer_id,
                amount=order.total,
                idempotency_key=order.order_id,
            )
        except Exception as exc:
            logger.error("Payment gateway error for order %s: %s", order.order_id, exc)
            order.status = OrderStatus.FAILED
            self._failed.append(order)
            return order

        if success:
            order.status = OrderStatus.COMPLETED
            order.completed_at = datetime.now(timezone.utc)
            self._processed[order.order_id] = order
            logger.info("Order %s completed. Total: %.2f", order.order_id, order.total)
        else:
            order.status = OrderStatus.FAILED
            self._failed.append(order)
            logger.warning("Order %s failed payment.", order.order_id)

        return order

    @property
    def summary(self) -> dict:
        return {
            "total_processed": len(self._processed),
            "total_failed": len(self._failed),
            "total_revenue": sum(o.total for o in self._processed.values()),
        }
