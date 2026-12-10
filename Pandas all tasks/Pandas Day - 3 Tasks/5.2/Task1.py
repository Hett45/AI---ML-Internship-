"""
 Task 1: On the Titanic dataset: (a) find % missing per column, (b) drop columns with >50% missing, (c) fill Age with median grouped by Pclass.
"""

import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

missing_percent = (df.isnull().mean() * 100).round(2)

print("----- MISSING PERCENTAGE -----")
print(missing_percent)


columns_to_drop = missing_percent[missing_percent > 50].index

df = df.drop(columns=columns_to_drop)

print("\n----- DROPPED COLUMNS -----")
print(list(columns_to_drop))

print("Updated Shape:", df.shape)


df["age"] = df["age"].fillna(
    df.groupby("pclass")["age"].transform("median")
)

print("\n----- MEDIAN AGE BY CLASS -----")
print(df.groupby("pclass")["age"].median())


print("\n----- MISSING VALUES AFTER CLEANING -----")
print(df.isnull().sum())

print("\nRemaining Missing Age Values:", df["age"].isnull().sum())