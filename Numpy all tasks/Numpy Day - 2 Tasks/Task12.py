"""
Task 12. Unique values and set operations
Use arr = np.array([3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]). Print the distinct values with their counts and the most frequent value. Then, with a = np.array([1, 2, 3, 4, 5]) and b = np.array([3, 4, 5, 6, 7]), print the common items, all items, the items only in a and the items only in b. Finally print np.isin(a, b) and use it as a mask to select the items of a that are also in b.

"""

import numpy as np

# PART 1: Unique Values and Frequencies

arr = np.array([3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5])

unique_values, counts = np.unique(arr, return_counts=True)

max_index = np.argmax(counts)

print("----- UNIQUE VALUES -----")
print("Unique Values:", unique_values)
print("Occurrences:", counts)
print("Most Frequent Value:", unique_values[max_index])
print("Frequency:", counts[max_index])

# PART 2: Set Operations

a = np.array([1, 2, 3, 4, 5])
b = np.array([3, 4, 5, 6, 7])

# Common elements
common = np.intersect1d(a, b)

# All unique elements
all_items = np.union1d(a, b)

# Elements only in a
only_a = np.setdiff1d(a, b)

# Elements only in b
only_b = np.setdiff1d(b, a)

print("\n----- SET OPERATIONS -----")
print("Common Items:", common)
print("All Items:", all_items)
print("Only in A:", only_a)
print("Only in B:", only_b)

# PART 3: Using np.isin()

mask = np.isin(a, b)

selected = a[mask]

print("\n----- ISIN -----")
print("Boolean Mask:", mask)
print("Common Elements:", selected)