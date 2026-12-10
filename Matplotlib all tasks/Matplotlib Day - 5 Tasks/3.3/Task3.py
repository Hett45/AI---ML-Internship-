#  Task 3: Save the 2x2 grid as a high-resolution JPG image using plt.savefig(). 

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

plt.savefig(
    "subplot_grid.jpg",
    dpi=300,
    format="jpg",
    bbox_inches="tight"
)

print("Graph saved successfully!")

plt.show()