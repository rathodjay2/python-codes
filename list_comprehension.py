# list_comprehension.py
# Demonstrates list comprehension and basic list operations.

# Create a list of squares using a list comprehension
squares = [x * x for x in range(6)]  # 0..5 squared
print(f"squares = {squares}")

# Filtered list: only even squares
even_squares = [s for s in squares if s % 2 == 0]
print(f"even_squares = {even_squares}")

# Map-like transformation using comprehension
plus_one = [x + 1 for x in range(5)]
print(f"plus_one = {plus_one}")
