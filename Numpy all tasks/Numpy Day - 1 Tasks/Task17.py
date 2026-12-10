"""
Task 17. Stack, split and a feature matrix
•	(a) With a = np.array([[1, 2], [3, 4]]) and b = np.array([[5, 6], [7, 8]]), print the shapes of np.vstack, np.hstack and np.stack of the two, and print np.concatenate([a, b], axis=1).
•	(b) Split x = np.arange(12).reshape(4, 3) into 2 equal parts with np.vsplit and print both parts.
•	(c) Join heights = [150, 160, 170, 180] and weights = [50, 60, 70, 85] into one table with one row per person and one column per measurement, using np.column_stack. Print the shape, the first column and the mean of the second column. (In machine learning, data is always arranged like this.)

"""

import numpy as np

# (a) Stacking and Concatenation

a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])

# Vertical stacking
v_stack = np.vstack((a, b))

# Horizontal stacking
h_stack = np.hstack((a, b))

# Stacking along a new axis
stacked = np.stack((a, b))

# Concatenation along columns
concatenated = np.concatenate([a, b], axis=1)

print("----- STACKING -----")

print("Vertical Stack Shape:", v_stack.shape)
print("Horizontal Stack Shape:", h_stack.shape)
print("Stack Shape:", stacked.shape)

print("\nConcatenated Array:")
print(concatenated)

# (b) Splitting an Array

x = np.arange(12).reshape(4, 3)

# Split into two equal parts
part1, part2 = np.vsplit(x, 2)

print("\n----- ARRAY SPLITTING -----")

print("Original Array:")
print(x)

print("\nFirst Part:")
print(part1)

print("\nSecond Part:")
print(part2)

# (c) Building a Feature Matrix

heights = [150, 160, 170, 180]
weights = [50, 60, 70, 85]

features = np.column_stack((heights, weights))

print("\n----- FEATURE MATRIX -----")

print("Feature Matrix:")
print(features)

print("Shape:", features.shape)

print("Heights:", features[:, 0])

print("Average Weight:", features[:, 1].mean())