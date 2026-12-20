"""Project #1 calculation module. Complete the two functions; keep their names.
The functions work with valid inputs from the bounded app controls.
Do not import Streamlit into this file. Keep PROJECT_SPEC.md and test_planner.py unchanged.
"""
REFRESHMENT_PRICES = {"Basic": 2.00, "Standard": 3.50, "Premium": 5.00}
ROOM_FEES = {"Campus room": 0.00, "Community room": 40.00}

# The discount rule is stored as two named values so the 50-person threshold
# is written once and is easy to find, instead of a "magic number" in the if.
DISCOUNT_THRESHOLD = 50   # a headcount, not a dollar amount
DISCOUNT_RATE = 0.10


def calculate_event_cost(attendees, package, room):
    """Return a dictionary with subtotal, discount, room_fee, and total.

    Valid inputs: attendees is an integer from 1 through 200; package and room
    are keys in the supplied dictionaries. See PROJECT_SPEC.md for the rules.
    """
    unit_price = REFRESHMENT_PRICES[package]
    subtotal = round(attendees * unit_price, 2)

    # >= (not >) so that exactly 50 attendees still gets the discount.
    # The discount is based only on the refreshment subtotal.
    if attendees >= DISCOUNT_THRESHOLD:
        discount = round(subtotal * DISCOUNT_RATE, 2)
    else:
        discount = 0.00

    # The room fee is a flat charge: it is looked up once and added AFTER the
    # discount, so it is never discounted and never multiplied by attendance.
    room_fee = ROOM_FEES[room]
    total = round(subtotal - discount + room_fee, 2)

    # Return plain numbers (not "$12.00" strings) so app.py can do math with
    # them and decide how to format them for display.
    return {
        "subtotal": subtotal,
        "discount": discount,
        "room_fee": room_fee,
        "total": total,
    }


def budget_balance(budget, total):
    """Return the budget minus the total, rounded to two decimal places."""
    # A negative result means the event costs more than the budget.
    return round(budget - total, 2)
