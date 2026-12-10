"""
Task 1: Sort Titanic by fare descending. Who are the top 10 highest-paying passengers? Print their name (if available), fare, and class. 
"""

import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

sorted_df = df.sort_values(by="fare", ascending=False)

columns = ["fare", "class"]

if "name" in df.columns:
    columns.insert(0, "name")

top_10 = sorted_df[columns].head(10)

print("----- TOP 10 HIGHEST-PAYING PASSENGERS -----")
print(top_10.to_string())

if "name" not in df.columns:
    print("\nNote: Full passenger names are not available in this dataset.")