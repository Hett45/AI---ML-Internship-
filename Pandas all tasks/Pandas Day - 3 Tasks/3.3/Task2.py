"""
 Task 2: Load the Titanic dataset (seaborn). Print shape, dtypes, and count of missing values per column. 
"""

import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

print("----- DATASET SHAPE -----")
print(df.shape)

print("\n----- DATA TYPES -----")
print(df.dtypes)

print("\n----- MISSING VALUES -----")
print(df.isnull().sum())