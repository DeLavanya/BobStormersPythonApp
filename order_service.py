"""Simple Order Service used to demo ChangeGuard AI."""

TAX_RATE = 0.08  # 8% sales tax


def calculate_subtotal(items):
    """Return the sum of price * quantity for all items.

    Raises ValueError for an empty order, a negative price, or a negative quantity.
    """
    if not items:
        raise ValueError("Order must contain at least one item")

    subtotal = 0.0
    for item in items:
        price = item["price"]
        quantity = item["quantity"]

        if price < 0:
            raise ValueError("Item price cannot be negative")
        if quantity < 0:
            raise ValueError("Item quantity cannot be negative")

        subtotal += price * quantity

    return round(subtotal, 2)


def calculate_customer_discount(subtotal, customer):
    """Return the discount amount for a customer.

    Customers without a 'discount_rate' get no discount.
    """
    discount_rate = customer.get("discount_rate", 0)
    return round(subtotal * discount_rate, 2)


def calculate_tax(amount):
    """Return the tax owed on the given (post-discount) amount."""
    return round(amount * TAX_RATE, 2)


def calculate_order_total(items, customer):
    """Return a full price breakdown for an order."""
    subtotal = calculate_subtotal(items)
    discount = calculate_customer_discount(subtotal, customer)
    taxable_amount = round(subtotal - discount, 2)
    tax = calculate_tax(taxable_amount)
    total = round(taxable_amount + tax, 2)

    return {
        "subtotal": subtotal,
        "discount": discount,
        "tax": tax,
        "total": total,
    }


if __name__ == "__main__":
    sample_items = [
        {"name": "Keyboard", "price": 50.00, "quantity": 1},
        {"name": "Mouse", "price": 25.00, "quantity": 2},
    ]
    sample_customer = {"name": "Alice", "discount_rate": 0.10}
    print(calculate_order_total(sample_items, sample_customer))
