"""
Task 15. Tables without loops
•	(a) Build the 9 by 9 multiplication table with no loops. Print the row for 3 and the value of 9 times 9. Hint: a[:, np.newaxis] * a, where a is np.arange(1, 10).
•	(b) Use data = np.array([[10., 20., 30.], [20., 40., 60.], [30., 60., 90.], [40., 80., 120.]]). Subtract each column's mean from that column. Verify that every column's new mean is 0.

"""

import numpy as np

# (a) 9×9 Multiplication Table

a = np.arange(1, 10)

# Generate multiplication table using broadcasting
table = a[:, np.newaxis] * a

print("----- MULTIPLICATION TABLE -----")
print(table)

# Print the row for 3
print("\nRow for 3:", table[2])

# Print 9 multiplied by 9
print("9 x 9:", table[8, 8])

# (b) Column-wise Mean Subtraction

data = np.array([
    [10., 20., 30.],
    [20., 40., 60.],
    [30., 60., 90.],
    [40., 80., 120.]
])

# Calculate each column's mean
column_means = data.mean(axis=0)

# Subtract column means using broadcasting
centered_data = data - column_means

print("\n----- COLUMN MEAN NORMALISATION -----")

print("Original Data:")
print(data)

print("\nColumn Means:")
print(column_means)

print("\nCentered Data:")
print(centered_data)

# Verify that every column's mean is zero
print("\nNew Column Means:")
print(centered_data.mean(axis=0))