"""
 Task 3: Create a scatter plot of height vs weight using dummy data. Color the points purple and use triangles as markers. 
"""

import matplotlib.pyplot as plt

height = [150, 155, 160, 165, 170, 175, 180, 185]
weight = [50, 54, 58, 62, 67, 72, 78, 85]

plt.scatter(height, weight, color="purple", marker="^")

plt.title("Height vs Weight")
plt.xlabel("Height (cm)")
plt.ylabel("Weight (kg)")

plt.grid(True)

plt.show()