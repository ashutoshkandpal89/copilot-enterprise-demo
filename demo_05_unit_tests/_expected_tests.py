# test_inventory_service.py
# _expected_output.py — What Copilot typically generates for inventory_service.py
# TRAINER: Use this as fallback or to compare with live-generated tests

import pytest
from unittest.mock import MagicMock, call
from inventory_service import (
    DatabaseClient,
    InventoryItem,
    InventoryService,
    InsufficientStockError,
    ItemNotFoundError,
)


# ─── Fixtures ────────────────────────────────────────────────────────────────

@pytest.fixture
def mock_db():
    return MagicMock(spec=DatabaseClient)


@pytest.fixture
def service(mock_db):
    return InventoryService(db=mock_db)


@pytest.fixture
def sample_item():
    return InventoryItem(
        item_id="ITEM-001",
        name="Widget A",
        quantity=100,
        reorder_threshold=10,
        unit_price=9.99,
    )


# ─── get_stock_level ─────────────────────────────────────────────────────────

class TestGetStockLevel:
    def test_returns_correct_quantity(self, service, mock_db, sample_item):
        mock_db.get_item.return_value = sample_item
        assert service.get_stock_level("ITEM-001") == 100

    def test_raises_item_not_found(self, service, mock_db):
        mock_db.get_item.return_value = None
        with pytest.raises(ItemNotFoundError, match="ITEM-999"):
            service.get_stock_level("ITEM-999")

    def test_zero_stock_returns_zero(self, service, mock_db, sample_item):
        sample_item.quantity = 0
        mock_db.get_item.return_value = sample_item
        assert service.get_stock_level("ITEM-001") == 0


# ─── reserve_stock ───────────────────────────────────────────────────────────

class TestReserveStock:
    def test_successful_reservation_reduces_quantity(self, service, mock_db, sample_item):
        mock_db.get_item.return_value = sample_item
        result = service.reserve_stock("ITEM-001", 30)
        assert result.quantity == 70
        mock_db.save_item.assert_called_once_with(sample_item)

    def test_exact_stock_reservation_succeeds(self, service, mock_db, sample_item):
        mock_db.get_item.return_value = sample_item
        result = service.reserve_stock("ITEM-001", 100)
        assert result.quantity == 0

    def test_insufficient_stock_raises_error(self, service, mock_db, sample_item):
        mock_db.get_item.return_value = sample_item
        with pytest.raises(InsufficientStockError):
            service.reserve_stock("ITEM-001", 101)

    def test_zero_quantity_raises_value_error(self, service, mock_db):
        with pytest.raises(ValueError, match="positive"):
            service.reserve_stock("ITEM-001", 0)

    def test_negative_quantity_raises_value_error(self, service, mock_db):
        with pytest.raises(ValueError, match="positive"):
            service.reserve_stock("ITEM-001", -5)

    def test_item_not_found_raises_error(self, service, mock_db):
        mock_db.get_item.return_value = None
        with pytest.raises(ItemNotFoundError):
            service.reserve_stock("MISSING", 1)

    def test_low_stock_warning_triggered(self, service, mock_db, sample_item, caplog):
        sample_item.quantity = 15
        sample_item.reorder_threshold = 10
        mock_db.get_item.return_value = sample_item
        with caplog.at_level("WARNING"):
            service.reserve_stock("ITEM-001", 6)  # leaves 9, below threshold
        assert "Low stock alert" in caplog.text


# ─── restock ─────────────────────────────────────────────────────────────────

class TestRestock:
    def test_restock_increases_quantity(self, service, mock_db, sample_item):
        mock_db.get_item.return_value = sample_item
        result = service.restock("ITEM-001", 50)
        assert result.quantity == 150

    def test_restock_zero_raises_value_error(self, service, mock_db):
        with pytest.raises(ValueError, match="positive"):
            service.restock("ITEM-001", 0)

    def test_restock_negative_raises_value_error(self, service, mock_db):
        with pytest.raises(ValueError, match="positive"):
            service.restock("ITEM-001", -10)

    def test_restock_missing_item_raises_error(self, service, mock_db):
        mock_db.get_item.return_value = None
        with pytest.raises(ItemNotFoundError):
            service.restock("MISSING", 10)

    def test_db_save_called_after_restock(self, service, mock_db, sample_item):
        mock_db.get_item.return_value = sample_item
        service.restock("ITEM-001", 25)
        mock_db.save_item.assert_called_once()


# ─── Parameterised boundary tests ────────────────────────────────────────────

@pytest.mark.parametrize("quantity,expected_remaining", [
    (1, 99),
    (50, 50),
    (99, 1),
    (100, 0),
])
def test_reserve_stock_boundary_values(service, mock_db, sample_item, quantity, expected_remaining):
    mock_db.get_item.return_value = sample_item
    result = service.reserve_stock("ITEM-001", quantity)
    assert result.quantity == expected_remaining
