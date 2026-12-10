"""
Task 2: Generate 500 random ages between 0 and 80. Plot a histogram with 10 bins. Add a black edge color to the bins. 
"""

import numpy as np
import matplotlib.pyplot as plt

ages = np.random.randint(0, 81, 500)

plt.hist(ages, bins=10, edgecolor="black")

plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")

plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.show()