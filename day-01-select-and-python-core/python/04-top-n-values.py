"""
Day 1, Python task 4: Top N values
Topic  : sorted and slicing
Brief  : Return the n largest numbers without changing the input list.
Solved : 2026-12-31 on DE Forge (passed 6 automated tests)
"""

def top_n(numbers, n):
    ans = sorted(numbers, reverse = True)
    return ans[:n]
