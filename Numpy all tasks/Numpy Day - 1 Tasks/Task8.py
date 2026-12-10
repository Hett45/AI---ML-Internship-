"""
Task 8. 2D indexing
Use m = np.arange(1, 21).reshape(4, 5). Print the matrix, the item in row 2 column 3, the second row, the last column, the sub-matrix of rows 1 to 2 and columns 1 to 3, and every second row.
"""

import numpy as np

m = np.arange(1, 21).reshape(4, 5)

print("Original Matrix:")
print(m)

print("\nItem at Row 2, Column 3:", m[2, 3])

print("\nSecond Row:", m[1])

print("\nLast Column:")
print(m[:, -1])

print("\nSub-matrix:")
print(m[1:3, 1:4])

print("\nEvery Second Row:")
print(m[::2])