"""
Task 1: From Titanic, use .loc to extract passengers in rows 10–20 with only age, sex, fare, survived columns. 
"""

import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

result = df.loc[10:20, ["age", "sex", "fare", "survived"]]

print("Selected Passengers:")
print(result)

print("\nShape:", result.shape)