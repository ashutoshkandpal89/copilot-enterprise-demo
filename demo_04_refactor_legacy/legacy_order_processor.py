# ============================================================
# DEMO 04 — Refactoring Legacy Code
# ============================================================
# TRAINER SCRIPT:
#
# Context for audience:
#   "This is a real pattern we see in enterprise codebases —
#    Python 2-era code running in production. No one touches it
#    because no one understands it. Watch what Copilot does."
#
# STEP 1 — Explain the code (1 min)
#   - Open this file
#   - Say: "This is a legacy order processing module.
#     Written ~2012. No type hints, no logging, global state,
#     procedural style. The original author left 3 years ago."
#
# STEP 2 — Copilot Chat: Explain (3 min)
#   - Select ALL code (Ctrl+A)
#   - Copilot Chat prompt:
#       "Act as a senior Python architect doing a legacy code review.
#        Explain what this module does line by line.
#        Identify the top 5 modernisation risks."
#   - Walk through explanation with audience
#
# STEP 3 — Copilot Chat: Refactor plan (3 min)
#   - Copilot Chat prompt:
#       "Propose a refactoring plan to modernise this to Python 3.10+
#        using dataclasses, type hints, logging, and dependency injection.
#        Give me the refactored version of process_order() only first."
#
# STEP 4 — Show the diff (3 min)
#   - Apply the refactored function
#   - Compare original vs refactored side by side
#   - Key message: "6 years of modernisation debt. 3-minute conversation."
# ============================================================

import time
import json

# Global state — classic legacy anti-pattern
ORDER_COUNTER = 0
FAILED_ORDERS = []
PROCESSED_ORDERS = {}


def process_order(order_data):
    global ORDER_COUNTER, FAILED_ORDERS, PROCESSED_ORDERS

    # No input validation
    customer = order_data['customer']
    items = order_data['items']
    total = 0

    # Manual total calculation (should be in Order model)
    for item in items:
        if item['qty'] > 0:
            total = total + (item['price'] * item['qty'])
            if item.get('discount'):
                total = total - (total * item['discount'] / 100)

    # Timestamp as integer (not datetime)
    ts = int(time.time())

    # Dict mutation instead of dataclass
    order = {}
    order['id'] = 'ORD-' + str(ORDER_COUNTER + 1)
    order['customer'] = customer
    order['items'] = items
    order['total'] = total
    order['timestamp'] = ts
    order['status'] = 'pending'

    # No error handling
    result = charge_customer(customer['id'], total)

    if result == True:
        order['status'] = 'completed'
        ORDER_COUNTER += 1
        PROCESSED_ORDERS[order['id']] = order
        print("Order processed: " + order['id'])  # print instead of logging
        return order
    else:
        FAILED_ORDERS.append(order)
        print("Order failed for customer: " + str(customer['id']))
        return None


def charge_customer(customer_id, amount):
    # Simulated payment — in prod this calls a payment API
    # No retry, no idempotency key, no error handling
    if amount > 0 and customer_id:
        return True
    return False


def get_order_summary():
    # Returns raw dict — no type safety
    return {
        'total_orders': ORDER_COUNTER,
        'failed_count': len(FAILED_ORDERS),
        'total_revenue': sum([o['total'] for o in PROCESSED_ORDERS.values()])
    }


def export_orders(format='json'):
    # Only supports JSON despite the parameter name suggesting otherwise
    return json.dumps(list(PROCESSED_ORDERS.values()))
