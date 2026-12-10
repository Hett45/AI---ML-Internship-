"""
 Task 1: On Titanic: compute survival rate by sex, by pclass, and by (sex × pclass) combination. Which group had the highest survival rate? 
"""

import pandas as pd
import seaborn as sns

df = sns.load_dataset("titanic")

by_sex = df.groupby("sex")["survived"].mean() * 100

print("----- SURVIVAL RATE BY SEX -----")
print(by_sex.round(2))

by_class = df.groupby("pclass")["survived"].mean() * 100

print("\n----- SURVIVAL RATE BY CLASS -----")
print(by_class.round(2))

by_combination = (
    df.groupby(["sex", "pclass"])["survived"].mean() * 100
)

print("\n----- SURVIVAL RATE BY SEX AND CLASS -----")
print(by_combination.round(2))


highest_group = by_combination.idxmax()
highest_rate = by_combination.max()

print("\n----- HIGHEST SURVIVAL RATE -----")
print("Group:", highest_group)
print(f"Survival Rate: {highest_rate:.2f}%")