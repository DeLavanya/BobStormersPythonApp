import unittest

from order_service import (
    calculate_customer_discount,
    calculate_order_total,
    calculate_subtotal,
    calculate_tax,
)


class TestSubtotal(unittest.TestCase):
    def test_normal_order(self):
        items = [
            {"price": 10.00, "quantity": 2},
            {"price": 5.50, "quantity": 1},
        ]
        self.assertAlmostEqual(calculate_subtotal(items), 25.50, places=2)

    def test_empty_items_raises(self):
        with self.assertRaises(ValueError):
            calculate_subtotal([])

    def test_negative_price_raises(self):
        with self.assertRaises(ValueError):
            calculate_subtotal([{"price": -5.00, "quantity": 1}])

    def test_negative_quantity_raises(self):
        with self.assertRaises(ValueError):
            calculate_subtotal([{"price": 5.00, "quantity": -1}])


class TestDiscount(unittest.TestCase):
    def test_ten_percent_discount(self):
        customer = {"name": "Alice", "discount_rate": 0.10}
        self.assertAlmostEqual(
            calculate_customer_discount(100.00, customer), 10.00, places=2
        )

    def test_zero_discount_rate(self):
        customer = {"name": "Bob", "discount_rate": 0.0}
        self.assertAlmostEqual(
            calculate_customer_discount(100.00, customer), 0.00, places=2
        )


class TestTax(unittest.TestCase):
    def test_tax_calculation(self):
        self.assertAlmostEqual(calculate_tax(100.00), 8.00, places=2)

    def test_tax_on_zero(self):
        self.assertAlmostEqual(calculate_tax(0), 0.00, places=2)


class TestOrderTotal(unittest.TestCase):
    def test_total_without_discount(self):
        items = [
            {"price": 10.00, "quantity": 2},
            {"price": 5.50, "quantity": 1},
        ]
        customer = {"name": "Bob", "discount_rate": 0.0}
        result = calculate_order_total(items, customer)

        self.assertAlmostEqual(result["subtotal"], 25.50, places=2)
        self.assertAlmostEqual(result["discount"], 0.00, places=2)
        self.assertAlmostEqual(result["tax"], 2.04, places=2)
        self.assertAlmostEqual(result["total"], 27.54, places=2)

    def test_total_with_discount(self):
        items = [
            {"price": 10.00, "quantity": 2},
            {"price": 5.50, "quantity": 1},
        ]
        customer = {"name": "Alice", "discount_rate": 0.10}
        result = calculate_order_total(items, customer)

        self.assertAlmostEqual(result["subtotal"], 25.50, places=2)
        self.assertAlmostEqual(result["discount"], 2.55, places=2)
        self.assertAlmostEqual(result["tax"], 1.84, places=2)
        self.assertAlmostEqual(result["total"], 24.79, places=2)

    def test_total_empty_items_raises(self):
        with self.assertRaises(ValueError):
            calculate_order_total([], {"name": "Alice", "discount_rate": 0.10})


if __name__ == "__main__":
    unittest.main()
