"""
 Task 2: Create a 2x2 subplot grid. Plot a line, scatter, bar, and histogram in the 4 axes respectively. Add titles to each.
"""

import matplotlib.pyplot as plt
import numpy as np

x = np.arange(1, 6)
y = x ** 2

fig, axes = plt.subplots(2, 2, figsize=(10, 8))


axes[0, 0].plot(x, y, color="green", linestyle="--")
axes[0, 0].set_title("Line Plot")


axes[0, 1].scatter(x, y, color="purple", marker="^")
axes[0, 1].set_title("Scatter Plot")


names = ["Riya", "Aarav", "Om", "Mira"]
marks = [85, 90, 75, 95]

axes[1, 0].bar(names, marks)
axes[1, 0].set_title("Bar Chart")


data = np.random.randn(500)

axes[1, 1].hist(data, bins=10, edgecolor="black")
axes[1, 1].set_title("Histogram")


plt.tight_layout()

plt.show()