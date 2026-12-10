"""
 Task 2: Rename all Titanic columns to TitleCase. Then reset them back to lowercase using a single rename call. 
"""

import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

print("Original Columns:")
print(df.columns.tolist())


df.rename(columns=str.title, inplace=True)

print("\nColumns in TitleCase:")
print(df.columns.tolist())


df.rename(
    columns={col: col.lower() for col in df.columns},
    inplace=True
)

print("\nColumns in Lowercase:")
print(df.columns.tolist())