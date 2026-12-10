"""
Task 4. Fancy indexing
Use m = np.arange(25).reshape(5, 5). Print: (a) rows 0, 2 and 4, (b) the items at (0, 4), (1, 3) and (2, 2), (c) the 3 by 3 sub-matrix of rows [1, 3, 4] and columns [0, 2, 4] using np.ix_, (d) the first row of the row-flipped matrix and of the column-flipped matrix, (e) the main diagonal two ways: with fancy indexing (m[np.arange(5), np.arange(5)]) and with np.diag.

"""

import numpy as np

m = np.arange(25).reshape(5, 5)

print("Original Matrix:")
print(m)


# (a) Extract rows 0, 2 and 4
print("\n(a) Rows 0, 2 and 4:")
print(m[[0, 2, 4]])


# (b) Extract specific positions
print("\n(b) Selected Elements:")
print(m[[0, 1, 2], [4, 3, 2]])


# (c) Extract a 3×3 sub-matrix using np.ix_
rows = [1, 3, 4]
cols = [0, 2, 4]

print("\n(c) 3×3 Sub-matrix:")
print(m[np.ix_(rows, cols)])


# (d) Reverse rows and columns
row_flipped = m[::-1, :]
column_flipped = m[:, ::-1]

print("\n(d) First Row of Row-Flipped Matrix:")
print(row_flipped[0])

print("First Row of Column-Flipped Matrix:")
print(column_flipped[0])


# (e) Extract main diagonal using fancy indexing
diagonal_fancy = m[np.arange(5), np.arange(5)]

diagonal_diag = np.diag(m)

print("\n(e) Main Diagonal Using Fancy Indexing:")
print(diagonal_fancy)

print("Main Diagonal Using np.diag:")
print(diagonal_diag)