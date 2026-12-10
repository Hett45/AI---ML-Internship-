"""
Task 2: Create two Series with overlapping indices. Add them — explain where NaN appears and how to fill it using .add(fill_value=0). 
"""
import pandas as pd

s1 = pd.Series([10, 20, 30], index=["a", "b", "c"])
s2 = pd.Series([40, 50, 60], index=["b", "c", "d"])

result = s1 + s2

print("Series 1:")
print(s1)

print("\nSeries 2:")
print(s2)

print("\nAddition Without fill_value:")
print(result)

result_filled = s1.add(s2, fill_value=0)

print("\nAddition With fill_value=0:")
print(result_filled)