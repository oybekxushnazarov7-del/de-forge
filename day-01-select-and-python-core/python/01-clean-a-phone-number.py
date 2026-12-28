"""
Day 1, Python task 1: Clean a phone number
Topic  : string methods and loops
Brief  : Normalise Uzbek phone numbers to the +998XXXXXXXXX format.
Solved : 2026-12-29 on DE Forge (passed 7 automated tests)
"""

def clean_phone(raw):
    digits = ""
    for ch in raw:
        if ch.isdigit():
            digits += ch
    if len(digits) == 12 and digits.startswith("998"):
        return "+" + digits
    if len(digits) == 9:
        return "+998" + digits
    return ""
