"""
Day 1, Python task 5: Value tiers
Topic  : if / elif and raising errors
Brief  : Classify an order amount into a tier and reject negative amounts.
Solved : 2026-12-31 on DE Forge (passed 7 automated tests)
"""

def value_tier(amount):
    if amount < 0:
        raise ValueError("cant be")
    if amount < 200_000:
        return "small"
    if amount < 1_000_000:
        return "medium"
    if amount < 5_000_000:
        return "large"
    return "vip"
