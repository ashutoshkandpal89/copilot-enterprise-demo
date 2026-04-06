# ============================================================
# DEMO 05 — Writing Unit Tests with Copilot
# ============================================================
# TRAINER SCRIPT:
#
# STEP 1 — Show the service to be tested (1 min)
#   - Open inventory_service.py (in this folder)
#   - Say: "This is a production inventory service.
#     Zero tests. Classic scenario. Let's fix that."
#
# STEP 2 — Role-based Chat prompt (4 min)
#   - Open Copilot Chat
#   - Type this prompt:
#       "Act as a senior QA engineer.
#        Generate comprehensive pytest tests for InventoryService.
#        Include:
#        - Happy path tests for each method
#        - Boundary value tests (zero, negative, exact limit)
#        - Error condition tests (item not found, insufficient stock)
#        - Tests with mocked DatabaseClient
#        Follow pytest best practices with fixtures and parameterize."
#   - Let Copilot generate the full test file
#   - Walk through key sections with audience
#
# STEP 3 — Run the tests (2 min)
#   - Apply the generated tests to test_inventory_service.py
#   - Run: pytest demo_05_unit_tests/ -v
#   - Show green test output
#   - Say: "80% coverage. 3 minutes. This would have taken a
#     developer half a day to write manually."
#
# STEP 4 — Key message (1 min)
#   - "Copilot doesn't replace the QA engineer.
#     It removes the tedium of boilerplate test scaffolding
#     so engineers focus on edge cases and business logic."
# ============================================================

# inventory_service.py — the service to be tested

from __future__ import annotations

import logging
from dataclasses import dataclass
from typing import Optional

logger = logging.getLogger(__name__)


@dataclass
class InventoryItem:
    item_id: str
    name: str
    quantity: int
    reorder_threshold: int
    unit_price: float


class InsufficientStockError(Exception):
    pass


class ItemNotFoundError(Exception):
    pass


class DatabaseClient:
    """External dependency — will be mocked in tests."""

    def get_item(self, item_id: str) -> Optional[InventoryItem]:
        raise NotImplementedError

    def save_item(self, item: InventoryItem) -> bool:
        raise NotImplementedError


class InventoryService:
    def __init__(self, db: DatabaseClient) -> None:
        self._db = db

    def get_stock_level(self, item_id: str) -> int:
        """Return current stock quantity for an item.

        Raises:
            ItemNotFoundError: If item_id does not exist.
        """
        item = self._db.get_item(item_id)
        if item is None:
            raise ItemNotFoundError(f"Item not found: {item_id}")
        return item.quantity

    def reserve_stock(self, item_id: str, quantity: int) -> InventoryItem:
        """Reserve stock for an order.

        Args:
            item_id: The inventory item identifier.
            quantity: Number of units to reserve (must be > 0).

        Returns:
            Updated InventoryItem after reservation.

        Raises:
            ValueError: If quantity <= 0.
            ItemNotFoundError: If item does not exist.
            InsufficientStockError: If available stock < requested quantity.
        """
        if quantity <= 0:
            raise ValueError(f"Quantity must be positive, got {quantity}")

        item = self._db.get_item(item_id)
        if item is None:
            raise ItemNotFoundError(f"Item not found: {item_id}")

        if item.quantity < quantity:
            raise InsufficientStockError(
                f"Insufficient stock for {item_id}: "
                f"requested {quantity}, available {item.quantity}"
            )

        item.quantity -= quantity
        self._db.save_item(item)

        if item.quantity <= item.reorder_threshold:
            logger.warning("Low stock alert: %s (%d remaining)", item_id, item.quantity)

        return item

    def restock(self, item_id: str, quantity: int) -> InventoryItem:
        """Add stock to an existing item.

        Args:
            item_id: The inventory item identifier.
            quantity: Units to add (must be > 0).

        Returns:
            Updated InventoryItem.

        Raises:
            ValueError: If quantity <= 0.
            ItemNotFoundError: If item does not exist.
        """
        if quantity <= 0:
            raise ValueError(f"Restock quantity must be positive, got {quantity}")

        item = self._db.get_item(item_id)
        if item is None:
            raise ItemNotFoundError(f"Item not found: {item_id}")

        item.quantity += quantity
        self._db.save_item(item)
        logger.info("Restocked %s: +%d units (total: %d)", item_id, quantity, item.quantity)
        return item

    def get_low_stock_items(self, threshold_override: Optional[int] = None) -> list[InventoryItem]:
        """This method intentionally has no tests yet — demo gap for audience."""
        pass
