"""
Task 3: Convert the 'fare' column from float64 to int. What information is lost? How would you round instead of truncate? 
"""

import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

print("Original Fare:")
print(df["fare"].head())

print("\nOriginal Data Type:", df["fare"].dtype)


df["fare_int"] = df["fare"].astype(int)

print("\n----- INTEGER CONVERSION -----")
print(df[["fare", "fare_int"]].head())

print("New Data Type:", df["fare_int"].dtype)


df["fare_rounded"] = df["fare"].round().astype(int)

print("\n----- ROUNDED VALUES -----")
print(df[["fare", "fare_int", "fare_rounded"]].head())