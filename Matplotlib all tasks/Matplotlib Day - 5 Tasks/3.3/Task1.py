"""
 Task 1: Take your line plot from Task 1.1 and add a title, x/y labels, a grid, and set x-axis limits from 0 to 12. 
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

plt.xlim(0, 12)

plt.show()