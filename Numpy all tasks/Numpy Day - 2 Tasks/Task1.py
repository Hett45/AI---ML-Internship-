"""
Task 1. Compound conditions
Use data = np.array([15, 42, -3, 87, -12, 55, 0, 33]). Print: (a) the values that are positive and below 50, (b) the values that are negative or above 80, (c) all values except 0, using ~, (d) whether any value is negative and whether all values are positive, (e) the positions of the values above 40 using np.nonzero. (f) Try data[(data > 0) and (data < 50)] and explain the error in your own words.

"""

import numpy as np

data = np.array([15, 42, -3, 87, -12, 55, 0, 33])

a = data[(data > 0) & (data < 50)]

b = data[(data < 0) | (data > 80)]

c = data[~(data == 0)]

any_negative = np.any(data < 0)

all_positive = np.all(data > 0)

positions = np.nonzero(data > 40)

print("Original Array:", data)

print("\n(a) Positive and Below 50:", a)

print("(b) Negative or Above 80:", b)

print("(c) All Values Except 0:", c)

print("(d) Any Negative Value:", any_negative)
print("All Values Positive:", all_positive)

print("\n(e) Positions of Values Above 40:", positions)


print("\n(f) Using 'and' instead of '&':")

try:
    result = data[(data > 0) and (data < 50)]
    print(result)

except ValueError as e:
    print("Error:", e)