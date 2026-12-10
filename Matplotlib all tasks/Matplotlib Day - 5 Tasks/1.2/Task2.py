"""
Task 2: Plot two lines on the same graph: y=x^2 and y=x^3. Add a legend to distinguish them.
"""

import matplotlib.pyplot as plt
import numpy as np

x = np.arange(1, 11)

y1 = x ** 2
y2 = x ** 3

plt.plot(x, y1, color="blue", label="y = x²")
plt.plot(x, y2, color="red", label="y = x³")

plt.title("Square vs Cube")
plt.xlabel("X Values")
plt.ylabel("Y Values")

plt.legend()

plt.grid(True)

plt.show()