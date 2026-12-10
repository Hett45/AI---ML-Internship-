"""
Task 14. Broadcasting basics
Use m = np.array([[1, 2, 3], [4, 5, 6]]). Predict the shape of each result first, then print: (a) m + 100, (b) m + [10, 20, 30], (c) m + [[100], [200]], (d) m * [1, 10, 100], (e) m + np.array([1, 2]). Read the error in (e) and explain which two shapes cannot be combined.

"""

import numpy as np

m = np.array([[1, 2, 3],
              [4, 5, 6]])

print("Original Matrix:")
print(m)
print("Shape:", m.shape)


# (a) Add 100 to every element
a = m + 100

print("\n(a) m + 100:")
print(a)
print("Shape:", a.shape)


# (b) Add a 1D array
b = m + [10, 20, 30]

print("\n(b) m + [10, 20, 30]:")
print(b)
print("Shape:", b.shape)


# (c) Add a column vector
c = m + [[100], [200]]

print("\n(c) m + [[100], [200]]:")
print(c)
print("Shape:", c.shape)


# (d) Multiply using broadcasting
d = m * [1, 10, 100]

print("\n(d) m * [1, 10, 100]:")
print(d)
print("Shape:", d.shape)


# (e) Try incompatible shapes
print("\n(e) m + np.array([1, 2]):")

try:
    e = m + np.array([1, 2])
    print(e)

except ValueError as error:
    print("Broadcasting Error:", error)