"""
Task 9. Solve and check
Use A = np.array([[2., 1.], [1., 3.]]) and b = np.array([5., 10.]). (a) Solve 2x + y = 5 and x + 3y = 10 with np.linalg.solve and verify with A @ x and np.allclose. (b) Print np.linalg.det(A) and the same value rounded to 6 decimals. Why is the raw value not exactly 5? (c) Print A @ np.linalg.inv(A). Is it exactly the identity? Check with np.allclose(..., np.eye(2)). (d) Print the length of the vector [3., 4.] with np.linalg.norm.

"""

import numpy as np

A = np.array([[2., 1.],
              [1., 3.]])

b = np.array([5., 10.])

# (a) Solve the linear equations

solution = np.linalg.solve(A, b)

print("----- LINEAR EQUATION SOLUTION -----")
print("Solution [x, y]:", solution)

verification = A @ solution

print("A @ x:", verification)
print("Is Solution Correct?", np.allclose(verification, b))

# (b) Calculate determinant

determinant = np.linalg.det(A)

print("\n----- DETERMINANT -----")
print("Raw Determinant:", determinant)
print("Rounded Determinant:", round(determinant, 6))

# (c) Matrix Inverse

inverse = np.linalg.inv(A)

result = A @ inverse

print("\n----- MATRIX INVERSE -----")
print("A @ A_inv:")
print(result)

print("Is Identity Matrix?", np.allclose(result, np.eye(2)))

# (d) Calculate Vector Length

vector = np.array([3., 4.])

length = np.linalg.norm(vector)

print("\n----- VECTOR LENGTH -----")
print("Vector:", vector)
print("Length:", length)