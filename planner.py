"""Project #1 calculation module. Complete the two functions; keep their names.
The functions work with valid inputs from the bounded app controls.
Do not import Streamlit into this file. Keep PROJECT_SPEC.md and test_planner.py unchanged.
"""
REFRESHMENT_PRICES = {"Basic": 2.00, "Standard": 3.50, "Premium": 5.00}
ROOM_FEES = {"Campus room": 0.00, "Community room": 40.00}


def calculate_event_cost(attendees, package, room):
    """Return a dictionary with subtotal, discount, room_fee, and total.

    Valid inputs: attendees is an integer from 1 through 200; package and room
    are keys in the supplied dictionaries. See PROJECT_SPEC.md for the rules.
    """
    # TODO 1: Look up the unit price and room fee, calculate all four amounts,
    # and RETURN a dictionary. Do not print or display values in this function.
    pass


def budget_balance(budget, total):
    """Return the budget minus the total, rounded to two decimal places."""
    # TODO 2: Return the remaining budget. A negative value means over budget.
    pass
