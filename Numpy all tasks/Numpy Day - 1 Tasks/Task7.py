"""
Task 7. 1D indexing
Use a = np.array([10, 20, 30, 40, 50, 60, 70]). Print the first item, the last item, a[2:5], every second item, the reversed array, the last three items and everything except the first and last items.
"""

import numpy as np

a = np.array([10, 20, 30, 40, 50, 60, 70])

print("Original Array:", a)

print("First Item:", a[0])

print("Last Item:", a[-1])

print("a[2:5]:", a[2:5])

print("Every Second Item:", a[::2])

print("Reversed Array:", a[::-1])

print("Last Three Items:", a[-3:])

print("Without First and Last:", a[1:-1])