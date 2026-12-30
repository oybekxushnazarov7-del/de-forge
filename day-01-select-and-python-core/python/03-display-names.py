"""
Day 1, Python task 3: Display names
Topic  : strip, capitalize, f-strings
Brief  : Format a customer's name as first name plus last initial.
Solved : 2026-12-31 on DE Forge (passed 6 automated tests)
"""

def display_name(first, last):
    first = first.strip().capitalize()
    last = last.strip()
    
    if not last:
        return first
    return f"{first} {last[0].upper()}."
