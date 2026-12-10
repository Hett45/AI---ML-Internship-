"""
Task 4: Write a function df_summary(df) that prints: shape, column names, dtypes, null count per column, and first 3 rows. 
"""

import pandas as pd
import seaborn as sns

def df_summary(df):

    print("----- DATAFRAME SUMMARY -----")

    print("\nShape:")
    print(df.shape)

    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)

    print("\nNull Count Per Column:")
    print(df.isnull().sum())

    print("\nFirst 3 Rows:")
    print(df.head(3))


df = sns.load_dataset("titanic")

df_summary(df)