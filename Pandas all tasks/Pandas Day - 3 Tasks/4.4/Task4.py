"""
  Task 4: Use .query() to find passengers with fare > 200 OR (pclass==1 AND age < 10). How many are there? 
"""

import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

filtered = df.query(
    "fare > 200 or (pclass == 1 and age < 10)"
)

print("Filtered Passengers:")
print(filtered[["pclass", "age", "fare"]])

print("\nTotal Passengers:", len(filtered))