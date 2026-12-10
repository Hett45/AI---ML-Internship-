"""
Task 3: Use describe() to find: which numeric column has the highest standard deviation? Which has the most skewed distribution? 
"""

import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

numeric_data = df.select_dtypes(include="number")

print("----- DESCRIPTIVE STATISTICS -----")
print(numeric_data.describe())

highest_std = numeric_data.std().idxmax()

print("\nColumn with Highest Standard Deviation:", highest_std)

skewness = numeric_data.skew()

print("\n----- SKEWNESS -----")
print(skewness)

most_skewed = skewness.abs().idxmax()

print("\nMost Skewed Column:", most_skewed)
print("Skewness Value:", skewness[most_skewed])