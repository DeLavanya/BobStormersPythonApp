# changeguard-demo

A tiny Python 3 Order Service used to test the ChangeGuard AI hackathon agent.

## Features

- `calculate_subtotal(items)` - sum of price x quantity, with validation
- `calculate_customer_discount(subtotal, customer)` - discount from `discount_rate`
- `calculate_tax(amount)` - 8% tax
- `calculate_order_total(items, customer)` - full price breakdown

## Requirements

Python 3.8+ and the standard library only. No external dependencies.

## Run the tests

```bash
python -m unittest discover -v
```

## Run the demo

```bash
python order_service.py
```

## Demo scenario

The `risky-discount-change` branch changes
`customer.get("discount_rate", 0)` to `customer["discount_rate"]`.
Customers without a `discount_rate` will then raise a `KeyError`,
yet the baseline tests still pass.

## Git commands

```bash
git init
git add .
git commit -m "Add safe Order Service with baseline tests"
git branch -M main
gh repo create changeguard-demo --public --source=. --remote=origin --push

git checkout -b risky-discount-change
sed -i 's/customer\.get("discount_rate", 0)/customer["discount_rate"]/' order_service.py
git add order_service.py
git commit -m "Simplify discount lookup to direct key access"
git push -u origin risky-discount-change

gh pr create --base main --head risky-discount-change \
  --title "Simplify discount lookup" \
  --body "Replaces customer.get('discount_rate', 0) with customer['discount_rate'] for stricter access."
```
