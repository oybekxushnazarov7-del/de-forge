"""
Day 1, Python task 2: Order total
Topic  : loops, tuple unpacking, round
Brief  : Compute an order total from quantity, price and discount lines.
Solved : 2026-12-31 on DE Forge (passed 5 automated tests)
"""

def order_total(lines):
    total = 0
    for quantity, unit_price, discount_pct in lines:
        total += quantity * unit_price * (100 - discount_pct) / 100
    return round(total, 2)
