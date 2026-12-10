"""
Task 2: Sort by pclass ascending, then by age descending within each class. Show the youngest in each class.
"""

import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

sorted_df = df.sort_values(
    by=["pclass", "age"],
    ascending=[True, False]
)

print("----- SORTED DATA -----")
print(sorted_df[["pclass", "age"]].head(10))


youngest = (
    sorted_df
    .dropna(subset=["age"])
    .groupby("pclass")
    .tail(1)
    .sort_values("pclass")
)

print("\n----- YOUNGEST IN EACH CLASS -----")
print(youngest[["pclass", "age", "sex", "fare"]].to_string(index=False))