"""
 Task 2: For each passenger class, find the mean, median, and std of fares. Use a single .agg() call. 
"""

import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

fare_stats = df.groupby("pclass")["fare"].agg(
    ["mean", "median", "std"]
)

fare_stats = fare_stats.round(2)

print("----- FARE STATISTICS BY CLASS -----")
print(fare_stats)