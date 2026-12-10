"""
Task 11. Element-wise operations
Use a = np.array([1, 2, 3, 4]) and b = np.array([10, 20, 30, 40]). Print a + b, b - a, a * b, b / a, b // a, b % 3 and a ** 2. Print np.sqrt(a) and np.exp([0, 1, 2]) rounded to 3 decimals.
Bonus: predict, then print a ** b. Explain the last number. (Hint: how big is 4 ** 40 compared with what int64 can store?)

"""

import numpy as np

a = np.array([1, 2, 3, 4])
b = np.array([10, 20, 30, 40])

print("Addition (a + b):", a + b)
print("Subtraction (b - a):", b - a)
print("Multiplication (a * b):", a * b)
print("Division (b / a):", b / a)
print("Floor Division (b // a):", b // a)
print("Modulus (b % 3):", b % 3)
print("Power (a ** 2):", a ** 2)

print("\nSquare Root:", np.round(np.sqrt(a), 3))
print("Exponential:", np.round(np.exp([0, 1, 2]), 3))


print("\n----- BONUS -----")
print("a ** b:", a ** b)