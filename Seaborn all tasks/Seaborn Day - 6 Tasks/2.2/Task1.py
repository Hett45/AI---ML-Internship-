"""
 Task 1: Using the 'titanic' dataset, create a histogram of passenger ages. Add a KDE line and hue by 'survived'. 
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load Titanic dataset
df = sns.load_dataset("titanic")

# Create histogram with KDE and hue
sns.histplot(
    data=df,
    x="age",
    hue="survived",
    bins=30,
    kde=True
)

# Add title and labels
plt.title("Titanic Passenger Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")

# Display graph
plt.show()