"""Supplied Project #1 checks. Do not edit to make your solution pass.
Run: python -m unittest -v test_planner.py
These checks test calculation functions, not page navigation, display, or AI evidence.
"""
import unittest
from planner import calculate_event_cost, budget_balance

class PlannerTests(unittest.TestCase):
    def check_case(self, attendees, package, room, budget, expected):
        result = calculate_event_cost(attendees, package, room)
        self.assertIsInstance(result, dict, "calculate_event_cost must return a dictionary")
        for key, value in zip(("subtotal", "discount", "room_fee", "total"), expected[:4]):
            self.assertIn(key, result, f"Missing result key: {key}")
            self.assertAlmostEqual(result[key], value, places=2, msg=key)
        balance = budget_balance(budget, result["total"])
        self.assertIsInstance(balance, (int, float), "budget_balance must return a number")
        self.assertAlmostEqual(balance, expected[4], places=2)

    def test_T1(self):
        self.check_case(1, 'Basic', 'Campus room', 10.0, [2.0, 0.0, 0.0, 2.0, 8.0])

    def test_T2(self):
        self.check_case(20, 'Standard', 'Community room', 100.0, [70.0, 0.0, 40.0, 110.0, -10.0])

    def test_T3(self):
        self.check_case(49, 'Basic', 'Campus room', 100.0, [98.0, 0.0, 0.0, 98.0, 2.0])

    def test_T4(self):
        self.check_case(50, 'Basic', 'Campus room', 90.0, [100.0, 10.0, 0.0, 90.0, 0.0])

    def test_T5(self):
        self.check_case(50, 'Basic', 'Community room', 130.0, [100.0, 10.0, 40.0, 130.0, 0.0])

    def test_T6(self):
        self.check_case(50, 'Standard', 'Community room', 200.0, [175.0, 17.5, 40.0, 197.5, 2.5])

    def test_T7(self):
        self.check_case(200, 'Premium', 'Community room', 1000.0, [1000.0, 100.0, 40.0, 940.0, 60.0])

    def test_T8(self):
        self.check_case(1, 'Premium', 'Campus room', 0.0, [5.0, 0.0, 0.0, 5.0, -5.0])

    def test_B1_balance(self):
        self.assertAlmostEqual(budget_balance(100.0, 99.99), 0.01, places=2)

    def test_B2_balance(self):
        self.assertAlmostEqual(budget_balance(100.0, 100.0), 0.0, places=2)

    def test_B3_balance(self):
        self.assertAlmostEqual(budget_balance(99.99, 100.0), -0.01, places=2)

    def test_B4_balance(self):
        self.assertAlmostEqual(budget_balance(10.0, 2.0), 8.0, places=2)

if __name__ == "__main__":
    unittest.main()
