"""
Task 1: Create a line plot showing the squares of numbers from 1 to 10. Make the line dashed and green. 
"""

import matplotlib.pyplot as plt
import numpy as np

x = np.arange(1, 11)

y = x ** 2

plt.plot(x, y, linestyle="--", color="green")

plt.title("Squares of Numbers")
plt.xlabel("Numbers")
plt.ylabel("Squares")

plt.grid(True)

plt.show()