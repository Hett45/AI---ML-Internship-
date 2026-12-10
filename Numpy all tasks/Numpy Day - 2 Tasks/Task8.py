"""
Task 8. Matrix multiplication
Use A = np.array([[1, 2], [3, 4]]) and B = np.array([[5, 6], [7, 8]]). (a) Print A * B, A @ B and np.dot(A, B). (b) Print the shape of np.ones((2, 3)) @ np.ones((3, 2)), then try np.ones((2, 3)) @ np.ones((2, 3)) and read the error. (c) Calculate the dot product of [1, 2, 3] and [4, 5, 6].

"""

import numpy as np

A = np.array([[1, 2],
              [3, 4]])

B = np.array([[5, 6],
              [7, 8]])

# (a) Element-wise multiplication
print("----- ELEMENT-WISE MULTIPLICATION -----")
print(A * B)

print("\n----- MATRIX MULTIPLICATION -----")
print(A @ B)

print("\n----- USING np.dot() -----")
print(np.dot(A, B))


# (b) Matrix multiplication with compatible shapes
print("\n----- SHAPE COMPATIBILITY -----")

matrix1 = np.ones((2, 3))
matrix2 = np.ones((3, 2))

result = matrix1 @ matrix2

print("Valid Result:")
print(result)
print("Result Shape:", result.shape)


# Try incompatible shapes
print("\n----- INVALID MATRIX MULTIPLICATION -----")

try:
    invalid = np.ones((2, 3)) @ np.ones((2, 3))
    print(invalid)

except ValueError as e:
    print("Error:", e)


# (c) Dot product of two 1D arrays
print("\n----- VECTOR DOT PRODUCT -----")

x = np.array([1, 2, 3])
y = np.array([4, 5, 6])

dot_product = np.dot(x, y)

print("Dot Product:", dot_product)