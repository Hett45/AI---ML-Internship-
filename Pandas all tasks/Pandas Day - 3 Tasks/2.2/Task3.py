"""
Task 3: From the Series [45,82,67,55,91,38,74], filter all values above the mean. Print both the mask and the filtered values. 
"""

import pandas as pd

s = pd.Series([45, 82, 67, 55, 91, 38, 74])

mean_value = s.mean()

mask = s > mean_value

filtered_values = s[mask]

print("Original Series:")
print(s)

print("\nMean:", mean_value)

print("\nBoolean Mask:")
print(mask)

print("\nValues Above Mean:")
print(filtered_values)