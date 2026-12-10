"""
Task 3: Create a pie chart showing your daily time allocation (sleep, work, study, leisure). Explode the 'study' slice. 
"""

import matplotlib.pyplot as plt

activities = ["Sleep", "Work", "Study", "Leisure"]
hours = [8, 6, 4, 6]

explode = (0, 0, 0.15, 0)

plt.pie(
    hours,
    labels=activities,
    explode=explode,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Daily Time Allocation")

plt.axis("equal")

plt.show()