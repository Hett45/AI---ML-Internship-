"""
 Task 4: Drop all columns that have any missing values. Print shape before and after. 
"""

import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

print("Original Shape:", df.shape)

df_cleaned = df.dropna(axis=1)

print("\nShape After Dropping:", df_cleaned.shape)

print("\nRemaining Columns:")
print(df_cleaned.columns.tolist())