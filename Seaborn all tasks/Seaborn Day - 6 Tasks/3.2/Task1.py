"""
Task 1: Calculate the correlation matrix for the 'tips' dataset. Plot it as a heatmap with annotations (annot=True) and a 'viridis' colormap. 
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset("tips")

corr = df.corr(numeric_only=True)

print("----- CORRELATION MATRIX -----")
print(corr)

plt.figure(figsize=(8, 6))

sns.heatmap(
    corr,
    annot=True,
    cmap="viridis",
    fmt=".2f"
)

plt.title("Correlation Heatmap - Tips Dataset")

plt.show()