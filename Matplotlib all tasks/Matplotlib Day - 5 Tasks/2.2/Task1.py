"""
 Task 1: Create a horizontal bar chart (plt.barh) showing population of 5 different countries. 
"""

import matplotlib.pyplot as plt

countries = ["India", "China", "USA", "Indonesia", "Pakistan"]

population = [1400, 1410, 340, 280, 240]

plt.barh(countries, population, color="skyblue")

plt.title("Population of Five Countries")
plt.xlabel("Population (Millions)")
plt.ylabel("Countries")

plt.gca().invert_yaxis()

plt.grid(axis="x", linestyle="--", alpha=0.5)

plt.show()