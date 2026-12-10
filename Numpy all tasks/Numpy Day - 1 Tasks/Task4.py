"""
Task 4. Seeded random numbers
Run np.random.seed(42) and then create a 3 by 3 array of random whole numbers from 10 to 99 (both included). Print the array, its minimum, its maximum and the position of the maximum as (row, column).
Careful: the high value in randint is excluded.
Hint: np.unravel_index(a.argmax(), a.shape) turns a flat position into (row, column).
"""

import numpy as np

np.random.seed(42)

a = np.random.randint(10, 100, size=(3, 3))

minimum = a.min()
maximum = a.max()

max_position = np.unravel_index(a.argmax(), a.shape)

print("Random Array:")
print(a)

print("\nMinimum:", minimum)
print("Maximum:", maximum)
print("Position of Maximum (row, column):", max_position)